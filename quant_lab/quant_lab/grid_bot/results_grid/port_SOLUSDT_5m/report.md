# Neutral Grid Report — SOLUSDT 5m (Binance Futures Grid (Neutral))

Range mode: AUTO-ATR (2d lookback, center=EMA50, ±1.5xATR14=0.2081) · Creation: 2026-09-03 00:00:00+00:00 @ 100.39
Simulated: 2026-09-03 00:00:00+00:00 → 2026-11-16 23:55:00+00:00 · 21600 bars (26.8% fully in range)

Grid: 99.3278 – 99.9521, 10 arithmetic grids, long, 1x, investment 250 USDT, maker 0.02% / taker 0.05%
Stops: 99.11966823120258 / 100.16020634008783 (atr mode) · funding modelled from CSV
Inventory caps: long=6 short=unlimited · ADX gate: off · ER gate: >= 0.3 pauses new longs · Re-center: after 12 closes outside (center=EMA50) · Stop-resume cooldown: 24 bars · Same-bar roundtrips: blocked · Forced-exit slip: 0.03%
Spacing check: min spacing 0.063% vs round-trip cost 0.040% = 1.6x (WARNING: spacing too tight for fees)
Worst case at bounds (full inventory): long@lower -1 USDT, short@upper +0 USDT (-0.3% / +0.0% of margin)
Trailing stop: OFF

## Result

- Net PnL: **-103.19 USDT (-41.28% of margin)**
- Realized (closed cells): -102.96 · Funding: -0.23 · Unrealized: +0.00
- Fees paid: 76.67 USDT · Fills: 6440 · Round trips: 2398 · Trailing-stop exits: 0
- Max drawdown (net equity): 104.50 USDT (41.80% of margin) · Worst net point: -104.33 · Max gross inventory: 251 USDT · Re-centers: 1
- Open inventory at end: +0.000000 SOL
- Buy & hold over same window: -28.76% · Excess: -12.52 pp
- **STOP HIT:** top bound @ 100.16 — inventory force-closed at taker (0 cells on last stop, 665 stops total), resumed after 24-bar cooldown.

## Caveats
- OHLC-bar simulation: biased in BOTH directions vs tick truth (see grid_engine.py). Use for config comparison, not capital sizing; fill counts are a lower-bound-style approximation and queue position is ignored.
- Fees are preset approximations (VIP-0 perp). Verify on the venue before live use.
- Tested ranges should hold >70% of bars in-range and be stable under ±neighborhood shifts.
