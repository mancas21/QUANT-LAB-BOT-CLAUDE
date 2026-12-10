"""
selftest_multivenue.py — proves the vendored multi-venue layer's mechanics.

Covers: (1) registry + multiplier normalization + offline venue parsers,
(2) measurement-integrity ledger (raw storage, direction=0/basis exclusions,
unclosed-bar refusal, significance gate), (3) tape persistence round-trip +
bar aggregation + bridge MarketState delta/imbalance.
Run: python selftest_multivenue.py   (exit 0 = all pass). No network used.
"""
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "venues"))

import pairs as P  # noqa: E402
import ledger as L  # noqa: E402
import recorder as RC  # noqa: E402
from tape import TapeRecorder, aggregate_bars, load_trades, feed_market_state  # noqa: E402
from market_state import MarketState  # noqa: E402
import binance as VB  # noqa: E402
import okx as VO  # noqa: E402
from fetch_venues import window_delta  # noqa: E402

results = []


def check(name, ok, detail=""):
    results.append(bool(ok))
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")


# --- 1. registry ------------------------------------------------------------- #
check("BTC/USD listed on 4 venues, floor 4",
      P.venues_for("BTC/USD") == ["binance", "okx", "kraken", "bybit"]
      and P.min_venues_for("BTC/USD") == 4)
check("registry owns symbols (Kraken BTC = XBTUSD, OKX = BTC-USDT-SWAP)",
      P.venue_symbol("BTC/USD", "kraken") == "XBTUSD"
      and P.venue_symbol("BTC/USD", "okx") == "BTC-USDT-SWAP")
px_okx, contracts, ctval = 4.38e-06, 17.0, 10_000_000.0
orig_notional = px_okx * contracts * ctval
conv_notional = (px_okx * P.venue_price_mult("1000PEPE/USD", "okx")) * \
                (contracts * P.venue_size_mult("1000PEPE/USD", "okx"))
check("PEPE multiplier normalization preserves notional",
      abs(orig_notional - conv_notional) < 1e-6,
      f"(orig {orig_notional:.2f} vs converted {conv_notional:.2f})")
# OKX ctVal measured live 2026-12-10 (/api/v5/public/instruments): size_mult = ctVal
ct_expected = {"BTC/USD": 0.01, "ETH/USD": 0.1, "XRP/USD": 100.0, "HYPE/USD": 0.1,
               "XAU/USD": 0.001, "ARB/USD": 10.0, "JUP/USD": 10.0,
               "SOL/USD": 1.0, "SUI/USD": 1.0, "SPCX/USD": 1.0, "NVDA/USD": 1.0}
ct_ok = all(P.venue_size_mult(p, "okx") == v for p, v in ct_expected.items())
check("OKX ctVal size multipliers match live measurement (2026-12-10)", ct_ok,
      f"({ {p: P.venue_size_mult(p, 'okx') for p in ct_expected} })")

# --- 1b. offline venue parsers ----------------------------------------------- #
trades = VB.parse_aggtrades([
    {"T": 1700000000000, "p": "100.5", "q": "2", "m": True},    # buyer is maker -> taker SOLD
    {"T": 1700000001000, "p": "100.6", "q": "3", "m": False},   # taker bought
])
check("binance aggTrades m-inversion (m=True -> sell)",
      [t["taker_side"] for t in trades] == ["sell", "buy"])
row = [1700000000000, 0, 0, 0, 0, 10.0, 1700000040000, 0, 0, 7.0, 0, 0]
bar = VB.cvd_from_klines(row, now_ms=1700000040000)
check("binance kline CVD delta = takerBuy - takerSell",
      bar.buy == 7.0 and bar.sell == 3.0 and bar.delta == 4.0 and bar.closed)

try:
    VO.parse_trades({"code": "51001", "msg": "Instrument ID does not exist", "data": []})
    okx_raised = False
except ValueError:
    okx_raised = True
check("okx error response raises (never empty-as-no-trades)", okx_raised)
book = VO.parse_ticker({"code": "0", "data": [
    {"bidPx": "100", "askPx": "100.2", "bidSz": "1", "askSz": "2"}]})
check("okx ticker book mid/spread", abs(book.mid - 100.1) < 1e-9 and abs(book.spread - 0.2) < 1e-9)

# --- 1c. window delta: absent is not zero ------------------------------------- #
w_trades = [
    {"ts": 1000.0, "price": 100.0, "size": 2.0, "taker_side": "buy"},
    {"ts": 1030.0, "price": 100.0, "size": 1.0, "taker_side": "sell"},
    {"ts": 900.0, "price": 100.0, "size": 50.0, "taker_side": "buy"},   # outside 60s window
]
b, s, d, n = window_delta(w_trades, 60.0, 1.0)
check("window_delta drops trades older than the window", (b, s, d, n) == (2.0, 1.0, 1.0, 2))
check("window_delta empty -> None (absent, not zero)", window_delta([], 60.0, 1.0) == (None, None, None, 0))
# OKX BTC contracts -> BTC via ctVal 0.01: 500 contracts buy = 5 BTC
b2, s2, d2, n2 = window_delta(
    [{"ts": 2000.0, "price": 47000.0, "size": 500.0, "taker_side": "buy"}],
    60.0, P.venue_size_mult("BTC/USD", "okx"))
check("OKX contract size normalized via ctVal (500 contracts = 5 BTC)",
      (b2, s2, d2, n2) == (5.0, 0.0, 5.0, 1), f"({b2},{s2},{d2},{n2})")

# --- 2. measurement ledger ----------------------------------------------------- #
with tempfile.TemporaryDirectory() as td:
    db = RC.open_db(Path(td) / "ledger.db")
    base_ts = 1_700_000_000.0

    # unclosed bar refused
    try:
        L.record_observation(db, "BTC/USD", base_ts, 1, 5, bar_closed=False)
        refused = False
    except ValueError:
        refused = True
    check("ledger refuses outcome from unclosed bar", refused)

    # raw storage: direction -1, raw forward -0.01 stored verbatim; directed = +0.01 at audit
    rid = L.record_observation(db, "SOL/USD", base_ts, -1, 5, ref_venue="binance")
    L.resolve_observation(db, rid, -0.01, int(base_ts * 1000) + 300_000)
    stored = db.execute("SELECT forward_return FROM verdicts WHERE id=?", (rid,)).fetchone()[0]
    dirvals = L.directed_returns(db, "SOL/USD")
    check("forward_return stored RAW, direction applied only at audit",
          stored == -0.01 and dirvals == [("SOL/USD", 0.01)],
          f"(stored={stored}, directed={dirvals})")

    # direction=0 retained but excluded
    for i in range(5):
        r = L.record_observation(db, "SOL/USD", base_ts + 60 * (i + 1), 0, 5, ref_venue="binance")
        L.resolve_observation(db, r, 0.05, int((base_ts + 60 * (i + 1)) * 1000) + 300_000)
    a_sol = L.audit_pair(db, "SOL/USD")
    check("direction=0 rows excluded from expectancy (n stays 1)",
          a_sol["n"] == 1 and a_sol["excluded"] == 5, f"({a_sol})")

    # price-basis-bad row excluded even when resolved
    r = L.record_observation(db, "SOL/USD", base_ts + 999, 1, 5,
                             ref_venue="okx", price_basis_ok=False)
    L.resolve_observation(db, r, 0.09, int((base_ts + 999) * 1000) + 300_000)
    a_sol2 = L.audit_pair(db, "SOL/USD")
    check("price_basis_ok=0 rows excluded from expectancy",
          a_sol2["n"] == 1 and a_sol2["excluded"] == 6)

    # significance gate: 60 directed losers -> suppress; 10 -> inconclusive
    for i in range(60):
        raw = -0.001 + (0.0002 if i % 2 else -0.0002)
        r = L.record_observation(db, "BTC/USD", base_ts + 60 * i, 1, 5, ref_venue="binance")
        L.resolve_observation(db, r, raw, int((base_ts + 60 * i) * 1000) + 300_000)
    for i in range(10):
        raw = -0.001 + (0.0002 if i % 2 else -0.0002)
        r = L.record_observation(db, "ETH/USD", base_ts + 60 * i, 1, 5, ref_venue="binance")
        L.resolve_observation(db, r, raw, int((base_ts + 60 * i) * 1000) + 300_000)
    a_btc = L.audit_pair(db, "BTC/USD")
    a_eth = L.audit_pair(db, "ETH/USD")
    check("significance gate: n>=50 & t<=-1.65 & mean<0 -> suppress",
          a_btc["verdict"] == "suppress" and a_btc["n"] == 60,
          f"(mean={a_btc['mean']}, t={a_btc['t']:.2f})")
    check("significance gate: small n -> inconclusive despite negative mean",
          a_eth["verdict"] == "inconclusive" and a_eth["n"] == 10)

    # exit bar containing the decision refused at resolve
    r = L.record_observation(db, "ETH/USD", base_ts + 5000, 1, 5, ref_venue="binance")
    try:
        L.resolve_observation(db, r, 0.01, int((base_ts + 5000) * 1000))  # close == ts
        contained_refused = False
    except ValueError:
        contained_refused = True
    check("resolve refuses exit close at/before observation ts", contained_refused)
    db.close()   # Windows: release the file handle before TemporaryDirectory cleanup

# --- 3. tape persistence + aggregation + bridge state -------------------------- #
with tempfile.TemporaryDirectory() as td:
    rec = TapeRecorder(Path(td) / "tape.jsonl", Path(td) / "depth.jsonl")
    rec.append_trade("BTCUSDT", 0, 100.0, 2.0, "buy")
    rec.append_trade("BTCUSDT", 1000, 101.0, 1.0, "sell")
    rec.append_trade("BTCUSDT", 61_000, 102.0, 3.0, "buy")
    rec.append_trade_dict("BTCUSDT", {"ts": 61.5, "price": 103.0, "size": 1.0, "taker_side": "sell"})
    loaded = load_trades(Path(td) / "tape.jsonl", "BTCUSDT")
    check("tape persistence round-trip", len(loaded) == 4 and loaded[0]["size"] == 2.0)
    bars = aggregate_bars(loaded, interval_ms=60_000)
    ok_agg = (len(bars) == 2 and bars[0]["buy"] == 2.0 and bars[0]["sell"] == 1.0
              and bars[0]["delta"] == 1.0 and bars[0]["cvd"] == 1.0
              and bars[1]["delta"] == 2.0 and bars[1]["cvd"] == 3.0 and bars[1]["n_trades"] == 2)
    check("tape bar aggregation delta/CVD hand-checked", ok_agg, f"({bars})")

state = MarketState(["BTCUSDT"])
now_ms = int(time.time() * 1000)
state.set_depth("BTCUSDT", [[99.0, 2.0], [98.0, 1.0]], [[100.0, 1.0], [101.0, 3.0]], ts_ms=now_ms)
dom = state.dom("BTCUSDT")
feed_market_state(state, "BTCUSDT", {"ts": now_ms / 1000.0, "price": 100.0, "size": 2.0, "taker_side": "buy"})
feed_market_state(state, "BTCUSDT", {"ts": now_ms / 1000.0, "price": 100.0, "size": 0.5, "taker_side": "sell"})
cvd = state.cvd("BTCUSDT")
check("bridge MarketState depth imbalance (bids 3 vs asks 4)",
      dom["available"] and abs(dom["imbalance_pct"] - (-100.0 / 7.0)) < 1e-9,
      f"({dom.get('imbalance_pct')})")
check("bridge MarketState delta from taker sides (buy2 - sell0.5)",
      cvd["delta_qty"] == 1.5 and cvd["buy_qty"] == 2.0 and cvd["sell_qty"] == 0.5,
      f"(delta={cvd['delta_qty']})")

print(f"\n{sum(results)}/{len(results)} checks passed")
sys.exit(0 if all(results) else 1)
