# Neutral Grid Report — BTCUSDT 1h (Binance Futures Grid (Neutral))

Range mode: AUTO-ATR (30d lookback, ±20xATR14=302.9) · Creation: 2024-01-31 00:00:00+00:00 @ 42918.3
Simulated: 2024-01-31 00:00:00+00:00 → 2024-02-14 08:00:00+00:00 · 345 bars (88.4% fully in range)

Grid: 36861 – 48975.6, 60 geometric grids, neutral, 3x, investment 10,000 USDT, maker 0.02% / taker 0.05%
Stops: 35346.63321544265 / 50489.96678455736 (atr mode) · funding modelled from CSV
Inventory caps: long=unlimited short=unlimited · ADX gate: >= 25 pauses new opens · Re-center: after 48 closes outside
Spacing check: min spacing 0.475% vs round-trip cost 0.040% = 11.9x (OK)
Worst case at bounds (full inventory): long@lower -1,122 USDT, short@upper -943 USDT (-11.2% / -9.4% of margin)
Trailing stop (per cell): atr (2 x ATR14)

## Result

- Net PnL: **-37.38 USDT (-0.37% of margin)**
- Realized (closed cells): -37.62 · Funding: +0.24 · Unrealized: +0.00
- Fees paid: 12.39 USDT · Fills: 98 · Round trips: 49 · Trailing-stop exits: 17
- Max drawdown (net equity): 70.35 USDT (0.70% of margin) · Worst net point: -37.38 · Max gross inventory: 2,022 USDT · Re-centers: 0
- Open inventory at end: +0.000000 BTC
- Buy & hold over same window: +51.12% · Excess: -51.49 pp
- **STOP HIT:** top bound @ 50490 — inventory force-closed at taker (0 cells), bot halted.

## Caveats
- OHLC-bar simulation: biased in BOTH directions vs tick truth (see grid_engine.py). Use for config comparison, not capital sizing; fill counts are a lower-bound-style approximation and queue position is ignored.
- Fees are preset approximations (VIP-0 perp). Verify on the venue before live use.
- Tested ranges should hold >70% of bars in-range and be stable under ±neighborhood shifts.
