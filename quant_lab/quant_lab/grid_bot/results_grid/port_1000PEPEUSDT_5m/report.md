# Neutral Grid Report — 1000PEPEUSDT 5m (Binance Futures Grid (Neutral))

Range mode: AUTO-ATR (2d lookback, center=EMA50, ±1.5xATR14=7.981e-06) · Creation: 2026-09-03 00:00:00+00:00 @ 0.0034306
Simulated: 2026-09-03 00:00:00+00:00 → 2026-11-16 23:55:00+00:00 · 21600 bars (11.0% fully in range)

Grid: 0.00339681 – 0.00342075, 10 arithmetic grids, long, 1x, investment 250 USDT, maker 0.02% / taker 0.05%
Stops: 0.0033888271100654846 / 0.0034287343061768466 (atr mode) · funding modelled from CSV
Inventory caps: long=6 short=unlimited · ADX gate: off · ER gate: >= 0.3 pauses new longs · Re-center: after 12 closes outside (center=EMA50) · Stop-resume cooldown: 24 bars · Same-bar roundtrips: blocked · Forced-exit slip: 0.03%
Spacing check: min spacing 0.070% vs round-trip cost 0.040% = 1.8x (WARNING: spacing too tight for fees)
Worst case at bounds (full inventory): long@lower -1 USDT, short@upper +0 USDT (-0.4% / +0.0% of margin)
Trailing stop: OFF

## Result

- Net PnL: **-66.50 USDT (-26.60% of margin)**
- Realized (closed cells): -66.49 · Funding: -0.02 · Unrealized: +0.00
- Fees paid: 50.45 USDT · Fills: 4040 · Round trips: 1348 · Trailing-stop exits: 0
- Max drawdown (net equity): 67.60 USDT (27.04% of margin) · Worst net point: -67.37 · Max gross inventory: 251 USDT · Re-centers: 0
- Open inventory at end: +0.000000 1000PEPE
- Buy & hold over same window: +13.81% · Excess: -40.41 pp
- **STOP HIT:** top bound @ 0.00342873 — inventory force-closed at taker (2 cells on last stop, 813 stops total), resumed after 24-bar cooldown.

## Caveats
- OHLC-bar simulation: biased in BOTH directions vs tick truth (see grid_engine.py). Use for config comparison, not capital sizing; fill counts are a lower-bound-style approximation and queue position is ignored.
- Fees are preset approximations (VIP-0 perp). Verify on the venue before live use.
- Tested ranges should hold >70% of bars in-range and be stable under ±neighborhood shifts.
