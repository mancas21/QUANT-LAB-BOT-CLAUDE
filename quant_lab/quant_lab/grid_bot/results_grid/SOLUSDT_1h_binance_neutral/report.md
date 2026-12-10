# Neutral Grid Report — SOLUSDT 1h (Binance Futures Grid (Neutral))

Range mode: AUTO (30d lookback, ±1% pad) · Creation: 2024-01-31 00:00:00+00:00 @ 101.372
Simulated: 2024-01-31 00:00:00+00:00 → 2024-02-29 01:00:00+00:00 · 698 bars (99.3% fully in range)

Grid: 78.1782 – 118.271, 60 geometric grids, neutral, 3x, investment 10,000 USDT, maker 0.02% / taker 0.05%
Stops: 74.26930693069306 / 124.18455 (5% buffer) · funding modelled from CSV

## Result

- Net PnL: **+58.38 USDT (+0.58% of margin)**
- Realized (closed cells): -19.66 · Funding: +78.04 · Unrealized: +0.00
- Fees paid: 96.04 USDT · Fills: 920 · Round trips: 438
- Max drawdown (net equity): 1,077.75 USDT (10.78% of margin)
- Open inventory at end: +0.000000 SOL
- Buy & hold over same window: -29.45% · Excess: +30.03 pp
- **STOP HIT:** top bound @ 124.185 — inventory force-closed at taker (22 cells), bot halted.

## Caveats
- OHLC-bar simulation: biased in BOTH directions vs tick truth (see grid_engine.py). Use for config comparison, not capital sizing; fill counts are a lower-bound-style approximation and queue position is ignored.
- Fees are preset approximations (VIP-0 perp). Verify on the venue before live use.
- Tested ranges should hold >70% of bars in-range and be stable under ±neighborhood shifts.
