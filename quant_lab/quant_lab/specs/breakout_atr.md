# SPEC: breakout_atr   (file: strategies/breakout_atr.py)

## Source
- Origin: Breakout with ATR volatility filter, crypto adapted
- Author / version: quant_lab adaptation, v1
- Original type: [x] indicator only (rules built by me)
- Faithfulness: [x] adapted (ATR vol filter; engine-managed stops)

## Market
- Asset(s) tested: BTCUSDT, ETHUSDT, SOLUSDT (USDT-M perps)
- Timeframe(s) tested: 1h
- Long only / long+short: long + short
- Data needed: OHLCV + funding_rate

## Idea (one sentence)
Capture breakouts from prior N-bar consolidation channels only when volatility
is elevated (ATR above recent average), filtering false breakouts in low-vol periods.

## Indicators and parameters
| Name | Value | Where it came from (author default / my choice) |
|---|---|---|
| Entry length | 55 | my choice (classic Turtle entry channel) |
| Exit length | 20 | my choice (shorter channel for quicker exits) |
| ATR length | 14 | author default (Wilder, though SMA used here) |
| ATR multiple | 2.0 | my choice (tighter stop than DonchianATR's 3.0) |
| Vol ratio | 1.5 | my choice (ATR must be 1.5x its own trailing mean) |

## Entry rules (evaluated at bar CLOSE, filled at next bar OPEN)
- Long: close > highest high of the PRIOR 55 bars (channel `.shift(1)`) AND
  ATR(14) > 1.5 x ATR(14).rolling(55).mean()
- Short: close < lowest low of the PRIOR 55 bars (channel `.shift(1)`) AND same vol filter

## v1 bug history (do not regress)
- v1 used `df["high"].rolling(55).max()` WITHOUT `.shift(1)`. A close can never exceed a
  high window that contains its own bar, so `close > hi` was true on 0.0000% of bars and
  the strategy never opened a trade (0 trades on all 7 files). The `.shift(1)` is load-bearing.
- v1 compared ATR against the rolling **std of the price level** (a different quantity).
  Fixed to ATR vs ATR's own moving average. The v1 filter passed 1.65% of bars; the fixed
  one passes 11.13%.
- v1 declared `exit_len` and never used it. The exit channel is now real.

## Exit rules
- Signal exit: long exits when close < lowest low of prior 20 bars; short mirrors
- Take profit: none (let winners run, exited by opposite signal or stop)
- Opposite signal: flip position when signal reverses

## Stop loss
- ATR multiple: 2.0 x ATR(14) from entry fill, set at signal bar
- Re-entry after stop: engine default (wait for signal reset)
- Stop distance returns 2.0 * ATR value at bar close

## Position sizing
- Per trade: 100% of equity notional (1x), engine default
- Leverage used in test: 1x

## Assumptions I made
1. ATR uses simple rolling mean of true range, not Wilder's RMA.
2. Channel values shifted by 1 bar so current bar's high/low never enters its own test.
3. Volatility filter (vol_ratio) prevents breakout entries during unusually calm regimes.

## Look-ahead audit
- All windows trailing, shift(1) on channel bounds; verified by run.py's detector. N

## Expected behaviour (written BEFORE seeing results)
- Works in: trending regimes with volatility expansion (breakouts from coils)
- Fails in: low-vol markets where false breakouts whipsaw (price crosses then reverts)
- Expected trade count over the test window: ~50-120 per asset on 1h

## Results (filled by run.py, never by hand)
- To be filled after backtest run

## Variations worth testing (each needs a reason, no blind optimisation)
1. entry_=33 - reason: faster channel, more entries, more whipsaw.
2. atr_mult=3.0 - reason: wider stop, fewer stop-outs, more give-back.
3. vol_ratio=2.0 - reason: only highest-vol breakouts, fewer trades, higher quality.