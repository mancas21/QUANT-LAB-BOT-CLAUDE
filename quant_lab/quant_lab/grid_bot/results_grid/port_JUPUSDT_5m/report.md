# Neutral Grid Report — JUPUSDT 5m (Binance Futures Grid (Neutral))

Range mode: AUTO-ATR (2d lookback, center=EMA50, ±1.5xATR14=0.001027) · Creation: 2026-09-03 00:00:00+00:00 @ 0.2236
Simulated: 2026-09-03 00:00:00+00:00 → 2026-11-16 23:55:00+00:00 · 21600 bars (25.4% fully in range)

Grid: 0.216668 – 0.219748, 10 arithmetic grids, long, 1x, investment 250 USDT, maker 0.02% / taker 0.05%
Stops: 0.21564096708468303 / 0.22077466700294676 (atr mode) · funding modelled from CSV
Inventory caps: long=6 short=unlimited · ADX gate: off · ER gate: >= 0.3 pauses new longs · Re-center: after 12 closes outside (center=EMA50) · Stop-resume cooldown: 24 bars · Same-bar roundtrips: blocked · Forced-exit slip: 0.03%
Spacing check: min spacing 0.140% vs round-trip cost 0.040% = 3.5x (OK)
Worst case at bounds (full inventory): long@lower -2 USDT, short@upper +0 USDT (-0.7% / +0.0% of margin)
Trailing stop: OFF

## Result

- Net PnL: **-113.65 USDT (-45.46% of margin)**
- Realized (closed cells): -113.66 · Funding: +0.01 · Unrealized: +0.00
- Fees paid: 83.65 USDT · Fills: 7194 · Round trips: 2815 · Trailing-stop exits: 0
- Max drawdown (net equity): 113.65 USDT (45.46% of margin) · Worst net point: -113.65 · Max gross inventory: 251 USDT · Re-centers: 4
- Open inventory at end: +0.000000 JUP
- Buy & hold over same window: +7.60% · Excess: -53.06 pp
- **STOP HIT:** top bound @ 0.220775 — inventory force-closed at taker (0 cells on last stop, 643 stops total), resumed after 24-bar cooldown.

## Caveats
- OHLC-bar simulation: biased in BOTH directions vs tick truth (see grid_engine.py). Use for config comparison, not capital sizing; fill counts are a lower-bound-style approximation and queue position is ignored.
- Fees are preset approximations (VIP-0 perp). Verify on the venue before live use.
- Tested ranges should hold >70% of bars in-range and be stable under ±neighborhood shifts.
