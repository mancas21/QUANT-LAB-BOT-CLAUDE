> **SYNTHETIC RANDOM-WALK DATA - PIPELINE TEST ONLY, NOT TRADING RESULTS**

# Strategy research report

Costs: 4.0 bps fee/side + 2.0 bps slippage/fill, leverage 1.0x, applied to every run including stops and the final close. Signals at bar close, fills at next open. Ranked by `calmar`. Research only; no orders are placed.

## Data

- SYNTH_1h.csv: 8000 bars, 2025-01-01 to 2025-11-30, step 0 days 01:00:00, gaps 0, bad bars 0, NaNs 0, funding column NO (funding costs not modelled)

## Top picks

A strategy is a pick only if it made money, beat buy-and-hold, had enough trades (>= 30) and was profitable in at least 2 of 3 equal time slices.

No strategy passed all four checks.

## Lost money

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SMA_cross_20_50 | SYNTH | 1h | -34.3% | -58.1% | 34.7% | 0.88 | 173 | -40.6% | -47.2% | 6.2% | LOSES_MONEY,ONE_PERIOD |
| Donchian_20_10 | SYNTH | 1h | -30.9% | -31.1% | 33.1% | 0.76 | 130 | -40.6% | -47.2% | 9.7% | LOSES_MONEY,ONE_PERIOD |

## Made money but lost to buy-and-hold

None.

## Full ranking

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SMA_cross_20_50 | SYNTH | 1h | -34.3% | -58.1% | 34.7% | 0.88 | 173 | -40.6% | -47.2% | 6.2% | LOSES_MONEY,ONE_PERIOD |
| Donchian_20_10 | SYNTH | 1h | -30.9% | -31.1% | 33.1% | 0.76 | 130 | -40.6% | -47.2% | 9.7% | LOSES_MONEY,ONE_PERIOD |

## WHY THIS COULD STOP WORKING

Generic risks that apply to anything in this report (strategy-specific reasons are added once real strategies and data are run):

- Regime change: a trend follower dies in chop and a mean reverter dies in a trend.
- One lucky period: check the three-slice returns and trade count before trusting a number.
- Costs are modelled, not measured: real slippage in thin books and on stops is worse.
- Bar data hides intrabar order: when a bar touches both stop and target, the true order is unknown.
- Funding, liquidations and exchange outages are not modelled unless a funding column was supplied.
- Selection bias: the more strategies tried, the more likely the best one is luck.
- Crowding: an edge others find gets arbitraged away.