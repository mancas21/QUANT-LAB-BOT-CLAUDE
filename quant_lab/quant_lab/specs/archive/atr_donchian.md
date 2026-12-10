# SPEC: atr_donchian   (file: strategies/atr_donchian.py)

## Source
- Origin: textbook Donchian channel breakout + ATR stop
- Author / version: quant_lab adaptation, v1
- Original type: [x] indicator only (rules built by me)
- Faithfulness: [x] adapted (ATR stop added; engine-managed via stop_distance())

## Market
- Asset(s) tested: BTCUSDT, ETHUSDT, SOLUSDT (USDT-M perps)
- Timeframe(s) tested: 1h (BTC also on 15m)
- Long only / long+short: long + short
- Data needed: OHLCV + funding_rate (supplied by fetch_binance.py)

## Idea (one sentence)
Breakouts beyond the prior N-bar range mark the start of a trend continuation that
pays for being stopped at a wide ATR multiple before reversing.

## Indicators and parameters
| Name | Value | Where it came from (author default / my choice) |
|---|---|---|
| Donchian entry | 55 bars | my choice (classic 20/55 turtle pair) |
| Donchian exit | 20 bars | my choice |
| ATR length | 14 | author default (Wilder) |
| Stop multiple | 3.0 x ATR | my choice |

## Entry rules (evaluated at bar CLOSE, filled at next bar OPEN)
- Long: close > highest high of prior 55 bars (shifted 1, no same-bar inclusion)
- Short: close < lowest low of prior 55 bars

## Exit rules
- Signal exit: long exits when close < lowest low of prior 20 bars; short mirrors
- Take profit: none (let winners run)

## Stop loss
- Type: ATR multiple, from entry fill: fill -/+ 3.0 * ATR(14) at the signal bar
- Re-entry after stop: engine default (wait for signal reset)

## Position sizing
- Per trade: 100% of equity notional (1x), engine default
- Leverage used in test: 1x (stress-run separately)

## Assumptions I made (flag everything not in the source)
1. ATR uses a simple rolling mean of true range, not Wilder's RMA.
2. Channel values are shifted by 1 bar so the current bar's high/low never enters its own test.

## Look-ahead audit
- All windows trailing, shift(1) on channel bounds; verified by run.py's detector. N

## Expected behaviour (written BEFORE seeing results)
- Works in: trending regimes (2024 BTC drift, 2025 alt seasons)
- Fails in: range chop (whipsaw around the 55-bar channel)
- Expected trade count over the test window: ~80-150 per asset on 1h

## Results (filled by run.py, never by hand)
- See results/report.md and results_stress/report.md

## Variations worth testing (each needs a reason, no blind optimisation)
1. exit_=10 for a faster channel exit - reason: 20-bar exit may give back too much on 1h.
