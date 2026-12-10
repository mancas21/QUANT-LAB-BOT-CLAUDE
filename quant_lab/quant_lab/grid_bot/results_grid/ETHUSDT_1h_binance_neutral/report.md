# Neutral Grid Report — ETHUSDT 1h (Binance Futures Grid (Neutral))

Range mode: AUTO (30d lookback, ±1% pad) · Creation: 2024-01-31 00:00:00+00:00 @ 2341.96
Simulated: 2024-01-31 00:00:00+00:00 → 2024-02-18 22:00:00+00:00 · 455 bars (75.8% fully in range)

Grid: 2046.69 – 2747.09, 60 geometric grids, neutral, 3x, investment 10,000 USDT, maker 0.02% / taker 0.05%
Stops: 1944.3584158415838 / 2884.4433449999997 (5% buffer) · funding modelled from CSV

## Result

- Net PnL: **-1,963.15 USDT (-19.63% of margin)**
- Realized (closed cells): -2,003.41 · Funding: +40.26 · Unrealized: +0.00
- Fees paid: 37.11 USDT · Fills: 310 · Round trips: 122
- Max drawdown (net equity): 1,912.18 USDT (19.12% of margin)
- Open inventory at end: +0.000000 ETH
- Buy & hold over same window: -22.30% · Excess: +2.67 pp
- **STOP HIT:** top bound @ 2884.44 — inventory force-closed at taker (33 cells), bot halted.

## Caveats
- OHLC-bar simulation: biased in BOTH directions vs tick truth (see grid_engine.py). Use for config comparison, not capital sizing; fill counts are a lower-bound-style approximation and queue position is ignored.
- Fees are preset approximations (VIP-0 perp). Verify on the venue before live use.
- Tested ranges should hold >70% of bars in-range and be stable under ±neighborhood shifts.
