# Neutral Grid Report — BTCUSDT 1h (Binance Futures Grid (Neutral))

Range mode: AUTO (30d lookback, ±1% pad) · Creation: 2024-01-31 00:00:00+00:00 @ 42918.3
Simulated: 2024-01-31 00:00:00+00:00 → 2024-02-14 14:00:00+00:00 · 351 bars (87.7% fully in range)

Grid: 38163.4 – 49517.8, 60 geometric grids, neutral, 3x, investment 10,000 USDT, maker 0.02% / taker 0.05%
Stops: 36255.19801980198 / 51993.66375000001 (5% buffer) · funding modelled from CSV
Trailing stop (per cell): pct (2% of price)

## Result

- Net PnL: **-196.62 USDT (-1.97% of margin)**
- Realized (closed cells): -198.94 · Funding: +2.32 · Unrealized: +0.00
- Fees paid: 38.13 USDT · Fills: 316 · Round trips: 158 · Trailing-stop exits: 42
- Max drawdown (net equity): 308.67 USDT (3.09% of margin)
- Open inventory at end: +0.000000 BTC
- Buy & hold over same window: +51.12% · Excess: -53.08 pp
- **STOP HIT:** top bound @ 51993.7 — inventory force-closed at taker (0 cells), bot halted.

## Caveats
- OHLC-bar simulation: biased in BOTH directions vs tick truth (see grid_engine.py). Use for config comparison, not capital sizing; fill counts are a lower-bound-style approximation and queue position is ignored.
- Fees are preset approximations (VIP-0 perp). Verify on the venue before live use.
- Tested ranges should hold >70% of bars in-range and be stable under ±neighborhood shifts.
