> **5m ONLY: data 2024-01-01 -> 2026-11-16, 3 files, baseline costs 4+2 bps**

# Strategy research report

Costs: 4.0 bps fee/side + 2.0 bps slippage/fill, leverage 1.0x, applied to every run including stops and the final close. Signals at bar close, fills at next open. Ranked by `calmar`. Research only; no orders are placed.

## Data

- BTCUSDT_5m.csv: 302688 bars, 2024-01-01 to 2026-11-16, step 0 days 00:05:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- ETHUSDT_5m.csv: 302688 bars, 2024-01-01 to 2026-11-16, step 0 days 00:05:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- SOLUSDT_5m.csv: 302688 bars, 2024-01-01 to 2026-11-16, step 0 days 00:05:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes

## Top picks

A strategy is a pick only if it made money, beat buy-and-hold, had enough trades (>= 30) and was profitable in at least 2 of 3 equal time slices.

No strategy passed all four checks.

## Lost money

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 5m | -4.6% | -23.2% | 36.6% | 0.97 | 202 | -29.8% | -79.5% | 25.2% | LOSES_MONEY |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 5m | -80.6% | -84.9% | 29.0% | 0.71 | 999 | -29.8% | -79.5% | -50.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 5m | -69.3% | -72.0% | 25.6% | 0.82 | 1263 | -20.4% | -69.5% | -48.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 5m | -28.7% | -29.5% | 32.8% | 0.65 | 128 | -20.4% | -69.5% | -8.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 5m | -77.4% | -79.2% | 25.7% | 0.76 | 1325 | 53.1% | -53.9% | -130.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 5m | -99.5% | -99.6% | 25.8% | 0.70 | 3980 | -20.4% | -69.5% | -79.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 5m | -99.8% | -99.8% | 23.3% | 0.66 | 4152 | 53.1% | -53.9% | -152.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 5m | -99.9% | -99.9% | 28.5% | 0.69 | 4176 | -29.8% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 5m | -99.7% | -99.7% | 28.6% | 0.70 | 4479 | -20.4% | -69.5% | -79.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 5m | -99.9% | -99.9% | 24.4% | 0.59 | 4771 | 53.1% | -53.9% | -153.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 5m | -99.9% | -99.9% | 29.4% | 0.71 | 4592 | -29.8% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 5m | -100.0% | -100.0% | 28.7% | 0.73 | 7198 | -20.4% | -69.5% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 5m | -100.0% | -100.0% | 20.8% | 0.54 | 7848 | -20.4% | -69.5% | -79.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 5m | -100.0% | -100.0% | 25.8% | 0.67 | 7244 | 53.1% | -53.9% | -153.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 5m | -100.0% | -100.0% | 30.6% | 0.79 | 7030 | -29.8% | -79.5% | -70.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 5m | -100.0% | -100.0% | 18.4% | 0.48 | 7907 | 53.1% | -53.9% | -153.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 5m | -100.0% | -100.0% | 23.4% | 0.61 | 7988 | -29.8% | -79.5% | -70.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 5m | -100.0% | -100.0% | 25.4% | 0.72 | 12428 | -29.8% | -79.5% | -70.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 5m | -100.0% | -100.0% | 41.2% | 0.64 | 11702 | -29.8% | -79.5% | -70.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 5m | -100.0% | -100.0% | 38.3% | 0.37 | 11554 | -20.4% | -69.5% | -79.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 5m | -100.0% | -100.0% | 22.6% | 0.58 | 13011 | -20.4% | -69.5% | -79.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 5m | -100.0% | -100.0% | 42.2% | 0.65 | 14427 | -29.8% | -79.5% | -70.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 5m | -100.0% | -100.0% | 39.7% | 0.40 | 14356 | -20.4% | -69.5% | -79.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 5m | -100.0% | -100.0% | 18.8% | 0.48 | 13095 | 53.1% | -53.9% | -153.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 5m | -100.0% | -100.0% | 32.7% | 0.41 | 14122 | 53.1% | -53.9% | -153.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 5m | -100.0% | -100.0% | 30.8% | 0.36 | 11271 | 53.1% | -53.9% | -153.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |

## Made money but lost to buy-and-hold

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 5m | 0.4% | -6.5% | 45.5% | 1.02 | 33 | 53.1% | -53.9% | -52.7% | LOSES_TO_BH |

## Full ranking

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 5m | 0.4% | -6.5% | 45.5% | 1.02 | 33 | 53.1% | -53.9% | -52.7% | LOSES_TO_BH |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 5m | -4.6% | -23.2% | 36.6% | 0.97 | 202 | -29.8% | -79.5% | 25.2% | LOSES_MONEY |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 5m | -80.6% | -84.9% | 29.0% | 0.71 | 999 | -29.8% | -79.5% | -50.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 5m | -69.3% | -72.0% | 25.6% | 0.82 | 1263 | -20.4% | -69.5% | -48.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 5m | -28.7% | -29.5% | 32.8% | 0.65 | 128 | -20.4% | -69.5% | -8.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 5m | -77.4% | -79.2% | 25.7% | 0.76 | 1325 | 53.1% | -53.9% | -130.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 5m | -99.5% | -99.6% | 25.8% | 0.70 | 3980 | -20.4% | -69.5% | -79.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 5m | -99.8% | -99.8% | 23.3% | 0.66 | 4152 | 53.1% | -53.9% | -152.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 5m | -99.9% | -99.9% | 28.5% | 0.69 | 4176 | -29.8% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 5m | -99.7% | -99.7% | 28.6% | 0.70 | 4479 | -20.4% | -69.5% | -79.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 5m | -99.9% | -99.9% | 24.4% | 0.59 | 4771 | 53.1% | -53.9% | -153.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 5m | -99.9% | -99.9% | 29.4% | 0.71 | 4592 | -29.8% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 5m | -100.0% | -100.0% | 28.7% | 0.73 | 7198 | -20.4% | -69.5% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 5m | -100.0% | -100.0% | 20.8% | 0.54 | 7848 | -20.4% | -69.5% | -79.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 5m | -100.0% | -100.0% | 25.8% | 0.67 | 7244 | 53.1% | -53.9% | -153.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 5m | -100.0% | -100.0% | 30.6% | 0.79 | 7030 | -29.8% | -79.5% | -70.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 5m | -100.0% | -100.0% | 18.4% | 0.48 | 7907 | 53.1% | -53.9% | -153.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 5m | -100.0% | -100.0% | 23.4% | 0.61 | 7988 | -29.8% | -79.5% | -70.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 5m | -100.0% | -100.0% | 25.4% | 0.72 | 12428 | -29.8% | -79.5% | -70.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 5m | -100.0% | -100.0% | 41.2% | 0.64 | 11702 | -29.8% | -79.5% | -70.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 5m | -100.0% | -100.0% | 38.3% | 0.37 | 11554 | -20.4% | -69.5% | -79.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 5m | -100.0% | -100.0% | 22.6% | 0.58 | 13011 | -20.4% | -69.5% | -79.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 5m | -100.0% | -100.0% | 42.2% | 0.65 | 14427 | -29.8% | -79.5% | -70.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 5m | -100.0% | -100.0% | 39.7% | 0.40 | 14356 | -20.4% | -69.5% | -79.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 5m | -100.0% | -100.0% | 18.8% | 0.48 | 13095 | 53.1% | -53.9% | -153.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 5m | -100.0% | -100.0% | 32.7% | 0.41 | 14122 | 53.1% | -53.9% | -153.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 5m | -100.0% | -100.0% | 30.8% | 0.36 | 11271 | 53.1% | -53.9% | -153.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |

## WHY THIS COULD STOP WORKING

Generic risks that apply to anything in this report (strategy-specific reasons are added once real strategies and data are run):

- Regime change: a trend follower dies in chop and a mean reverter dies in a trend.
- One lucky period: check the three-slice returns and trade count before trusting a number.
- Costs are modelled, not measured: real slippage in thin books and on stops is worse.
- Bar data hides intrabar order: when a bar touches both stop and target, the true order is unknown.
- Funding, liquidations and exchange outages are not modelled unless a funding column was supplied.
- Selection bias: the more strategies tried, the more likely the best one is luck.
- Crowding: an edge others find gets arbitraged away.