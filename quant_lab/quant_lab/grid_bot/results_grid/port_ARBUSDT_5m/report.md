# Neutral Grid Report — ARBUSDT 5m (Binance Futures Grid (Neutral))

Range mode: AUTO-ATR (2d lookback, center=EMA50, ±1.5xATR14=0.001116) · Creation: 2026-09-03 00:00:00+00:00 @ 0.12402
Simulated: 2026-09-03 00:00:00+00:00 → 2026-11-16 23:55:00+00:00 · 21600 bars (39.1% fully in range)

Grid: 0.121442 – 0.124791, 10 arithmetic grids, long, 1x, investment 250 USDT, maker 0.02% / taker 0.05%
Stops: 0.1203263013116621 / 0.1259069896848442 (atr mode) · funding modelled from CSV
Inventory caps: long=6 short=unlimited · ADX gate: off · ER gate: >= 0.3 pauses new longs · Re-center: after 12 closes outside (center=EMA50) · Stop-resume cooldown: 24 bars · Same-bar roundtrips: blocked · Forced-exit slip: 0.03%
Spacing check: min spacing 0.269% vs round-trip cost 0.040% = 6.7x (OK)
Worst case at bounds (full inventory): long@lower -2 USDT, short@upper +0 USDT (-1.0% / +0.0% of margin)
Trailing stop: OFF

## Result

- Net PnL: **-174.89 USDT (-69.96% of margin)**
- Realized (closed cells): -174.71 · Funding: -0.18 · Unrealized: +0.00
- Fees paid: 88.72 USDT · Fills: 7762 · Round trips: 3182 · Trailing-stop exits: 0
- Max drawdown (net equity): 184.52 USDT (73.81% of margin) · Worst net point: -179.70 · Max gross inventory: 252 USDT · Re-centers: 23
- Open inventory at end: +0.000000 ARB
- Buy & hold over same window: +5.84% · Excess: -75.79 pp
- **STOP HIT:** top bound @ 0.125907 — inventory force-closed at taker (5 cells on last stop, 432 stops total), resumed after 24-bar cooldown.

## Caveats
- OHLC-bar simulation: biased in BOTH directions vs tick truth (see grid_engine.py). Use for config comparison, not capital sizing; fill counts are a lower-bound-style approximation and queue position is ignored.
- Fees are preset approximations (VIP-0 perp). Verify on the venue before live use.
- Tested ranges should hold >70% of bars in-range and be stable under ±neighborhood shifts.
