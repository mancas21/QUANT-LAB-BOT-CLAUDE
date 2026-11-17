# SPEC: momentum_trend   (file: strategies/momentum_trend.py)

## Source
- Origin: Multi-timeframe momentum trend, adapted for crypto perps
- Author / version: quant_lab adaptation, v1
- Original type: [x] indicator only (rules built by me)
- Faithfulness: [x] adapted (MACD + MA filter; perp funding respected)

## Market
- Asset(s) tested: BTCUSDT, ETHUSDT, SOLUSDT (USDT-M perps)
- Timeframe(s) tested: 1h
- Long only / long+short: long + short
- Data needed: OHLCV + funding_rate

## Idea (one sentence)
Follow existing trends using MACD momentum with trend filter (price vs long-term MA);
enter on pullback confirmation, ride trend until reversal.

## Indicators and parameters
| Name | Value | Where it came from (author default / my choice) |
|---|---|---|
| Fast EMA | 12 | author default (standard MACD) |
| Slow EMA | 26 | author standard |
| Signal EMA | 9 | author standard |
| MA length | 50 | my choice (50-bar ~ 2 days on 1h) |
| Lookback | 3 | my choice (regime persistence requirement) |
| ATR length | 14 | author default |
| Stop mult | 3.0 | my choice |

## Entry rules (evaluated at bar CLOSE, filled at next bar OPEN)
- Long: MACD CROSSES above the signal line AND price > MA(50) has held for `lookback`
  consecutive bars
- Short: MACD CROSSES below the signal line AND price < MA(50) has held for `lookback`
  consecutive bars
- Entries trade the CROSS EVENT only, not the state of macd-vs-signal

## Exit rules
- Signal exit: opposite MACD cross
- Trend exit: price closes back through MA(50)
- Exits do NOT require persistence -- they are risk reductions, not new ideas

## Stop loss
- 3.0 x ATR(14), engine-managed via stop_distance()
- Re-entry after stop: engine blocks re-entry until the signal resets

## v1 bug history (do not regress)
- v1 tested `macd > sig_line` (a LEVEL, true ~half the time) instead of a cross, so it held
  a position continuously and re-entered constantly: 22,919 trades on BTC 5m. Trading the
  cross is the whole point of MACD.
- v1 declared `lookback` and never used it. It now gates entries on regime persistence.
- v1 had no exit logic whatsoever.

## Position sizing
- Per trade: 100% of equity notional (1x), engine default
- Leverage used in test: 1x

## Assumptions I made
1. EWMAs are standard exponential moving averages, not smoothed RMA.
2. MACD cross at bar close; filled at next bar open (engine discipline).
3. Trend filter (MA 50) prevents counter-trend entries in choppy markets.

## Look-ahead audit
- All windows trailing (no same-bar or future data); verified by run.py's detector. N

## Expected behaviour (written BEFORE seeing results)
- Works in: strong trending regimes (BTC 2024 drift, altcoin pumps)
- Fails in: range-bound choppy markets where MACD whipsaws across zero
- Expected trade count over the test window: ~80-150 per asset (1h, 33 months)

## Results (filled by run.py, never by hand)
- To be filled after backtest run

## Variations worth testing (each needs a reason, no blind optimisation)
1. fast=8, slow=21 - reason: faster MACD for quicker entries in faster markets.
2. ma_length=100 - reason: slower trend filter, fewer whipsaw entries.
3. lookback=5 - reason: more confirmation bars, fewer but higher-quality signals.