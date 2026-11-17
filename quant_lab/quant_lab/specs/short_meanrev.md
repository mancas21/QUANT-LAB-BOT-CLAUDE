# SPEC: short_meanrev   (file: strategies/short_meanrev.py)

## Source
- Origin: Short-term EMA mean reversion, crypto perps adapted
- Author / version: quant_lab adaptation, v1
- Original type: [x] indicator only (rules built by me)
- Faithfulness: [x] adapted (EMA bands; fast response; perp funding respected)

## Market
- Asset(s) tested: BTCUSDT, ETHUSDT, SOLUSDT (USDT-M perps)
- Timeframe(s) tested: 1h
- Long only / long+short: long + short
- Data needed: OHLCV + funding_rate

## Idea (one sentence)
Fade extremes relative to EMA mean; faster response than BB mean reversion,
capturing shorter-duration mean reversion moves in crypto perps.

## Indicators and parameters
| Name | Value | Where it came from (author default / my choice) |
|---|---|---|
| Fast EMA | 8 | my choice (very fast response) |
| Slow EMA | 21 | author default (~1 day on 1h) |
| Entry threshold | 0.03 | my choice (3% deviation from mean) |
| Exit threshold | 0.01 | my choice (1% deviation = reverted) |
| Max bars | 8 | my choice (time stop) |

## Entry rules (evaluated at bar CLOSE, filled at next bar OPEN)
- Long: close > 3% below EMA(21)
- Short: close > 3% above EMA(21)
- Only enters from FLAT (state machine)

## Exit rules
- Signal exit: |deviation| narrows inside `exit_thresh` AND price closes back through
  EMA(8) in the direction of the trade
- Time-based exit: flat after `max_bars` bars

## Stop loss
- Fixed 1% via class attribute `stop_pct = 0.01`; `stop_distance()` returns None
- (v1 returned the raw float `0.01` from stop_distance(). The engine computes
  `stop_px = fill - s * d`, i.e. it expects a PRICE-unit distance -- a bare 0.01 placed the
  stop ~1 cent from entry, so it could never trigger meaningfully. `stop_pct` is the
  supported mechanism and multiplies by fill price.)

## v1 bug history (do not regress)
- v1 declared `exit_thresh` and never used it, and had no exit logic at all.
- v1 computed `ema_fast` and never used it -- `fast=8` was a phantom parameter. The fast EMA
  is now the exit-reversion target, which is what a fast/slow pair is for.
- Median holding period is ~1 bar. This is a 15-minute scalper, not a mean-reversion
  strategy: its edge is a cost-arbitrage edge that requires maker fills. The engine
  assumes taker fills, so the measured edge is a lower bound that likely does not exist.

## Position sizing
- Per trade: 100% of equity notional (1x), engine default
- Leverage used in test: 1x

## Assumptions I made
1. EWMAs are standard exponential moving averages, not smoothed RMA.
2. Deviation is calculated as (price - slow_EMA) / slow_EMA.
3. Exit at 1% deviation captures mean reversion quick moves typical of 1h crypto data.

## Look-ahead audit
- All windows trailing (no same-bar or future data); verified by run.py's detector. N

## Expected behaviour (written BEFORE seeing results)
- Works in: quick mean reversion after small volatility bursts; range-bound 1h action
- Fails in: strong trending markets where price diverges from EMA and stays extended
- Expected trade count over the test window: ~200-500 per asset (1h, 33 months), higher frequency than BB mean reversion

## Results (filled by run.py, never by hand)
- To be filled after backtest run

## Variations worth testing (each needs a reason, no blind optimisation)
1. fast=5, slow=13 - reason: even faster response, more signals.
2. entry_thresh=0.05 - reason: wider thresholds, fewer but higher-quality signals.
3. exit_thresh=0.02 - reason: wider exit threshold, quicker profit-taking.