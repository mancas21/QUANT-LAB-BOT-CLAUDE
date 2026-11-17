# SPEC: vol_adapt   (file: strategies/vol_adapt.py)

## Source
- Origin: Volatility-adjusted mean reversion for crypto perps
- Author / version: quant_lab adaptation, v1
- Original type: [x] indicator only (rules built by me)
- Faithfulness: [x] adapted (vol regime filter; position sizing cues)

## Market
- Asset(s) tested: BTCUSDT, ETHUSDT, SOLUSDT (USDT-M perps)
- Timeframe(s) tested: 1h
- Long only / long+short: long + short
- Data needed: OHLCV + funding_rate

## Idea (one sentence)
Mean reversion signals (Bollinger Bands) are only taken when volatility is in a
reasonable regime; position effective size implicitly scaled by vol regime to avoid
extreme-whipsaw during crypto volatility spikes.

## Indicators and parameters
| Name | Value | Where it came from (author default / my choice) |
|---|---|---|
| BB length | 20 | author default |
| Num std | 2.0 | author default |
| Vol length | 720 | my choice (~30 days on 1h) |
| Vol quantile | 0.8 | my choice (80th percentile vol threshold) |
| Exit bars | 5 | my choice (time stop) |
| ATR length | 14 | author default |
| Stop mult | 3.0 | my choice |

## Entry rules (evaluated at bar CLOSE, filled at next bar OPEN)
- Long: close < lower Bollinger Band (MA ± 2*std) AND ATR(14) <= its trailing
  720-bar 80th-percentile quantile (calm regime)
- Short: close > upper Bollinger Band AND the same calm-regime condition
- Only enters from FLAT (state machine)

## Exit rules
- Signal exit: price closes back through the middle band
- Time-based exit: flat after `exit_bars` bars

## Stop loss
- 3.0 x ATR(14), engine-managed via stop_distance()

## Position sizing
- Per trade: 100% of equity notional (1x), engine default. Leverage in test: 1x
- **CORRECTION to v1 spec**: v1 claimed "max 50% of equity" position sizing via `max_pos`.
  That was never implemented and CANNOT be: `engine._signals` applies `np.sign()` to the
  signal vector, collapsing any fraction to +/-1. Fractional sizing is unrepresentable in
  this framework. The parameter was REMOVED and this spec corrected -- not the reverse.
  Volatility-based sizing would require an engine change (fractional signals), which is
  deliberately out of scope for a research harness.

## v1 bug history (do not regress)
- v1 computed `atr = tr.rolling(vol_len).quantile(vol_quant)` and then compared that series
  to `atr.rolling(vol_len).quantile(0.9)` -- a quantile of a quantile. The regime filter was
  mathematically meaningless. Now: current ATR vs its own trailing quantile.
- v1 had a dead `vol_ratio = (atr / c) / atr` line (algebraically 1/c) and dead
  `max_pos` / `vol_thresh` parameters.
- v1 had no exit logic.

## Exit rules
- Signal exit: price crosses back through middle Bollinger Band
- Time-based exit implicit: position size scaled; no fixed bar exit
- No hard stop loss (stop_distance returns ATR-scaled level)

## Stop loss
- ATR-based stop_distance, scaled by current vol regime
- Wider stops when vol is high, tighter when vol is low
- stop_distance() returns 2.0 * ATR * (vol_ratio) where vol_ratio = ATR / 720-bar mean ATR

## Position sizing
- Per trade: implicitly scaled by vol regime (max 50% of equity notional)
- Leverage used in test: 1x (can be increased in stress tests)

## Assumptions I made
1. Bollinger Bands use SMA of length 20, not EMA.
2. Vol quantile of 0.8 means "trade only when vol is below the 80th percentile of last 720 bars"
3. Position scaling is handled by engine's qty = lev * cash / fill; we signal sign only.

## Look-ahead audit
- All windows trailing (no same-bar or future data); verified by run.py's detector. N

## Expected behaviour (written BEFORE seeing results)
- Works in: range-bound markets with stable vol; survives volatility spikes that kill standard mean reversion
- Fails in: persistent trending markets where mean reversion is fighting the trend
- Expected trade count over the test window: ~40-100 per asset (1h, 33 months), fewer during high-vol periods

## Results (filled by run.py, never by hand)
- To be filled after backtest run

## Variations worth testing (each needs a reason, no blind optimisation)
1. vol_len=336 - reason: 2-week vol filter, faster regime detection.
2. vol_quant=0.9 - reason: higher vol threshold, more signals during moderately-high vol.
3. max_pos=0.3 - reason: even smaller positions, more conservative.