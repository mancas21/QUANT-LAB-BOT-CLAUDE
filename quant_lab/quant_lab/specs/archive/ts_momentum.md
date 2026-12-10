# SPEC: ts_momentum   (file: strategies/ts_momentum.py)

## Source
- Origin: quantpedia-style time-series momentum, adapted for crypto perps
- Author / version: quant_lab adaptation, v1
- Original type: [x] indicator only (rules built by me)
- Faithfulness: [x] adapted (vol-cap filter added; perp funding respected)

## Market
- Asset(s) tested: BTCUSDT, ETHUSDT, SOLUSDT (USDT-M perps)
- Timeframe(s) tested: 1h
- Long only / long+short: long + short
- Data needed: OHLCV + funding_rate

## Idea (one sentence)
Trailing price drift persists on multi-day horizons; skip positions when volatility
is in the top decile of its own recent history, where momentum gets chopped up.

## Indicators and parameters
| Name | Value | Where it came from (author default / my choice) |
|---|---|---|
| Momentum lookback | 168 bars (1 week on 1h) | my choice |
| ATR length | 14 | author default |
| Vol cap window | 720 bars (~30 days) | my choice |
| Vol quantile | 0.90 | my choice |

## Entry rules (evaluated at bar CLOSE, filled at next bar OPEN)
- Long: close > close 168 bars ago AND ATR% <= its trailing 720-bar 90th percentile
- Short: mirror

## Exit rules
- Signal exit: momentum sign flips, or the vol cap is breached (signal goes 0)

## Stop loss
- None (signal exit only); stop_pct left unset

## Position sizing
- Per trade: 100% of equity notional (1x), engine default
- Leverage used in test: 1x

## Assumptions I made
1. ATR% = rolling-mean true range / close; cap compares current ATR% to its own past only.
2. min_periods = vol_ma/2, so the first ~15 days may trade without the full cap window.

## Look-ahead audit
- All windows trailing (no same-bar or future data); verified by run.py's detector. N

## Expected behaviour (written BEFORE seeing results)
- Works in: persistent drift regimes; slow to turn so it rides trends
- Fails in: mean-reverting chop right after vol spikes
- Expected trade count over the test window: ~40-80 per asset (slow signal)

## Results (filled by run.py, never by hand)
- See results/report.md and results_stress/report.md

## Variations worth testing (each needs a reason, no blind optimisation)
1. lookback=336 (2 weeks) - reason: 168 may be too fast for 1h noise.
