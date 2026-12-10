# SPEC: mean_revert   (file: strategies/mean_revert.py)

## Source
- Origin: Bollinger Band mean reversion, adapted for crypto perps
- Author / version: quant_lab adaptation, v1
- Original type: [x] indicator only (rules built by me)
- Faithfulness: [x] adapted (BB filter; perp funding respected)

## Market
- Asset(s) tested: BTCUSDT, ETHUSDT, SOLUSDT (USDT-M perps)
- Timeframe(s) tested: 1h
- Long only / long+short: long + short
- Data needed: OHLCV + funding_rate

## Idea (one sentence)
Price deviates from its statistical mean (Bollinger Bands) and tends to revert;
enter on extreme deviations, exit on return to middle band.

## Indicators and parameters
| Name | Value | Where it came from (author default / my choice) |
|---|---|---|
| BB length | 20 | author default |
| Num std | 2.0 | author default |
| Exit bars | 5 | my choice (time stop) |
| ATR length | 14 | author default |
| Stop mult | 3.0 | my choice |

## Entry rules (evaluated at bar CLOSE, filled at next bar OPEN)
- Long: close < lower Bollinger Band (MA ± 2*std) at bar close
- Short: close > upper Bollinger Band at bar close
- Only enters from FLAT (state machine), not on every bar the condition holds

## Exit rules
- Signal exit: price closes back through the middle band
- Time-based exit: flat the position after `exit_bars` bars if no revert occurred

## Stop loss
- 3.0 x ATR(14), engine-managed via stop_distance()
- (v1 returned BB band WIDTH from stop_distance(), which the engine treats as a price
  distance -- that is a plausible number but was not what the spec claimed; it also had no
  exit logic at all. Both corrected.)

## v1 bug history (do not regress)
- v1 returned a bare per-bar SIGN with no state, so the engine held/re-entered on every bar
  the condition was true: 16,224 trades on BTC 5m. A state machine with a real exit is
  mandatory, not optional.

## Position sizing
- Per trade: 100% of equity notional (1x), engine default
- Leverage used in test: 1x

## Assumptions I made
1. ATR% = rolling-mean true range / close; cap compares current ATR% to its own past only.
2. min_periods = vol_ma/2, so the first ~15 days may trade without the full cap window.

## Look-ahead audit
- All windows trailing (no same-bar or future data); verified by run.py's detector. N

## Expected behaviour (written BEFORE seeing results)
- Works in: mean-reverting regimes after vol spikes; range-bound markets
- Fails in: strong trending markets where price rides band far from mean
- Expected trade count over the test window: ~60-120 per asset (1h, 33 months)

## Results (filled by run.py, never by hand)
- To be filled after backtest run

## Variations worth testing (each needs a reason, no blind optimisation)
1. length=10, num_std=2.5 - reason: faster response to price changes.
2. exit_bars=10 - reason: longer hold time captures slower mean reversion.
3. num_std=1.5 - reason: tighter bands, more frequent signals, more whipsaw.