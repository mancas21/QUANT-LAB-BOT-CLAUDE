# SPEC: <strategy_id>   (file: strategies/<strategy_id>.py)

## Source
- Origin: QuantConnect / Quantpedia / textbook / other (Python implementations only)
- File or URL:
- Author / version:
- Original type: [ ] complete strategy  [ ] indicator only (rules built by me)  [ ] NNFX system
- Faithfulness: [ ] taken as written  [ ] adapted (list every change under "Assumptions")

## Market
- Asset(s) tested:
- Timeframe(s) tested:
- Long only / long+short:
- Data needed (OHLCV only / volume delta / funding / order book):  <- anything beyond OHLCV cannot be tested honestly on bar data

## Idea (one sentence)
What market behaviour does this exploit? (trend continuation, mean reversion, breakout, vol compression, ...)

## Indicators and parameters
| Name | Value | Where it came from (author default / my choice) |
|---|---|---|

## Entry rules (evaluated at bar CLOSE, filled at next bar OPEN)
- Long:
- Short:

## Exit rules
- Signal exit:
- Take profit (if any):
- Time stop (if any):

## Stop loss
- Type (fixed % / ATR multiple / swing):
- Distance:
- Re-entry after stop: wait for signal reset (engine default)

## Position sizing
- Per trade (fixed fraction of equity / risk % per trade / volatility-scaled):
- Leverage used in test:

## NNFX layout (Stonehill only)
- Baseline:
- Confirmation 1 / 2:
- Volatility / volume filter:
- Exit indicator:
- ATR stop and take-profit rules:
- Continuation / pullback rule:

## Assumptions I made (flag everything not in the source)
1.
2.

## Look-ahead audit
- Any use of future bars, security()/request.security lookahead, repainting indicators, or bar-close values mid-bar? Y/N, details:

## Expected behaviour (written BEFORE seeing results)
- Works in:
- Fails in:
- Expected trade count over the test window:

## Results (filled by run.py, never by hand)
- Return / MaxDD / Win% / PF / Trades / B&H return / vs B&H:
- Three-slice returns:
- Independently recomputed in Python (selftest / hand check): [ ] yes  [ ] no   difference:
- Forward test stage: [ ] not started  [ ] paper  [ ] small size  [ ] scaled

## Variations worth testing (each needs a reason, no blind optimisation)
1. Variation / reason:
