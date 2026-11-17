"""
live.py - PAPER trading runner: turns a vetted strategy into a live signal follower
that trades a paper book. It NEVER places a real order -- there is no order-placement
code in this file and no API key is used. Public Binance endpoints only.

Execution model mirrors engine.py exactly:
  * strategy signals are computed on CLOSED bars only (the in-progress bar is dropped)
  * a signal change is filled at the bar open (live: the mark at resume; replay: the
    historical bar open), with the same fee + slippage conventions
  * stops are monitored on the in-progress bar's extremes and fill at the stop price,
    or at the mark if price already gapped through it
  * funding is applied to open positions at the close of the bar containing each event
    (engine semantics), charged only to positions open at that bar
  * after a stop-out the book stays flat until the signal resets (engine 'blocked' rule)

Resume after downtime: if the runner was offline for N closed bars, run_once REPLAYS the
missed bars bar-by-bar with the engine's rules (funding at historical closes, intrabar
stops on historical highs/lows, signal flips at historical opens), seeded with the
book's carried position. The forward test therefore never back-fills at today's mark.

Usage (from quant_lab/): one pass by default; add --loop to poll forever.
    python live.py --strategy strategies/atr_donchian.py --symbol BTCUSDT --tf 1h
    python live.py --strategy strategies/ts_momentum.py --symbol BTCUSDT --tf 1h --loop --every 300

State per (strategy, symbol, tf) lives in state/: position JSON, trade ledger CSV,
equity curve CSV. Delete the JSON to reset the paper book.
"""
import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path
from urllib.request import Request, urlopen

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from engine import _signals  # noqa: E402  (engine-identical: fillna + sign + allow_short)

KLINES = {"futures": "https://fapi.binance.com/fapi/v1/klines?symbol={s}&interval={t}&limit={n}",
          "spot": "https://api.binance.com/api/v3/klines?symbol={s}&interval={t}&limit={n}"}
FUNDING = "https://fapi.binance.com/fapi/v1/fundingRate?symbol={s}"
PRICE = {"futures": "https://fapi.binance.com/fapi/v1/ticker/price?symbol={s}",
         "spot": "https://api.binance.com/api/v3/ticker/price?symbol={s}"}


def _get_json(url):
    req = Request(url, headers={"User-Agent": "quant-lab-paper/1.0"})
    with urlopen(req, timeout=30) as r:
        return json.loads(r.read())


def fetch_bars(symbol, tf, market, limit):
    # fapi caps klines at 1500/request, spot at 1000: replay fidelity needs warmup to
    # cover downtime + the largest indicator lookback (e.g. TsMom ~888 bars on 1h)
    limit = min(int(limit), 1500 if market == "futures" else 1000)
    rows = _get_json(KLINES[market].format(s=symbol, t=tf, n=limit))
    df = pd.DataFrame(rows).iloc[:, :6]
    df.columns = ["open_time", "open", "high", "low", "close", "volume"]
    df = df.apply(pd.to_numeric)
    df = df.set_index(pd.to_datetime(df.pop("open_time"), unit="ms", utc=True))
    return df.iloc[:-1]                      # drop the in-progress bar: closed bars only


def mark_price(symbol, market):
    return float(_get_json(PRICE[market].format(s=symbol))["price"])


def new_funding_events(symbol, since_ms):
    """Funding events strictly newer than since_ms, ascending: [(time_ms, rate), ...]."""
    url = FUNDING.format(s=symbol) + "&limit=1000"
    if since_ms:
        url += f"&startTime={since_ms}"
    rows = _get_json(url)
    out = sorted((int(r["fundingTime"]), float(r["fundingRate"])) for r in rows
                 if int(r["fundingTime"]) > since_ms)
    return out


def fund_series_on(bars, events):
    """Map (ms, rate) events onto the bar CONTAINING each event, engine-style."""
    f = pd.Series(0.0, index=bars.index)
    if not events:
        return f
    step = bars.index.to_series().diff().median()
    for t_ms, rate in events:
        t = pd.Timestamp(t_ms, unit="ms", tz="UTC").floor(step)
        if t in f.index:
            f.loc[t] += rate
    return f


def load_strategy(path, name):
    spec = importlib.util.spec_from_file_location(Path(path).stem, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    items = getattr(mod, "STRATEGIES", None) or [mod.STRATEGY]
    if name:
        items = [s for s in items if s.label() == name]
    if len(items) != 1:
        raise SystemExit(f"pick one strategy with --name; candidates: {[s.label() for s in items]}")
    return items[0]


class PaperBook:
    """Cash/position accounting identical to engine.backtest()."""

    def __init__(self, state_file, ledger_file, equity_file, fee_bps, slip_bps, leverage, init):
        self.state_file, self.ledger_file, self.equity_file = state_file, ledger_file, equity_file
        self.fee, self.slip, self.lev, self.init = fee_bps / 1e4, slip_bps / 1e4, leverage, init
        if state_file.exists():
            self.s = json.loads(state_file.read_text())
        else:
            self.s = dict(position=0, qty=0.0, entry_px=0.0, entry_fee=0.0, cash=init,
                          equity=init, stop_px=None, blocked=0, entry_time=None,
                          last_bar=None, last_funding=int(time.time() * 1000))
            self._save()

    def _save(self):
        self.state_file.parent.mkdir(parents=True, exist_ok=True)
        self.state_file.write_text(json.dumps(self.s, indent=1))

    LEDGER_COLS = ["time", "action", "side", "px", "qty", "fee", "rate", "pnl",
                   "funding", "reason", "equity"]

    def _log(self, row):
        self.ledger_file.parent.mkdir(parents=True, exist_ok=True)
        row = {c: row.get(c) for c in self.LEDGER_COLS}      # one schema for every event type
        pd.DataFrame([row], columns=self.LEDGER_COLS).to_csv(
            self.ledger_file, mode="a", header=not self.ledger_file.exists(), index=False)

    def _log_equity(self, row):
        self.equity_file.parent.mkdir(parents=True, exist_ok=True)
        pd.DataFrame([row]).to_csv(self.equity_file, mode="a",
                                   header=not self.equity_file.exists(), index=False)

    def equity_now(self, mark):
        return self.s["cash"] + self.s["qty"] * mark

    def enter(self, now, side, px, stop_px, reason):
        s = self.s
        fill = px * (1 + self.slip) if side > 0 else px * (1 - self.slip)
        qty = side * self.lev * s["cash"] / fill
        fee = abs(qty * fill) * self.fee
        s.update(position=side, qty=qty, entry_px=fill, entry_fee=fee,
                 cash=s["cash"] - qty * fill - fee, stop_px=stop_px, entry_time=now)
        self._log(dict(time=now, action="ENTER", side=side, px=fill, qty=abs(qty), fee=fee,
                       reason=reason, equity=self.equity_now(px)))

    def exit_(self, now, px, reason):
        s = self.s
        fill = px * (1 - self.slip) if s["qty"] > 0 else px * (1 + self.slip)
        fee = abs(s["qty"] * fill) * self.fee
        pnl = s["qty"] * (fill - s["entry_px"]) - s["entry_fee"] - fee
        s["cash"] += s["qty"] * fill - fee
        self._log(dict(time=now, action="EXIT", side=-int(np.sign(s["qty"])), px=fill,
                       qty=abs(s["qty"]), fee=fee, reason=reason,
                       pnl=pnl, equity=s["cash"]))
        s.update(position=0, qty=0.0, entry_px=0.0, entry_fee=0.0, stop_px=None, entry_time=None)
        return pnl

    def apply_funding(self, now, px, rate):
        fc = self.s["qty"] * px * rate
        self.s["cash"] -= fc
        self._log(dict(time=now, action="FUNDING", side=int(np.sign(self.s["qty"])), px=px,
                       qty=abs(self.s["qty"]), rate=rate, funding=-fc,
                       equity=self.equity_now(px)))


def _set_stop(strat, sdist, j, px, want, slip):
    """Engine rule: stop from the SIGNAL bar's stop_distance, off the FILL price."""
    d = float(sdist.iloc[j]) if sdist is not None else np.nan   # j is the signal bar index
    if np.isnan(d) and getattr(strat, "stop_pct", None):
        d = strat.stop_pct * px
    if np.isnan(d):
        return None
    fill = px * (1 + slip) if want > 0 else px * (1 - slip)
    return fill - want * d


def catch_up(book, strat, bars, fund, s):
    """Replay closed bars missed since s['last_bar'] with engine semantics, per bar i:
    (1) funding on the carried position at this bar's close, (2) signal flip at the
    open, (3) intrabar stop on this bar's high/low. Seeded with the carried position."""
    if s["last_bar"] is None:
        return
    last = pd.Timestamp(s["last_bar"])
    start = int(bars.index.get_loc(last)) + 1 if last in bars.index else 0
    if start == 0 and s["last_bar"] and bars.index[0] > last:
        print(f"  WARNING: {last} predates the fetched window; replay starts at {bars.index[0]}")
    if start >= len(bars):
        return
    n = len(bars) - start
    sig = _signals(strat, bars)
    sd = strat.stop_distance(bars)
    sdist = pd.Series(sd, index=bars.index) if sd is not None else None
    o, h, l, c = (bars[x].to_numpy(float) for x in ("open", "high", "low", "close"))
    fnd = fund.to_numpy(float)

    for j in range(start, len(bars)):
        ts = str(bars.index[j])
        if s["position"] != 0 and fnd[j] != 0:                       # 1) funding
            book.apply_funding(ts, float(c[j]), float(fnd[j]))
        want = int(sig[j - 1]) if j > 0 else 0                       # 2) signal flip at open
        if s["blocked"] and want != s["blocked"]:
            s["blocked"] = 0
        if s["blocked"]:
            want = 0
        if want != s["position"]:
            if s["position"] != 0:
                book.exit_(ts, float(o[j]), "signal")
            if want != 0:
                s["stop_px"] = _set_stop(strat, sdist, j - 1, float(o[j]), want, book.slip)
                book.enter(ts, want, float(o[j]), s["stop_px"], "signal")
        if s["position"] != 0 and s["stop_px"] is not None:          # 3) intrabar stop
            sp = s["stop_px"]
            if s["position"] > 0 and l[j] <= sp:
                s["blocked"] = s["position"]
                book.exit_(ts, min(sp, float(o[j])), "stop")
            elif s["position"] < 0 and h[j] >= sp:
                s["blocked"] = s["position"]
                book.exit_(ts, max(sp, float(o[j])), "stop")
    s["last_bar"] = str(bars.index[-1])
    print(f"  replayed {n} missed bars ({bars.index[start]} -> {bars.index[-1]}); "
          f"position now {s['position']}, equity {s['cash'] + s['qty'] * float(c[-1]):,.2f}")


def run_once(book: PaperBook, strat, symbol, tf, market, args):
    s = book.s
    bars = fetch_bars(symbol, tf, market, args.warmup)
    last_closed = bars.index[-1]
    mark = mark_price(symbol, market)
    now = str(pd.Timestamp.now(tz="UTC"))

    if s["last_bar"] is None:
        # fresh book: adopt the current closed-bar signal at the live mark
        sig = _signals(strat, bars)
        want = int(sig[-1])
        if want != 0:
            sd = strat.stop_distance(bars)
            sdist = pd.Series(sd, index=bars.index) if sd is not None else None
            s["stop_px"] = _set_stop(strat, sdist, len(bars) - 1, mark, want, book.slip)
            book.enter(now, want, mark, s["stop_px"], "signal")
        s["last_bar"] = str(last_closed)
        s["last_funding"] = int(pd.Timestamp.now(tz="UTC").value // 10**6)
    else:
        events = new_funding_events(symbol, s["last_funding"])
        fund = fund_series_on(bars, events)
        catch_up(book, strat, bars, fund, s)      # engine-faithful replay of missed bars
        last_ms = int(last_closed.value // 10**6)
        used = [t for t, _ in events if t <= last_ms]
        if used:
            s["last_funding"] = used[-1]

    # live protection: in-progress bar via the mark (backtest cannot do this)
    if s["position"] != 0 and s["stop_px"] is not None:
        hit = (s["position"] > 0 and mark <= s["stop_px"]) or \
              (s["position"] < 0 and mark >= s["stop_px"])
        if hit:
            side = s["position"]
            fill = min(s["stop_px"], mark) if side > 0 else max(s["stop_px"], mark)
            book.exit_(now, fill, "stop")
            s["blocked"] = side

    # funding for the in-progress period (after the last closed bar), futures only
    if market == "futures" and s["position"] != 0 and s["entry_time"]:
        last_ms = int(last_closed.value // 10**6)
        entry_ms = int(pd.Timestamp(s["entry_time"]).tz_convert("UTC").value // 10**6)
        for t_ms, rate in new_funding_events(symbol, max(s["last_funding"], entry_ms, last_ms)):
            if s["position"] != 0:
                book.apply_funding(str(pd.Timestamp(t_ms, unit="ms", tz="UTC")), mark, rate)
            s["last_funding"] = t_ms

    eq = book.equity_now(mark)
    s["equity"] = eq
    book._log_equity(dict(time=now, mark=mark, equity=eq, position=s["position"]))
    book._save()
    pos = {1: "LONG", -1: "SHORT", 0: "FLAT"}[s["position"]]
    stop = f" stop {s['stop_px']:.2f}" if s["stop_px"] else ""
    print(f"{symbol} {tf} [{strat.label()}] mark {mark:.2f} | {pos}{stop} | "
          f"paper equity {eq:,.2f} (started {book.init:,.2f}) | last closed bar {last_closed}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--strategy", required=True, help="path to a strategies/*.py file")
    ap.add_argument("--name", default="", help="strategy name if the file exports several")
    ap.add_argument("--symbol", default="BTCUSDT")
    ap.add_argument("--tf", default="1h")
    ap.add_argument("--market", default="futures", choices=["futures", "spot"])
    ap.add_argument("--warmup", type=int, default=1000, help="bars of history for indicators")
    ap.add_argument("--fee-bps", type=float, default=4.0)
    ap.add_argument("--slip-bps", type=float, default=2.0)
    ap.add_argument("--leverage", type=float, default=1.0)
    ap.add_argument("--init", type=float, default=10_000.0)
    ap.add_argument("--state", default="state")
    ap.add_argument("--loop", action="store_true", help="poll forever instead of one pass")
    ap.add_argument("--every", type=int, default=60, help="poll seconds when --loop")
    a = ap.parse_args()

    strat = load_strategy(a.strategy, a.name)
    tag = f"{strat.label()}_{a.symbol}_{a.tf}".replace("/", "_")
    sdir = Path(a.state)
    book = PaperBook(sdir / f"{tag}.json", sdir / f"{tag}_ledger.csv", sdir / f"{tag}_equity.csv",
                     a.fee_bps, a.slip_bps, a.leverage, a.init)

    if not a.loop:
        run_once(book, strat, a.symbol, a.tf, a.market, a)
        return
    print(f"paper loop: {a.symbol} {a.tf} {strat.label()} every {a.every}s -- Ctrl+C to stop")
    while True:
        try:
            run_once(book, strat, a.symbol, a.tf, a.market, a)
        except Exception as e:  # noqa: BLE001
            print(f"  poll failed ({e}); retrying next cycle")
        time.sleep(a.every)


if __name__ == "__main__":
    main()
