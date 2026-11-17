"""
engine.py - minimal, honest, bar-based backtester (research only, no live orders).

Execution model (no look-ahead):
  * A strategy sees bars 0..t and returns its TARGET position at the CLOSE of bar t
    (+1 long, -1 short, 0 flat).
  * The engine fills that change at the OPEN of bar t+1.
  * Fees (bps of notional) and slippage (bps against you) are charged on every fill,
    including stop exits and the final forced close.
  * Stops are checked intrabar with high/low. Gaps through the stop fill at the open.
  * After a stop-out the engine stays flat until the signal resets (changes), so a
    strategy that still says "long" does not instantly re-enter.
  * Optional `funding_rate` column: rate applied to open notional on the bars where it
    is non-zero (long pays when positive). Leave it out and funding is ignored (flagged).
"""
from __future__ import annotations

import numpy as np
import pandas as pd

OHLC = ["open", "high", "low", "close"]


# ----------------------------------------------------------------------------- data
def load_ohlcv(path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df.columns = [str(c).strip().lower() for c in df.columns]
    tcol = next((c for c in ("timestamp", "time", "datetime", "date", "open_time", "open time")
                 if c in df.columns), None)
    if tcol is None:
        raise ValueError(f"{path}: no time column (timestamp/time/datetime/date/open_time)")
    t = df[tcol]
    if not pd.api.types.is_numeric_dtype(t):          # numbers stored as strings (common in exchange exports)
        tn = pd.to_numeric(t, errors="coerce")
        if tn.notna().all():
            t = tn
    if pd.api.types.is_numeric_dtype(t):
        first = float(t.dropna().iloc[0])
        if first > 1e14:
            unit = "us"
        elif first > 1e11:
            unit = "ms"
        else:
            unit = "s"
        idx = pd.to_datetime(t, unit=unit, utc=True)
    else:
        idx = pd.to_datetime(t, utc=True)
    df = df.drop(columns=[tcol])
    df.index = pd.DatetimeIndex(idx, name="time")
    missing = [c for c in OHLC if c not in df.columns]
    if missing:
        raise ValueError(f"{path}: missing columns {missing}")
    df = df.sort_index()
    dupes = int(df.index.duplicated().sum())
    df = df[~df.index.duplicated(keep="first")]
    df.attrs["dup_timestamps"] = dupes
    return df


def data_report(df: pd.DataFrame) -> dict:
    step = df.index.to_series().diff().dropna()
    med = step.median()
    o, h, l, c = (df[x] for x in OHLC)
    bad = ((h < l) | (h < pd.concat([o, c], axis=1).max(axis=1)) |
           (l > pd.concat([o, c], axis=1).min(axis=1))).sum()
    return dict(
        bars=len(df), start=str(df.index[0]), end=str(df.index[-1]), step=str(med),
        gaps=int((step > 1.5 * med).sum()), bad_bars=int(bad),
        nans=int(df[OHLC].isna().sum().sum()),
        dupes=int(df.attrs.get("dup_timestamps", 0)),
        has_funding="funding_rate" in df.columns,
        bars_per_year=365.25 * 86400 / med.total_seconds(),  # crypto trades 24/7
    )


# ------------------------------------------------------------------------ strategy API
class Strategy:
    """Subclass and implement signals(). Must use only data up to each bar (no shift(-n)).
    signals() returns the TARGET position at each bar close: +1 / -1 / 0 (fractions are
    collapsed to their sign, so 0.5 and 1.0 are the same position).
    stop_distance() values must be knowable AT that bar's close (computed from bars <= t);
    the engine reads the value at the signal bar for the next-bar entry -- do NOT shift(1)."""
    name = "base"
    stop_pct = None        # fixed stop as fraction of entry price, e.g. 0.03
    allow_short = True
    source = ""            # where the strategy came from (file / site)

    def signals(self, df: pd.DataFrame) -> pd.Series:
        raise NotImplementedError

    def stop_distance(self, df: pd.DataFrame):
        """Optional: Series of stop distance in PRICE units known at each bar close
        (e.g. 1.5 * ATR, computed from bars <= t, NOT shifted). The value at the signal
        bar is used when the trade opens."""
        return None

    def label(self) -> str:
        return self.name


def _signals(strat, df) -> np.ndarray:
    s = pd.Series(strat.signals(df))
    if len(s) != len(df):
        raise ValueError(f"{strat.label()}: signals length {len(s)} != {len(df)}")
    s = s.set_axis(df.index).fillna(0.0)
    s = np.sign(s.to_numpy(float))
    if not getattr(strat, "allow_short", True):
        s = np.where(s < 0, 0.0, s)
    return s


def check_lookahead(strat, df, n_checks: int = 8) -> list:
    """Re-run the strategy on truncated history; the last signal must equal the signal the
    full-history run gave at that same bar. Any mismatch means it used future data."""
    full = _signals(strat, df)
    n = len(df)
    ks = np.unique(np.linspace(int(n * 0.3), n - 2, n_checks).astype(int))
    bad = []
    for k in ks:
        part = _signals(strat, df.iloc[: k + 1])[-1]
        if part != full[k]:
            bad.append(int(k))
    return bad


# ----------------------------------------------------------------------------- engine
def backtest(df, strat, fee_bps=4.0, slip_bps=2.0, leverage=1.0, init=10_000.0):
    fee, slip = fee_bps / 1e4, slip_bps / 1e4
    n = len(df)
    sig = _signals(strat, df)
    o, h, l, c = (df[x].to_numpy(float) for x in OHLC)
    fund = (df["funding_rate"].fillna(0.0).to_numpy(float)
            if "funding_rate" in df.columns else np.zeros(n))
    sdist = strat.stop_distance(df)
    sdist = (pd.Series(sdist).set_axis(df.index).to_numpy(float) if sdist is not None
             else np.full(n, np.nan))
    stop_pct = getattr(strat, "stop_pct", None)

    cash, qty, side = float(init), 0.0, 0
    entry_px = entry_fee = fund_acc = eq_entry = 0.0
    entry_i, stop_px, blocked, bars_in = 0, np.nan, 0, 0
    equity = np.empty(n)
    trades = []

    def exit_pos(i, raw, reason):
        nonlocal cash, qty, side
        fill = raw * (1 - slip) if qty > 0 else raw * (1 + slip)
        cash += qty * fill
        f = abs(qty * fill) * fee
        cash -= f
        pnl = qty * (fill - entry_px) - entry_fee - f + fund_acc
        trades.append(dict(entry_time=df.index[entry_i], exit_time=df.index[i], side=side,
                           entry_px=entry_px, exit_px=fill, pnl=pnl, ret=pnl / eq_entry,
                           bars=i - entry_i, reason=reason))
        qty, side = 0.0, 0

    def enter_pos(i, s):
        nonlocal cash, qty, side, entry_px, entry_fee, fund_acc, eq_entry, entry_i, stop_px
        fill = o[i] * (1 + slip) if s > 0 else o[i] * (1 - slip)
        eq_entry = cash
        qty = s * leverage * cash / fill
        cash -= qty * fill
        entry_fee = abs(qty * fill) * fee
        cash -= entry_fee
        side, entry_px, entry_i, fund_acc = s, fill, i, 0.0
        d = sdist[i - 1]
        if np.isnan(d) and stop_pct:
            d = stop_pct * fill
        stop_px = fill - s * d if not np.isnan(d) else np.nan

    for i in range(n):
        if side != 0 and fund[i] != 0:                       # funding on carried position
            fc = qty * c[i] * fund[i]
            cash -= fc
            fund_acc -= fc
        if i > 0:                                            # act on prior bar's close signal
            want = int(sig[i - 1])
            if blocked and want != blocked:
                blocked = 0
            if blocked:
                want = 0
            if want != side:
                if side != 0:
                    exit_pos(i, o[i], "signal")
                if want != 0:
                    enter_pos(i, want)
        if side != 0 and not np.isnan(stop_px):              # intrabar stop
            if side > 0 and l[i] <= stop_px:
                blocked = side
                exit_pos(i, min(stop_px, o[i]), "stop")
            elif side < 0 and h[i] >= stop_px:
                blocked = side
                exit_pos(i, max(stop_px, o[i]), "stop")
        if side != 0:
            bars_in += 1
        equity[i] = cash + qty * c[i]

    if side != 0:                                            # forced close, costs included
        exit_pos(n - 1, c[-1], "end")
        equity[-1] = cash

    eq = pd.Series(equity, index=df.index)
    tr = pd.DataFrame(trades)
    return dict(equity=eq, trades=tr, bars_in=bars_in)


def buy_and_hold(df, fee_bps=4.0, slip_bps=2.0, init=10_000.0):
    fee, slip = fee_bps / 1e4, slip_bps / 1e4
    px = df["open"].iloc[0] * (1 + slip)
    q = init / (px * (1 + fee))
    eq = q * df["close"].to_numpy(float)
    eq[-1] = q * df["close"].iloc[-1] * (1 - slip) * (1 - fee)
    return pd.Series(eq, index=df.index)


# ---------------------------------------------------------------------------- metrics
def max_drawdown(eq) -> float:
    a = np.asarray(eq, float)
    peak = np.maximum.accumulate(a)
    return float(((a - peak) / peak).min())


def metrics(df, res, bh, bars_per_year, init=10_000.0, min_trades=30) -> dict:
    eq, tr = res["equity"], res["trades"]
    eq_full = np.concatenate([[init], eq.to_numpy()])
    total = eq.iloc[-1] / init - 1
    bh_total = bh.iloc[-1] / init - 1
    r = eq.pct_change().dropna()
    sharpe = float(r.mean() / r.std() * np.sqrt(bars_per_year)) if r.std() > 0 else np.nan

    n_tr = len(tr)
    if n_tr:
        wins, losses = tr.loc[tr.pnl > 0, "pnl"].sum(), -tr.loc[tr.pnl < 0, "pnl"].sum()
        pf = wins / losses if losses > 0 else np.inf
        wr = float((tr.pnl > 0).mean())
    else:
        pf = wr = np.nan

    edges = np.linspace(0, len(eq) - 1, 4).astype(int)       # three equal time slices
    e = eq.to_numpy()
    starts = [init, e[edges[1]], e[edges[2]]]
    ends = [e[edges[1]], e[edges[2]], e[edges[3]]]
    periods = [b / a - 1 for a, b in zip(starts, ends)]

    m = dict(total_return=total, max_dd=max_drawdown(eq_full), win_rate=wr, profit_factor=pf,
             trades=n_tr, bh_return=bh_total, bh_max_dd=max_drawdown(np.concatenate([[init], bh])),
             excess_vs_bh=total - bh_total, sharpe=sharpe,
             exposure=res["bars_in"] / len(eq), period_returns=periods)
    dd = abs(m["max_dd"])
    m["calmar"] = total / dd if dd > 0 else np.nan
    flags = []
    if total <= 0:
        flags.append("LOSES_MONEY")
    if total <= bh_total:
        flags.append("LOSES_TO_BH")
    if n_tr < min_trades:
        flags.append("FEW_TRADES")
    if sum(p > 0 for p in periods) < 2:
        flags.append("ONE_PERIOD")
    m["flags"] = flags
    return m
