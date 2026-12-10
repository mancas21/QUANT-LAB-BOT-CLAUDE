# Neutral Grid Report — SUIUSDT 5m (Binance Futures Grid (Neutral))

Range mode: AUTO-ATR (2d lookback, center=EMA50, ±1.5xATR14=0.002707) · Creation: 2026-09-03 00:00:00+00:00 @ 0.7458
Simulated: 2026-09-03 00:00:00+00:00 → 2026-11-16 23:55:00+00:00 · 21600 bars (24.5% fully in range)

Grid: 0.734096 – 0.742217, 10 arithmetic grids, long, 1x, investment 250 USDT, maker 0.02% / taker 0.05%
Stops: 0.7313891619535672 / 0.7449245558530174 (atr mode) · funding modelled from CSV
Inventory caps: long=6 short=unlimited · ADX gate: off · ER gate: >= 0.3 pauses new longs · Re-center: after 12 closes outside (center=EMA50) · Stop-resume cooldown: 24 bars · Same-bar roundtrips: blocked · Forced-exit slip: 0.03%
Spacing check: min spacing 0.110% vs round-trip cost 0.040% = 2.7x (WARNING: spacing too tight for fees)
Worst case at bounds (full inventory): long@lower -1 USDT, short@upper +0 USDT (-0.5% / +0.0% of margin)
Trailing stop: OFF

## Result

- Net PnL: **-122.89 USDT (-49.16% of margin)**
- Realized (closed cells): -122.58 · Funding: -0.35 · Unrealized: +0.04
- Fees paid: 84.67 USDT · Fills: 7200 · Round trips: 2753 · Trailing-stop exits: 0
- Max drawdown (net equity): 124.65 USDT (49.86% of margin) · Worst net point: -124.10 · Max gross inventory: 252 USDT · Re-centers: 1
- Open inventory at end: +138.976057 SUI
- Buy & hold over same window: -3.51% · Excess: -45.64 pp
- **STOP HIT:** top bound @ 0.744925 — inventory force-closed at taker (0 cells on last stop, 656 stops total), resumed after 24-bar cooldown.

## Caveats
- OHLC-bar simulation: biased in BOTH directions vs tick truth (see grid_engine.py). Use for config comparison, not capital sizing; fill counts are a lower-bound-style approximation and queue position is ignored.
- Fees are preset approximations (VIP-0 perp). Verify on the venue before live use.
- Tested ranges should hold >70% of bars in-range and be stable under ±neighborhood shifts.
