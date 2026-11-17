# Strategy research report

Costs: 8.0 bps fee/side + 4.0 bps slippage/fill, leverage 1.0x, applied to every run including stops and the final close. Signals at bar close, fills at next open. Ranked by `calmar`. Research only; no orders are placed.

## Data

- BTCUSDT_15m.csv: 96384 bars, 2024-01-01 to 2026-09-30, step 0 days 00:15:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- BTCUSDT_1h.csv: 24096 bars, 2024-01-01 to 2026-09-30, step 0 days 01:00:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- BTCUSDT_5m.csv: 289152 bars, 2024-01-01 to 2026-09-30, step 0 days 00:05:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- ETHUSDT_1h.csv: 24096 bars, 2024-01-01 to 2026-09-30, step 0 days 01:00:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- ETHUSDT_5m.csv: 289152 bars, 2024-01-01 to 2026-09-30, step 0 days 00:05:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- SOLUSDT_1h.csv: 24096 bars, 2024-01-01 to 2026-09-30, step 0 days 01:00:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- SOLUSDT_5m.csv: 289152 bars, 2024-01-01 to 2026-09-30, step 0 days 00:05:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes

## Top picks

A strategy is a pick only if it made money, beat buy-and-hold, had enough trades (>= 30) and was profitable in at least 2 of 3 equal time slices.

No strategy passed all four checks.

## Lost money

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DonchianATR_55_20_14x3.0 | ETHUSDT | 1h | -36.9% | -57.8% | 28.4% | 0.91 | 285 | 17.3% | -69.2% | -54.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 1h | -44.7% | -67.9% | 31.1% | 0.84 | 331 | 17.3% | -69.2% | -61.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 1h | -66.2% | -80.0% | 33.0% | 0.69 | 352 | 15.7% | -78.7% | -81.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 1h | -55.3% | -65.5% | 32.7% | 0.77 | 349 | 97.0% | -53.8% | -152.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 1h | -62.6% | -73.6% | 29.8% | 0.74 | 292 | 97.0% | -53.8% | -159.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 1h | -83.6% | -90.5% | 29.2% | 0.87 | 1009 | 17.3% | -69.2% | -100.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 1h | -78.8% | -85.1% | 30.9% | 0.89 | 1013 | 15.7% | -78.7% | -94.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 1h | -90.3% | -95.3% | 34.6% | 0.87 | 535 | 15.7% | -78.7% | -106.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 1h | -86.0% | -90.7% | 31.2% | 0.84 | 558 | 17.3% | -69.2% | -103.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 1h | -83.2% | -86.6% | 26.2% | 0.71 | 317 | 15.7% | -78.7% | -98.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 1h | -91.1% | -93.6% | 25.8% | 0.75 | 991 | 97.0% | -53.8% | -188.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 1h | -85.2% | -86.8% | 30.9% | 0.72 | 553 | 97.0% | -53.8% | -182.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 15m | -96.7% | -97.2% | 24.7% | 0.63 | 1295 | 97.0% | -53.9% | -193.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 15m | -98.5% | -98.6% | 24.1% | 0.62 | 1483 | 97.0% | -53.9% | -195.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 15m | -99.5% | -99.5% | 26.2% | 0.71 | 2264 | 97.0% | -53.9% | -196.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 5m | -100.0% | -100.0% | 22.5% | 0.52 | 3803 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 15m | -100.0% | -100.0% | 20.8% | 0.57 | 4015 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 5m | -100.0% | -100.0% | 25.2% | 0.58 | 3991 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 5m | -100.0% | -100.0% | 18.7% | 0.46 | 3965 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 5m | -100.0% | -100.0% | 18.7% | 0.41 | 4561 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 5m | -100.0% | -100.0% | 24.2% | 0.52 | 4275 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 5m | -100.0% | -100.0% | 25.9% | 0.59 | 4397 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 5m | -100.0% | -100.0% | 24.8% | 0.51 | 6872 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 5m | -100.0% | -100.0% | 27.1% | 0.67 | 6712 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 5m | -100.0% | -100.0% | 21.3% | 0.47 | 6904 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 5m | -100.0% | -100.0% | 20.6% | 0.55 | 11801 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 5m | -100.0% | -100.0% | 17.7% | 0.35 | 12423 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 5m | -100.0% | -100.0% | 14.0% | 0.25 | 12478 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |

## Made money but lost to buy-and-hold

None.

## Full ranking

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DonchianATR_55_20_14x3.0 | ETHUSDT | 1h | -36.9% | -57.8% | 28.4% | 0.91 | 285 | 17.3% | -69.2% | -54.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 1h | -44.7% | -67.9% | 31.1% | 0.84 | 331 | 17.3% | -69.2% | -61.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 1h | -66.2% | -80.0% | 33.0% | 0.69 | 352 | 15.7% | -78.7% | -81.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 1h | -55.3% | -65.5% | 32.7% | 0.77 | 349 | 97.0% | -53.8% | -152.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 1h | -62.6% | -73.6% | 29.8% | 0.74 | 292 | 97.0% | -53.8% | -159.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 1h | -83.6% | -90.5% | 29.2% | 0.87 | 1009 | 17.3% | -69.2% | -100.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 1h | -78.8% | -85.1% | 30.9% | 0.89 | 1013 | 15.7% | -78.7% | -94.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 1h | -90.3% | -95.3% | 34.6% | 0.87 | 535 | 15.7% | -78.7% | -106.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 1h | -86.0% | -90.7% | 31.2% | 0.84 | 558 | 17.3% | -69.2% | -103.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 1h | -83.2% | -86.6% | 26.2% | 0.71 | 317 | 15.7% | -78.7% | -98.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 1h | -91.1% | -93.6% | 25.8% | 0.75 | 991 | 97.0% | -53.8% | -188.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 1h | -85.2% | -86.8% | 30.9% | 0.72 | 553 | 97.0% | -53.8% | -182.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 15m | -96.7% | -97.2% | 24.7% | 0.63 | 1295 | 97.0% | -53.9% | -193.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 15m | -98.5% | -98.6% | 24.1% | 0.62 | 1483 | 97.0% | -53.9% | -195.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 15m | -99.5% | -99.5% | 26.2% | 0.71 | 2264 | 97.0% | -53.9% | -196.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 5m | -100.0% | -100.0% | 22.5% | 0.52 | 3803 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 15m | -100.0% | -100.0% | 20.8% | 0.57 | 4015 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 5m | -100.0% | -100.0% | 25.2% | 0.58 | 3991 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 5m | -100.0% | -100.0% | 18.7% | 0.46 | 3965 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 5m | -100.0% | -100.0% | 18.7% | 0.41 | 4561 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 5m | -100.0% | -100.0% | 24.2% | 0.52 | 4275 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 5m | -100.0% | -100.0% | 25.9% | 0.59 | 4397 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 5m | -100.0% | -100.0% | 24.8% | 0.51 | 6872 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 5m | -100.0% | -100.0% | 27.1% | 0.67 | 6712 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 5m | -100.0% | -100.0% | 21.3% | 0.47 | 6904 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 5m | -100.0% | -100.0% | 20.6% | 0.55 | 11801 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 5m | -100.0% | -100.0% | 17.7% | 0.35 | 12423 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 5m | -100.0% | -100.0% | 14.0% | 0.25 | 12478 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |

## WHY THIS COULD STOP WORKING

Generic risks that apply to anything in this report (strategy-specific reasons are added once real strategies and data are run):

- Regime change: a trend follower dies in chop and a mean reverter dies in a trend.
- One lucky period: check the three-slice returns and trade count before trusting a number.
- Costs are modelled, not measured: real slippage in thin books and on stops is worse.
- Bar data hides intrabar order: when a bar touches both stop and target, the true order is unknown.
- Funding, liquidations and exchange outages are not modelled unless a funding column was supplied.
- Selection bias: the more strategies tried, the more likely the best one is luck.
- Crowding: an edge others find gets arbitraged away.