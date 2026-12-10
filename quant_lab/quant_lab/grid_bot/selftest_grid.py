"""
selftest_grid.py — proves the grid engine mechanics before any grid is trusted.

Checks: level construction, neutral cell modes, direction-filter re-normalization,
hand-computed round-trip PnL under the conservative OHLC sweep, stop-breach
force-close at taker + halt, funding sign, CSV loading of real lab data.
Run: python selftest_grid.py   (exit 0 = all pass)
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from grid_engine import (Bar, GridConfig, _atr_series, build_cells,  # noqa: E402
                         build_levels, load_bars_csv, run_backtest,
                         spacing_report, worst_case_bounds)
from run_grid import suggest_range_atr  # noqa: E402

results = []


def check(name, ok, detail=""):
    results.append(bool(ok))
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")


def bar(ts, o, h, l, c, f=0.0):
    return Bar(ts=int(ts), open=o, high=h, low=l, close=c, funding_rate=f)


# 1. arithmetic levels: endpoints + equal steps
cfg = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic")
lv = build_levels(cfg)
check("arithmetic levels endpoints/step",
      abs(lv[0] - 90) < 1e-9 and abs(lv[-1] - 110) < 1e-9 and abs(lv[1] - lv[0] - 2) < 1e-9)

# 2. geometric levels: constant ratio, endpoints
cfg_g = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="geometric")
lg = build_levels(cfg_g)
ratios = [lg[i + 1] / lg[i] for i in range(10)]
check("geometric levels constant ratio/endpoints",
      abs(lg[0] - 90) < 1e-9 and abs(lg[-1] - 110) < 1e-6
      and max(ratios) - min(ratios) < 1e-12)

# 3. neutral modes around creation price 100 (arithmetic 90..110 step2)
cells = build_cells(lv, 100.0, cfg)
below = [c for c in cells if c.upper <= 100]
above = [c for c in cells if c.lower >= 100]
check("neutral modes: below=start long, above=start short",
      len(below) == 5 and all(c.mode == "long" for c in below)
      and len(above) == 5 and all(c.mode == "short" for c in above),
      f"(long={len(below)} short={len(above)})")

# 4. direction filter re-normalizes notional (investment*leverage over remaining cells)
cfg_l = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                   investment_usd=1000.0, leverage=2.0, direction="long")
cells_l = build_cells(build_levels(cfg_l), 100.0, cfg_l)
tot_notional = sum(c.qty * (c.lower + c.upper) / 2 for c in cells_l)
check("long-only filter keeps half the cells, notional re-normalized",
      len(cells_l) == 5 and abs(tot_notional - 2000.0) < 1e-6,
      f"(cells={len(cells_l)} notional={tot_notional:.2f})")

# 5. hand-computed oscillation: plunge through all long cells, then sweep back up.
#    arithmetic 90..110 step2, investment 1000 lev1 neutral -> 10 cells, 100 notional each.
cfg5 = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                  investment_usd=1000.0, leverage=1.0, direction="neutral",
                  maker_fee_pct=0.02, taker_fee_pct=0.05, use_funding=False)
bars5 = [bar(1, 100, 100, 89, 89),      # bear sweep: opens long cells at 99,97,...,90 triggers(at cell lowers)
         bar(2, 89, 111, 89, 111)]      # bull sweep: closes every long cell at its upper
r5 = run_backtest(cfg5, bars5)
cells5 = build_cells(build_levels(cfg5), 100.0, cfg5)
exp_gross = sum((c.upper - c.lower) * c.qty for c in cells5 if c.mode == "long")
exp_fees = sum(2 * c.qty * (c.lower + c.upper) / 2 * 0.0002 for c in cells5 if c.mode == "long") \
    if False else None
# maker fee per fill = trigger*qty*0.02% ; open at lower, close at upper
exp_fees = sum(c.qty * (c.lower + c.upper) * 0.0002 for c in cells5 if c.mode == "long")
exp_realized = exp_gross - exp_fees
check("oscillation round trips == long cells below start",
      r5.round_trips == 5, f"(round_trips={r5.round_trips})")
check("oscillation realized matches hand computation",
      abs(r5.realized_pnl - exp_realized) < 1e-6,
      f"(got {r5.realized_pnl:.6f}, expected {exp_realized:.6f})")
exp_net_short = -sum(c.qty for c in cells5 if c.mode == "short")
check("sweep up closes longs and opens all short cells (neutral)",
      abs(r5.final_net_qty - exp_net_short) < 1e-9,
      f"(got {r5.final_net_qty:.6f}, expected {exp_net_short:.6f})")

# 6. stop breach: halt + force-close inventory at taker
cfg6 = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                  investment_usd=1000.0, leverage=1.0, maker_fee_pct=0.02, taker_fee_pct=0.05,
                  stop_bottom=85.0, use_funding=False)
bars6 = [bar(1, 100, 100, 89, 89),       # opens long cells
         bar(2, 89, 89, 84, 84),         # low 84 <= stop 85 -> halt, force-close at 85 taker
         bar(3, 84, 200, 84, 200)]       # must NOT be simulated
r6 = run_backtest(cfg6, bars6)
check("stop breach halts simulation at the breaching bar",
      r6.stop_hit is not None and r6.stop_hit[2] == "bottom" and r6.bars_total == 2,
      f"(bars_total={r6.bars_total})")
check("stop breach force-closes held cells", r6.forced_cells == 5,
      f"(forced={r6.forced_cells})")
check("stop breach leaves no open inventory", abs(r6.final_net_qty) < 1e-12)

# 7. funding sign: long pays positive funding; disabled flag zeroes it
cfg7 = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                  investment_usd=1000.0, leverage=1.0, use_funding=True)
bars7 = [bar(1, 100, 100, 89, 89),
         bar(2, 89, 89.5, 89, 89.5, f=0.001)]   # funded bar, no level crossed (89..89.5)
r7 = run_backtest(cfg7, bars7)
cfg7b = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                   investment_usd=1000.0, leverage=1.0, use_funding=False)
r7b = run_backtest(cfg7b, bars7)
check("funding: net long pays when rate > 0", r7.funding_pnl < 0,
      f"(funding_pnl={r7.funding_pnl:.4f})")
check("funding disabled -> zero funding PnL", r7b.funding_pnl == 0.0)

# 8. real lab CSV loads chronologically with funding column
data_path = Path(__file__).parent.parent / "data" / "BTCUSDT_1h.csv"
if data_path.exists():
    bars8 = load_bars_csv(data_path)
    ts = [b.ts for b in bars8]
    check("real BTC 1h CSV loads sorted, funding present",
          len(bars8) == 25224 and ts == sorted(ts) and any(b.funding_rate != 0 for b in bars8),
          f"(bars={len(bars8)})")
else:
    check("real BTC 1h CSV loads sorted, funding present", False, f"(missing {data_path})")

# 9. trailing stop (pct): cell opens at 98, close ratchets stop to 99*0.98=97.02,
#    next bar's low 96.5 triggers a taker exit AT 97.02; no same-bar re-open
cfg9 = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                  investment_usd=1000.0, leverage=1.0, maker_fee_pct=0.02, taker_fee_pct=0.05,
                  trail_mode="pct", trail_pct=2.0, use_funding=False)
bars9 = [bar(1, 100, 100, 97, 99),       # opens long cell 98-100 @98; close 99 -> stop 97.02
         bar(2, 99, 99, 96.5, 97)]      # low 96.5 <= 97.02 -> trailing exit @97.02 (taker)
r9 = run_backtest(cfg9, bars9)
trail_fills = [f for f in r9.fills if f["reason"] == "trailing-stop"]
check("trailing stop triggers intrabar at ratcheted level",
      r9.trail_closes == 1 and len(trail_fills) == 1
      and abs(trail_fills[0]["level"] - 97.02) < 1e-9,
      f"(trail_closes={r9.trail_closes}, fills={[(f['level'], f['reason']) for f in trail_fills]})")
exp_trail_fee = trail_fills[0]["qty"] * 97.02 * 0.0005 if trail_fills else -1
check("trailing exit pays taker fee",
      bool(trail_fills) and abs(trail_fills[0]["fee"] - exp_trail_fee) < 1e-9)
check("trail-closed cell does not re-open same bar",
      abs(r9.final_net_qty) < 1e-12 and not any(f["action"] == "open" and f["ts"] == 2 for f in r9.fills))

# 10. trailing stop gap-through: bar opens below the stop -> fills at the open
bars10 = [bar(1, 100, 100, 97, 99),
          bar(2, 96.5, 97, 95, 96)]      # open 96.5 < stop 97.02 -> fill at open 96.5
r10 = run_backtest(cfg9, bars10)
tf10 = [f for f in r10.fills if f["reason"] == "trailing-stop"]
check("trailing stop gap-through fills at the open",
      r10.trail_closes == 1 and bool(tf10) and abs(tf10[0]["level"] - 96.5) < 1e-9)

# 11. trail off (default) leaves the cell open; atr mode needs ATR warmup bars
cfg11 = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                   investment_usd=1000.0, leverage=1.0, use_funding=False)
r11 = run_backtest(cfg11, bars9)
check("trailing off -> no trail exits, cell stays open",
      r11.trail_closes == 0 and r11.final_net_qty > 0)
cfg12 = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                   investment_usd=1000.0, leverage=1.0, trail_mode="atr", trail_atr_mult=2.0,
                   use_funding=False)
r12 = run_backtest(cfg12, bars9)
check("atr trail mode runs (no stops before ATR warmup)",
      r12.trail_closes == 0 and r12.final_net_qty > 0)

# 12. spacing vs round-trip cost: wide spacing clears fees comfortably; tight does not
cfg12 = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="geometric",
                   maker_fee_pct=0.02)
sp = spacing_report(cfg12, build_levels(cfg12))
check("spacing check: 60-grid-equivalent spacing clears costs (multiple >= 3)",
      sp["spacing_ok"] and sp["spacing_cost_multiple"] >= 3.0,
      f"(spacing {sp['min_spacing_pct']:.3f}% vs RT cost {sp['roundtrip_cost_pct']:.3f}% = {sp['spacing_cost_multiple']:.1f}x)")
cfg12b = GridConfig(symbol="T", lower=90, upper=110, num_grids=200, grid_type="geometric",
                    maker_fee_pct=0.05)
spb = spacing_report(cfg12b, build_levels(cfg12b))
check("spacing check: over-tight spacing flagged (multiple < 3)",
      not spb["spacing_ok"], f"(multiple {spb['spacing_cost_multiple']:.2f}x)")

# 13. worst-case bounds: full long inventory marked at lower bound (hand value ~-20.79)
cfg13 = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                   investment_usd=1000.0, leverage=1.0, maker_fee_pct=0.02)
cells13 = build_cells(build_levels(cfg13), 100.0, cfg13)
wc = worst_case_bounds(cfg13, cells13)
check("worst-case long book at lower bound matches hand computation",
      abs(wc["worst_long_at_lower"] - (-20.79)) < 0.1 and wc["worst_short_at_upper"] < 0,
      f"({wc})")

# 14. inventory cap: max 1 long cell filled despite plunge through all long levels
cfg14 = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                   investment_usd=1000.0, leverage=1.0, max_long_cells=1, use_funding=False)
bars14 = [bar(1, 100, 100, 89, 89), bar(2, 89, 89, 89, 89)]
r14 = run_backtest(cfg14, bars14)
long_opens = [f for f in r14.fills if f["action"] == "open" and f["cell_mode"] == "long"]
check("inventory cap: exactly 1 long cell opens on plunge", len(long_opens) == 1,
      f"(opens={len(long_opens)})")

# 15. ADX regime gate: monotonic uptrend prefix (ADX high) blocks new opens; off allows
trend = [bar(i, 100 + i, 100 + i + 0.2, 100 + i - 0.2, 100 + i + 0.5) for i in range(30)]
trend.append(bar(30, 130, 130, 89, 89))
cfg15 = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                   investment_usd=1000.0, leverage=1.0, use_funding=False)
r15_off = run_backtest(cfg15, trend, start_idx=30)
cfg15g = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                    investment_usd=1000.0, leverage=1.0, use_funding=False, adx_gate_thresh=25.0)
r15_gate = run_backtest(cfg15g, trend, start_idx=30)
opens_off = sum(1 for f in r15_off.fills if f["action"] == "open")
opens_gate = sum(1 for f in r15_gate.fills if f["action"] == "open")
check("ADX gate blocks opens in trend (vs ungated opens)",
      opens_gate == 0 and opens_off > 0, f"(gate opens={opens_gate}, off opens={opens_off})")

# 16. re-centering: 2 consecutive closes below range -> liquidate + rebuild around close
cfg16 = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                   investment_usd=1000.0, leverage=1.0, use_funding=False, recenter_after_bars=2)
bars16 = [bar(1, 100, 100, 89, 89), bar(2, 89, 89, 89, 89), bar(3, 89, 89, 89, 89)]
r16 = run_backtest(cfg16, bars16)
check("re-center triggers once, rebuilds range [79,99] around close 89",
      r16.recenters == 1 and abs(r16.final_lower - 79.0) < 1e-9
      and abs(r16.final_upper - 99.0) < 1e-9
      and any(f["reason"] == "recenter" for f in r16.fills),
      f"(recenters={r16.recenters}, range={r16.final_lower}-{r16.final_upper})")

# 17. ATR-scaled auto range: symmetric around creation close, width = 2*k*ATR
bars17 = [bar(i, 100 + 0.5 * i, 100 + 0.5 * i + 0.3, 100 + 0.5 * i - 0.3, 100 + 0.5 * i + 0.2)
          for i in range(100)]
lo17, hi17, start17, atr17 = suggest_range_atr(bars17, 30, 20.0)
px17 = bars17[29].close
check("ATR range symmetric around creation close, width 2*k*ATR",
      start17 == 30 and abs((hi17 - px17) - (px17 - lo17)) < 1e-9
      and abs((hi17 - lo17) - 40.0 * atr17) < 1e-6,
      f"(px={px17}, atr={atr17:.4f}, range={lo17:.2f}-{hi17:.2f})")

# 18. ER gate (buys only, causal): monotonic trend ER~1 blocks long opens at 0.30
cfg18 = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                   investment_usd=1000.0, leverage=1.0, use_funding=False)
r18_off = run_backtest(cfg18, trend, start_idx=30)   # trend list from check 15
cfg18g = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                    investment_usd=1000.0, leverage=1.0, use_funding=False, er_gate_max=0.30)
r18_gate = run_backtest(cfg18g, trend, start_idx=30)
lo_off = sum(1 for f in r18_off.fills if f["action"] == "open" and f["cell_mode"] == "long")
lo_gate = sum(1 for f in r18_gate.fills if f["action"] == "open" and f["cell_mode"] == "long")
check("ER gate blocks long opens in trend (ER~1 >= 0.30), off allows them",
      lo_gate == 0 and lo_off > 0, f"(gate long opens={lo_gate}, off={lo_off})")

# 19. no-same-bar round trip: plunge+recover in ONE bar fabricates trips unless blocked
bars19 = [bar(1, 100, 100, 89, 100)]
cfg19 = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                   investment_usd=1000.0, leverage=1.0, use_funding=False)
r19_off = run_backtest(cfg19, bars19)
cfg19b = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                    investment_usd=1000.0, leverage=1.0, use_funding=False,
                    no_same_bar_roundtrip=True)
r19_on = run_backtest(cfg19b, bars19)
check("no-same-bar-roundtrip blocks same-bar closes (0 trips vs 5 ungated)",
      r19_on.round_trips == 0 and r19_off.round_trips == 5,
      f"(on={r19_on.round_trips}, off={r19_off.round_trips})")

# 20. forced-exit slippage: trailing fill at 97.02 slips 0.1% against -> 96.92298
cfg20 = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                   investment_usd=1000.0, leverage=1.0, maker_fee_pct=0.02, taker_fee_pct=0.05,
                   trail_mode="pct", trail_pct=2.0, use_funding=False, forced_slip_pct=0.1)
r20 = run_backtest(cfg20, bars9)
tf20 = [f for f in r20.fills if f["reason"] == "trailing-stop"]
check("forced slip applied to trailing exit (97.02 * 0.999)",
      len(tf20) == 1 and abs(tf20[0]["level"] - 97.02 * 0.999) < 1e-6,
      f"({tf20[0]['level'] if tf20 else None})")

# 21. stop-resume: stop force-closes, 2 flat bars, rebuild [79,99], trading resumes
cfg21 = GridConfig(symbol="T", lower=90, upper=110, num_grids=10, grid_type="arithmetic",
                   investment_usd=1000.0, leverage=1.0, maker_fee_pct=0.02, taker_fee_pct=0.05,
                   stop_bottom=85.0, use_funding=False, stop_resume_cooldown_bars=2)
bars21 = [bar(1, 100, 100, 89, 89), bar(2, 89, 89, 84, 84),
          bar(3, 89, 89, 89, 89), bar(4, 89, 89, 89, 89), bar(5, 89, 101, 89, 101)]
r21 = run_backtest(cfg21, bars21)
flat3 = not any(f["ts"] == 3 for f in r21.fills)
check("stop-resume: stops_count=1, no halt, flat during cooldown, range rebuilt",
      r21.stops_count == 1 and r21.bars_total == 5 and flat3
      and abs(r21.final_lower - 79.0) < 1e-9 and r21.final_net_qty < 0,
      f"(stops={r21.stops_count}, bars={r21.bars_total}, net_qty={r21.final_net_qty:.4f})")

# 22. ATR range centered on EMA midline at creation (lags close in an uptrend)
lo22, hi22, st22, atr22 = suggest_range_atr(bars17, 30, 20.0, midline_span=50)
import pandas as _pd  # noqa: E402
ema29 = float(_pd.Series([b.close for b in bars17]).ewm(span=50, adjust=False).mean().iloc[29])
check("ATR range centered on EMA50 at creation when midline_span set",
      abs((lo22 + hi22) / 2 - ema29) < 1e-9 and ema29 < bars17[29].close,
      f"(center={(lo22 + hi22) / 2:.4f}, ema50={ema29:.4f}, close={bars17[29].close})")

print(f"\n{sum(results)}/{len(results)} checks passed")
sys.exit(0 if all(results) else 1)
