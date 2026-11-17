# Strategy research report

Costs: 4.0 bps fee/side + 2.0 bps slippage/fill, leverage 1.0x, applied to every run including stops and the final close. Signals at bar close, fills at next open. Ranked by `calmar`. Research only; no orders are placed.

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
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 5m | -0.8% | -9.4% | 54.2% | 0.99 | 153 | 17.4% | -69.5% | -18.2% | LOSES_MONEY,LOSES_TO_BH |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 5m | -2.5% | -18.7% | 50.8% | 0.98 | 254 | 15.9% | -79.5% | -18.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 1h | -13.0% | -50.6% | 29.8% | 0.97 | 285 | 17.4% | -69.2% | -30.4% | LOSES_MONEY,LOSES_TO_BH |
| Donchian_20_10 | ETHUSDT | 1h | -17.6% | -62.1% | 33.5% | 0.94 | 331 | 17.4% | -69.2% | -35.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 1h | -28.5% | -69.0% | 34.6% | 0.98 | 1013 | 15.9% | -78.7% | -44.4% | LOSES_MONEY,LOSES_TO_BH |
| Donchian_20_10 | BTCUSDT | 1h | -32.4% | -50.7% | 33.2% | 0.88 | 349 | 97.3% | -53.8% | -129.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 1h | -44.7% | -69.3% | 33.1% | 0.95 | 1009 | 17.4% | -69.2% | -62.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 1h | -48.8% | -73.9% | 33.2% | 0.79 | 352 | 15.9% | -78.7% | -64.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 1h | -42.7% | -61.7% | 31.8% | 0.84 | 292 | 97.3% | -53.8% | -140.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 1h | -72.5% | -85.0% | 32.1% | 0.89 | 558 | 17.4% | -69.2% | -89.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 1h | -70.8% | -81.3% | 30.4% | 0.85 | 991 | 97.3% | -53.8% | -168.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 1h | -81.4% | -93.5% | 36.3% | 0.90 | 535 | 15.9% | -78.7% | -97.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 1h | -71.2% | -78.8% | 33.3% | 0.80 | 553 | 97.3% | -53.8% | -168.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 1h | -35.1% | -38.8% | 44.5% | 0.58 | 191 | 97.3% | -53.8% | -132.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 1h | -75.8% | -81.0% | 26.5% | 0.75 | 317 | 15.9% | -78.7% | -91.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 1h | -82.9% | -86.5% | 25.2% | 0.85 | 1767 | 15.9% | -78.7% | -98.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 15m | -84.2% | -87.2% | 27.3% | 0.77 | 1295 | 97.3% | -53.9% | -181.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 1h | -80.7% | -83.0% | 57.0% | 0.81 | 1405 | 15.9% | -78.7% | -96.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 1h | -87.1% | -88.5% | 21.3% | 0.74 | 1781 | 97.3% | -53.8% | -184.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 1h | -68.8% | -69.9% | 40.8% | 0.55 | 426 | 17.4% | -69.2% | -86.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 1h | -77.2% | -78.4% | 45.4% | 0.54 | 1035 | 97.3% | -53.8% | -174.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 1h | -86.2% | -87.3% | 50.0% | 0.59 | 1002 | 17.4% | -69.2% | -103.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 15m | -91.7% | -92.6% | 30.1% | 0.84 | 2264 | 97.3% | -53.9% | -189.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 1h | -71.2% | -72.0% | 53.7% | 0.76 | 996 | 15.9% | -78.7% | -87.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 15m | -90.9% | -91.6% | 27.8% | 0.74 | 1483 | 97.3% | -53.9% | -188.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 1h | -90.2% | -90.9% | 54.5% | 0.71 | 1413 | 17.4% | -69.2% | -107.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 1h | -86.3% | -86.9% | 20.9% | 0.80 | 1772 | 17.4% | -69.2% | -103.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 1h | -68.1% | -68.3% | 43.1% | 0.75 | 722 | 15.9% | -78.7% | -83.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 1h | -87.8% | -87.9% | 49.6% | 0.55 | 1414 | 97.3% | -53.8% | -185.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 5m | -99.4% | -99.5% | 26.0% | 0.70 | 3803 | 17.4% | -69.5% | -116.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 15m | -98.1% | -98.1% | 25.5% | 0.76 | 4015 | 97.3% | -53.9% | -195.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 5m | -99.5% | -99.5% | 29.0% | 0.70 | 4275 | 17.4% | -69.5% | -116.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 5m | -99.7% | -99.7% | 23.4% | 0.66 | 3965 | 97.3% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 5m | -99.9% | -99.9% | 28.6% | 0.69 | 3991 | 15.9% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 5m | -99.8% | -99.8% | 24.6% | 0.59 | 4561 | 97.3% | -53.9% | -197.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 5m | -99.9% | -99.9% | 29.7% | 0.71 | 4397 | 15.9% | -79.5% | -115.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 5m | -99.9% | -99.9% | 28.8% | 0.73 | 6872 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 15m | -99.6% | -99.6% | 32.2% | 0.30 | 4326 | 97.3% | -53.9% | -196.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 15m | -100.0% | -100.0% | 17.5% | 0.57 | 7499 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 5m | -100.0% | -100.0% | 25.8% | 0.67 | 6904 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 15m | -99.9% | -99.9% | 36.5% | 0.41 | 5583 | 97.3% | -53.9% | -197.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 5m | -100.0% | -100.0% | 30.7% | 0.79 | 6712 | 15.9% | -79.5% | -115.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 5m | -100.0% | -100.0% | 25.7% | 0.72 | 11801 | 15.9% | -79.5% | -115.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 5m | -100.0% | -100.0% | 22.8% | 0.58 | 12423 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 5m | -100.0% | -100.0% | 32.2% | 0.40 | 12742 | 15.9% | -79.5% | -115.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 5m | -100.0% | -100.0% | 19.0% | 0.48 | 12478 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 5m | -100.0% | -100.0% | 17.5% | 0.18 | 12277 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 5m | -100.0% | -100.0% | 35.1% | 0.46 | 16499 | 15.9% | -79.5% | -115.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 5m | -100.0% | -100.0% | 20.7% | 0.26 | 16224 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 5m | -100.0% | -100.0% | 16.7% | 0.52 | 23004 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 5m | -100.0% | -100.0% | 14.7% | 0.44 | 22919 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 5m | -100.0% | -100.0% | 19.0% | 0.63 | 22866 | 15.9% | -79.5% | -115.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 5m | -100.0% | -100.0% | 29.9% | 0.23 | 16378 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 5m | -100.0% | -100.0% | 26.7% | 0.19 | 12376 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 15m | 0.0% | 0.0% | n/a | n/a | 0 | 97.3% | -53.9% | -97.3% | LOSES_MONEY,LOSES_TO_BH,FEW_TRADES,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 1h | 0.0% | 0.0% | n/a | n/a | 0 | 97.3% | -53.8% | -97.3% | LOSES_MONEY,LOSES_TO_BH,FEW_TRADES,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 5m | 0.0% | 0.0% | n/a | n/a | 0 | 97.3% | -53.9% | -97.3% | LOSES_MONEY,LOSES_TO_BH,FEW_TRADES,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 1h | 0.0% | 0.0% | n/a | n/a | 0 | 17.4% | -69.2% | -17.4% | LOSES_MONEY,LOSES_TO_BH,FEW_TRADES,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 5m | 0.0% | 0.0% | n/a | n/a | 0 | 17.4% | -69.5% | -17.4% | LOSES_MONEY,LOSES_TO_BH,FEW_TRADES,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 1h | 0.0% | 0.0% | n/a | n/a | 0 | 15.9% | -78.7% | -15.9% | LOSES_MONEY,LOSES_TO_BH,FEW_TRADES,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 5m | 0.0% | 0.0% | n/a | n/a | 0 | 15.9% | -79.5% | -15.9% | LOSES_MONEY,LOSES_TO_BH,FEW_TRADES,ONE_PERIOD |

## Made money but lost to buy-and-hold

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 15m | 8.7% | -6.5% | 59.6% | 1.28 | 89 | 97.3% | -53.9% | -88.6% | LOSES_TO_BH |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 5m | 0.6% | -3.7% | 58.5% | 1.04 | 41 | 97.3% | -53.9% | -96.6% | LOSES_TO_BH,ONE_PERIOD |

## Full ranking

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 15m | 8.7% | -6.5% | 59.6% | 1.28 | 89 | 97.3% | -53.9% | -88.6% | LOSES_TO_BH |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 5m | 0.6% | -3.7% | 58.5% | 1.04 | 41 | 97.3% | -53.9% | -96.6% | LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 5m | -0.8% | -9.4% | 54.2% | 0.99 | 153 | 17.4% | -69.5% | -18.2% | LOSES_MONEY,LOSES_TO_BH |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 5m | -2.5% | -18.7% | 50.8% | 0.98 | 254 | 15.9% | -79.5% | -18.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 1h | -13.0% | -50.6% | 29.8% | 0.97 | 285 | 17.4% | -69.2% | -30.4% | LOSES_MONEY,LOSES_TO_BH |
| Donchian_20_10 | ETHUSDT | 1h | -17.6% | -62.1% | 33.5% | 0.94 | 331 | 17.4% | -69.2% | -35.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 1h | -28.5% | -69.0% | 34.6% | 0.98 | 1013 | 15.9% | -78.7% | -44.4% | LOSES_MONEY,LOSES_TO_BH |
| Donchian_20_10 | BTCUSDT | 1h | -32.4% | -50.7% | 33.2% | 0.88 | 349 | 97.3% | -53.8% | -129.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 1h | -44.7% | -69.3% | 33.1% | 0.95 | 1009 | 17.4% | -69.2% | -62.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 1h | -48.8% | -73.9% | 33.2% | 0.79 | 352 | 15.9% | -78.7% | -64.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 1h | -42.7% | -61.7% | 31.8% | 0.84 | 292 | 97.3% | -53.8% | -140.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 1h | -72.5% | -85.0% | 32.1% | 0.89 | 558 | 17.4% | -69.2% | -89.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 1h | -70.8% | -81.3% | 30.4% | 0.85 | 991 | 97.3% | -53.8% | -168.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 1h | -81.4% | -93.5% | 36.3% | 0.90 | 535 | 15.9% | -78.7% | -97.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 1h | -71.2% | -78.8% | 33.3% | 0.80 | 553 | 97.3% | -53.8% | -168.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 1h | -35.1% | -38.8% | 44.5% | 0.58 | 191 | 97.3% | -53.8% | -132.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 1h | -75.8% | -81.0% | 26.5% | 0.75 | 317 | 15.9% | -78.7% | -91.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 1h | -82.9% | -86.5% | 25.2% | 0.85 | 1767 | 15.9% | -78.7% | -98.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 15m | -84.2% | -87.2% | 27.3% | 0.77 | 1295 | 97.3% | -53.9% | -181.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 1h | -80.7% | -83.0% | 57.0% | 0.81 | 1405 | 15.9% | -78.7% | -96.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 1h | -87.1% | -88.5% | 21.3% | 0.74 | 1781 | 97.3% | -53.8% | -184.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 1h | -68.8% | -69.9% | 40.8% | 0.55 | 426 | 17.4% | -69.2% | -86.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 1h | -77.2% | -78.4% | 45.4% | 0.54 | 1035 | 97.3% | -53.8% | -174.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 1h | -86.2% | -87.3% | 50.0% | 0.59 | 1002 | 17.4% | -69.2% | -103.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 15m | -91.7% | -92.6% | 30.1% | 0.84 | 2264 | 97.3% | -53.9% | -189.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 1h | -71.2% | -72.0% | 53.7% | 0.76 | 996 | 15.9% | -78.7% | -87.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 15m | -90.9% | -91.6% | 27.8% | 0.74 | 1483 | 97.3% | -53.9% | -188.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 1h | -90.2% | -90.9% | 54.5% | 0.71 | 1413 | 17.4% | -69.2% | -107.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 1h | -86.3% | -86.9% | 20.9% | 0.80 | 1772 | 17.4% | -69.2% | -103.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 1h | -68.1% | -68.3% | 43.1% | 0.75 | 722 | 15.9% | -78.7% | -83.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 1h | -87.8% | -87.9% | 49.6% | 0.55 | 1414 | 97.3% | -53.8% | -185.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 5m | -99.4% | -99.5% | 26.0% | 0.70 | 3803 | 17.4% | -69.5% | -116.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 15m | -98.1% | -98.1% | 25.5% | 0.76 | 4015 | 97.3% | -53.9% | -195.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 5m | -99.5% | -99.5% | 29.0% | 0.70 | 4275 | 17.4% | -69.5% | -116.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 5m | -99.7% | -99.7% | 23.4% | 0.66 | 3965 | 97.3% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 5m | -99.9% | -99.9% | 28.6% | 0.69 | 3991 | 15.9% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 5m | -99.8% | -99.8% | 24.6% | 0.59 | 4561 | 97.3% | -53.9% | -197.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 5m | -99.9% | -99.9% | 29.7% | 0.71 | 4397 | 15.9% | -79.5% | -115.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 5m | -99.9% | -99.9% | 28.8% | 0.73 | 6872 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 15m | -99.6% | -99.6% | 32.2% | 0.30 | 4326 | 97.3% | -53.9% | -196.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 15m | -100.0% | -100.0% | 17.5% | 0.57 | 7499 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 5m | -100.0% | -100.0% | 25.8% | 0.67 | 6904 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 15m | -99.9% | -99.9% | 36.5% | 0.41 | 5583 | 97.3% | -53.9% | -197.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 5m | -100.0% | -100.0% | 30.7% | 0.79 | 6712 | 15.9% | -79.5% | -115.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 5m | -100.0% | -100.0% | 25.7% | 0.72 | 11801 | 15.9% | -79.5% | -115.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 5m | -100.0% | -100.0% | 22.8% | 0.58 | 12423 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 5m | -100.0% | -100.0% | 32.2% | 0.40 | 12742 | 15.9% | -79.5% | -115.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 5m | -100.0% | -100.0% | 19.0% | 0.48 | 12478 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 5m | -100.0% | -100.0% | 17.5% | 0.18 | 12277 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 5m | -100.0% | -100.0% | 35.1% | 0.46 | 16499 | 15.9% | -79.5% | -115.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 5m | -100.0% | -100.0% | 20.7% | 0.26 | 16224 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 5m | -100.0% | -100.0% | 16.7% | 0.52 | 23004 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 5m | -100.0% | -100.0% | 14.7% | 0.44 | 22919 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 5m | -100.0% | -100.0% | 19.0% | 0.63 | 22866 | 15.9% | -79.5% | -115.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 5m | -100.0% | -100.0% | 29.9% | 0.23 | 16378 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 5m | -100.0% | -100.0% | 26.7% | 0.19 | 12376 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 15m | 0.0% | 0.0% | n/a | n/a | 0 | 97.3% | -53.9% | -97.3% | LOSES_MONEY,LOSES_TO_BH,FEW_TRADES,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 1h | 0.0% | 0.0% | n/a | n/a | 0 | 97.3% | -53.8% | -97.3% | LOSES_MONEY,LOSES_TO_BH,FEW_TRADES,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 5m | 0.0% | 0.0% | n/a | n/a | 0 | 97.3% | -53.9% | -97.3% | LOSES_MONEY,LOSES_TO_BH,FEW_TRADES,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 1h | 0.0% | 0.0% | n/a | n/a | 0 | 17.4% | -69.2% | -17.4% | LOSES_MONEY,LOSES_TO_BH,FEW_TRADES,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 5m | 0.0% | 0.0% | n/a | n/a | 0 | 17.4% | -69.5% | -17.4% | LOSES_MONEY,LOSES_TO_BH,FEW_TRADES,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 1h | 0.0% | 0.0% | n/a | n/a | 0 | 15.9% | -78.7% | -15.9% | LOSES_MONEY,LOSES_TO_BH,FEW_TRADES,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 5m | 0.0% | 0.0% | n/a | n/a | 0 | 15.9% | -79.5% | -15.9% | LOSES_MONEY,LOSES_TO_BH,FEW_TRADES,ONE_PERIOD |

## WHY THIS COULD STOP WORKING

Generic risks that apply to anything in this report (strategy-specific reasons are added once real strategies and data are run):

- Regime change: a trend follower dies in chop and a mean reverter dies in a trend.
- One lucky period: check the three-slice returns and trade count before trusting a number.
- Costs are modelled, not measured: real slippage in thin books and on stops is worse.
- Bar data hides intrabar order: when a bar touches both stop and target, the true order is unknown.
- Funding, liquidations and exchange outages are not modelled unless a funding column was supplied.
- Selection bias: the more strategies tried, the more likely the best one is luck.
- Crowding: an edge others find gets arbitraged away.