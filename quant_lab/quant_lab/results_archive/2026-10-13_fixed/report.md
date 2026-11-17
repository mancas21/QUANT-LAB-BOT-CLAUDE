# Strategy research report

Costs: 4.0 bps fee/side + 2.0 bps slippage/fill, leverage 1.0x, applied to every run including stops and the final close. Signals at bar close, fills at next open. Ranked by `calmar`. Research only; no orders are placed.

## Data

- BTCUSDT_15m.csv: 96384 bars, 2024-01-01 to 2026-09-30, step 0 days 00:15:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- BTCUSDT_1h.csv: 24096 bars, 2024-01-01 to 2026-09-30, step 0 days 01:00:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- BTCUSDT_5m.csv: 289152 bars, 2024-01-01 to 2026-09-30, step 0 days 00:05:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- ETHUSDT_15m.csv: 96384 bars, 2024-01-01 to 2026-09-30, step 0 days 00:15:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- ETHUSDT_1h.csv: 24096 bars, 2024-01-01 to 2026-09-30, step 0 days 01:00:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- ETHUSDT_5m.csv: 289152 bars, 2024-01-01 to 2026-09-30, step 0 days 00:05:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- SOLUSDT_15m.csv: 96384 bars, 2024-01-01 to 2026-09-30, step 0 days 00:15:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- SOLUSDT_1h.csv: 24096 bars, 2024-01-01 to 2026-09-30, step 0 days 01:00:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- SOLUSDT_5m.csv: 289152 bars, 2024-01-01 to 2026-09-30, step 0 days 00:05:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes

## Top picks

A strategy is a pick only if it made money, beat buy-and-hold, had enough trades (>= 30) and was profitable in at least 2 of 3 equal time slices.

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 1h | 93.6% | -27.3% | 34.9% | 1.50 | 86 | 17.4% | -69.2% | 76.2% | - |

## Lost money

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 5m | -4.3% | -23.2% | 36.5% | 0.97 | 200 | 15.9% | -79.5% | -20.2% | LOSES_MONEY,LOSES_TO_BH |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 1h | -13.0% | -50.6% | 29.8% | 0.97 | 285 | 17.4% | -69.2% | -30.4% | LOSES_MONEY,LOSES_TO_BH |
| Donchian_20_10 | ETHUSDT | 1h | -17.6% | -62.1% | 33.5% | 0.94 | 331 | 17.4% | -69.2% | -35.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 1h | -20.3% | -53.5% | 24.3% | 0.81 | 107 | 97.3% | -53.8% | -117.6% | LOSES_MONEY,LOSES_TO_BH |
| TsMom_168_vol90 | SOLUSDT | 1h | -28.5% | -69.0% | 34.6% | 0.98 | 1013 | 15.9% | -78.7% | -44.4% | LOSES_MONEY,LOSES_TO_BH |
| MomTrend_12_26_50_3 | ETHUSDT | 1h | -19.8% | -43.3% | 28.3% | 0.96 | 568 | 17.4% | -69.2% | -37.2% | LOSES_MONEY,LOSES_TO_BH |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 15m | -23.5% | -41.9% | 34.3% | 0.93 | 370 | 15.9% | -79.4% | -39.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 1h | -39.7% | -63.5% | 28.4% | 0.63 | 74 | 15.9% | -78.7% | -55.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 1h | -32.4% | -50.7% | 33.2% | 0.88 | 349 | 97.3% | -53.8% | -129.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 1h | -44.7% | -69.3% | 33.1% | 0.95 | 1009 | 17.4% | -69.2% | -62.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 1h | -48.8% | -73.9% | 33.2% | 0.79 | 352 | 15.9% | -78.7% | -64.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 1h | -42.7% | -61.7% | 31.8% | 0.84 | 292 | 97.3% | -53.8% | -140.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 15m | -39.1% | -55.2% | 33.6% | 0.84 | 402 | 15.9% | -79.4% | -55.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 15m | -54.5% | -66.3% | 29.0% | 0.77 | 535 | 97.3% | -53.9% | -151.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 1h | -37.3% | -45.0% | 28.8% | 0.85 | 577 | 97.3% | -53.8% | -134.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 1h | -72.5% | -85.0% | 32.1% | 0.89 | 558 | 17.4% | -69.2% | -89.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 1h | -70.8% | -81.3% | 30.4% | 0.85 | 991 | 97.3% | -53.8% | -168.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 1h | -81.4% | -93.5% | 36.3% | 0.90 | 535 | 15.9% | -78.7% | -97.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 1h | -71.2% | -78.8% | 33.3% | 0.80 | 553 | 97.3% | -53.8% | -168.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 15m | -83.4% | -89.2% | 32.2% | 0.81 | 1292 | 15.9% | -79.4% | -99.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 1h | -75.8% | -81.0% | 26.5% | 0.75 | 317 | 15.9% | -78.7% | -91.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 15m | -47.4% | -50.0% | 28.6% | 0.63 | 217 | 17.4% | -69.3% | -64.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 5m | -78.3% | -82.3% | 29.4% | 0.71 | 943 | 15.9% | -79.5% | -94.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 1h | -76.7% | -80.3% | 31.0% | 0.73 | 610 | 15.9% | -78.7% | -92.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 1h | -67.0% | -69.9% | 28.7% | 0.79 | 595 | 15.9% | -78.7% | -82.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 5m | -66.3% | -69.0% | 25.6% | 0.83 | 1202 | 17.4% | -69.5% | -83.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 15m | -84.2% | -87.2% | 27.3% | 0.77 | 1295 | 97.3% | -53.9% | -181.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 1h | -83.7% | -86.6% | 48.5% | 0.85 | 1167 | 15.9% | -78.7% | -99.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 15m | -83.5% | -86.2% | 26.7% | 0.83 | 1204 | 17.4% | -69.3% | -100.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 15m | -90.5% | -93.4% | 31.4% | 0.80 | 1434 | 15.9% | -79.4% | -106.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 5m | -75.1% | -77.3% | 25.5% | 0.76 | 1269 | 97.3% | -53.9% | -172.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 5m | -27.5% | -28.2% | 32.8% | 0.66 | 125 | 17.4% | -69.5% | -44.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 15m | -88.9% | -91.3% | 34.6% | 0.88 | 2157 | 15.9% | -79.4% | -104.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 1h | -47.5% | -48.6% | 24.7% | 0.45 | 150 | 97.3% | -53.8% | -144.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 15m | -79.6% | -81.4% | 31.3% | 0.92 | 2206 | 17.4% | -69.3% | -97.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 1h | -60.8% | -62.2% | 28.4% | 0.69 | 370 | 17.4% | -69.2% | -78.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 1h | -72.0% | -73.0% | 48.1% | 0.83 | 946 | 15.9% | -78.7% | -87.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 1h | -76.1% | -77.1% | 47.0% | 0.69 | 992 | 97.3% | -53.8% | -173.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 15m | -91.7% | -92.6% | 30.1% | 0.84 | 2264 | 97.3% | -53.9% | -189.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 1h | -78.8% | -79.6% | 50.2% | 0.78 | 963 | 17.4% | -69.2% | -96.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 15m | -97.2% | -98.1% | 30.6% | 0.90 | 3873 | 15.9% | -79.4% | -113.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 15m | -90.9% | -91.6% | 27.8% | 0.74 | 1483 | 97.3% | -53.9% | -188.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 15m | -88.4% | -89.0% | 30.4% | 0.80 | 1406 | 17.4% | -69.3% | -105.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 15m | -95.9% | -96.1% | 23.0% | 0.57 | 2474 | 97.3% | -53.9% | -193.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 1h | -89.3% | -89.5% | 49.5% | 0.76 | 1201 | 17.4% | -69.2% | -106.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 15m | -95.8% | -95.9% | 23.4% | 0.64 | 2517 | 17.4% | -69.3% | -113.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 5m | -99.4% | -99.5% | 26.0% | 0.70 | 3803 | 17.4% | -69.5% | -116.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 15m | -98.1% | -98.1% | 25.5% | 0.76 | 4015 | 97.3% | -53.9% | -195.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 15m | -98.7% | -98.7% | 28.0% | 0.81 | 4192 | 17.4% | -69.3% | -116.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 15m | -98.5% | -98.5% | 26.2% | 0.61 | 2531 | 15.9% | -79.4% | -114.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 15m | -98.4% | -98.4% | 46.6% | 0.75 | 3813 | 15.9% | -79.4% | -114.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 5m | -99.5% | -99.5% | 29.0% | 0.70 | 4275 | 17.4% | -69.5% | -116.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 5m | -99.7% | -99.7% | 23.4% | 0.66 | 3965 | 97.3% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 5m | -99.9% | -99.9% | 28.6% | 0.69 | 3991 | 15.9% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 15m | -99.2% | -99.2% | 47.6% | 0.80 | 4698 | 15.9% | -79.4% | -115.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 15m | -98.6% | -98.6% | 46.8% | 0.67 | 3901 | 17.4% | -69.3% | -116.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 15m | -98.9% | -98.9% | 41.1% | 0.55 | 3818 | 97.3% | -53.9% | -196.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 5m | -99.8% | -99.8% | 24.6% | 0.59 | 4561 | 97.3% | -53.9% | -197.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 15m | -99.6% | -99.6% | 47.3% | 0.71 | 4739 | 17.4% | -69.3% | -117.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 5m | -99.9% | -99.9% | 29.7% | 0.71 | 4397 | 15.9% | -79.5% | -115.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 5m | -99.9% | -99.9% | 28.8% | 0.73 | 6872 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 15m | -99.6% | -99.6% | 42.3% | 0.60 | 4620 | 97.3% | -53.9% | -196.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 5m | -100.0% | -100.0% | 25.8% | 0.67 | 6904 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 5m | -100.0% | -100.0% | 30.7% | 0.79 | 6712 | 15.9% | -79.5% | -115.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 5m | -100.0% | -100.0% | 21.0% | 0.54 | 7471 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 5m | -100.0% | -100.0% | 23.5% | 0.61 | 7630 | 15.9% | -79.5% | -115.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 5m | -100.0% | -100.0% | 18.6% | 0.48 | 7544 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 5m | -100.0% | -100.0% | 25.7% | 0.72 | 11801 | 15.9% | -79.5% | -115.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 5m | -100.0% | -100.0% | 41.5% | 0.64 | 11192 | 15.9% | -79.5% | -115.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 5m | -100.0% | -100.0% | 31.1% | 0.36 | 10781 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 5m | -100.0% | -100.0% | 22.8% | 0.58 | 12423 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 5m | -100.0% | -100.0% | 38.5% | 0.37 | 11067 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 5m | -100.0% | -100.0% | 42.4% | 0.65 | 13793 | 15.9% | -79.5% | -115.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 5m | -100.0% | -100.0% | 19.0% | 0.48 | 12478 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 5m | -100.0% | -100.0% | 33.0% | 0.41 | 13488 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 5m | -100.0% | -100.0% | 39.8% | 0.40 | 13732 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 1h | -87.0% | -87.0% | 47.4% | 0.65 | 1190 | 97.3% | -53.8% | -184.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |

## Made money but lost to buy-and-hold

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 15m | 9.4% | -9.6% | 41.7% | 1.23 | 72 | 97.3% | -53.9% | -87.9% | LOSES_TO_BH |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 5m | 0.4% | -6.5% | 45.5% | 1.02 | 33 | 97.3% | -53.9% | -96.9% | LOSES_TO_BH |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 15m | 2.0% | -51.2% | 33.3% | 1.00 | 448 | 17.4% | -69.3% | -15.4% | LOSES_TO_BH |

## Full ranking

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 1h | 93.6% | -27.3% | 34.9% | 1.50 | 86 | 17.4% | -69.2% | 76.2% | - |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 15m | 9.4% | -9.6% | 41.7% | 1.23 | 72 | 97.3% | -53.9% | -87.9% | LOSES_TO_BH |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 5m | 0.4% | -6.5% | 45.5% | 1.02 | 33 | 97.3% | -53.9% | -96.9% | LOSES_TO_BH |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 15m | 2.0% | -51.2% | 33.3% | 1.00 | 448 | 17.4% | -69.3% | -15.4% | LOSES_TO_BH |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 5m | -4.3% | -23.2% | 36.5% | 0.97 | 200 | 15.9% | -79.5% | -20.2% | LOSES_MONEY,LOSES_TO_BH |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 1h | -13.0% | -50.6% | 29.8% | 0.97 | 285 | 17.4% | -69.2% | -30.4% | LOSES_MONEY,LOSES_TO_BH |
| Donchian_20_10 | ETHUSDT | 1h | -17.6% | -62.1% | 33.5% | 0.94 | 331 | 17.4% | -69.2% | -35.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 1h | -20.3% | -53.5% | 24.3% | 0.81 | 107 | 97.3% | -53.8% | -117.6% | LOSES_MONEY,LOSES_TO_BH |
| TsMom_168_vol90 | SOLUSDT | 1h | -28.5% | -69.0% | 34.6% | 0.98 | 1013 | 15.9% | -78.7% | -44.4% | LOSES_MONEY,LOSES_TO_BH |
| MomTrend_12_26_50_3 | ETHUSDT | 1h | -19.8% | -43.3% | 28.3% | 0.96 | 568 | 17.4% | -69.2% | -37.2% | LOSES_MONEY,LOSES_TO_BH |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 15m | -23.5% | -41.9% | 34.3% | 0.93 | 370 | 15.9% | -79.4% | -39.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 1h | -39.7% | -63.5% | 28.4% | 0.63 | 74 | 15.9% | -78.7% | -55.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 1h | -32.4% | -50.7% | 33.2% | 0.88 | 349 | 97.3% | -53.8% | -129.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 1h | -44.7% | -69.3% | 33.1% | 0.95 | 1009 | 17.4% | -69.2% | -62.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 1h | -48.8% | -73.9% | 33.2% | 0.79 | 352 | 15.9% | -78.7% | -64.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 1h | -42.7% | -61.7% | 31.8% | 0.84 | 292 | 97.3% | -53.8% | -140.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 15m | -39.1% | -55.2% | 33.6% | 0.84 | 402 | 15.9% | -79.4% | -55.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 15m | -54.5% | -66.3% | 29.0% | 0.77 | 535 | 97.3% | -53.9% | -151.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 1h | -37.3% | -45.0% | 28.8% | 0.85 | 577 | 97.3% | -53.8% | -134.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 1h | -72.5% | -85.0% | 32.1% | 0.89 | 558 | 17.4% | -69.2% | -89.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 1h | -70.8% | -81.3% | 30.4% | 0.85 | 991 | 97.3% | -53.8% | -168.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 1h | -81.4% | -93.5% | 36.3% | 0.90 | 535 | 15.9% | -78.7% | -97.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 1h | -71.2% | -78.8% | 33.3% | 0.80 | 553 | 97.3% | -53.8% | -168.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 15m | -83.4% | -89.2% | 32.2% | 0.81 | 1292 | 15.9% | -79.4% | -99.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 1h | -75.8% | -81.0% | 26.5% | 0.75 | 317 | 15.9% | -78.7% | -91.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 15m | -47.4% | -50.0% | 28.6% | 0.63 | 217 | 17.4% | -69.3% | -64.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 5m | -78.3% | -82.3% | 29.4% | 0.71 | 943 | 15.9% | -79.5% | -94.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 1h | -76.7% | -80.3% | 31.0% | 0.73 | 610 | 15.9% | -78.7% | -92.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 1h | -67.0% | -69.9% | 28.7% | 0.79 | 595 | 15.9% | -78.7% | -82.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 5m | -66.3% | -69.0% | 25.6% | 0.83 | 1202 | 17.4% | -69.5% | -83.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 15m | -84.2% | -87.2% | 27.3% | 0.77 | 1295 | 97.3% | -53.9% | -181.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 1h | -83.7% | -86.6% | 48.5% | 0.85 | 1167 | 15.9% | -78.7% | -99.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 15m | -83.5% | -86.2% | 26.7% | 0.83 | 1204 | 17.4% | -69.3% | -100.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 15m | -90.5% | -93.4% | 31.4% | 0.80 | 1434 | 15.9% | -79.4% | -106.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 5m | -75.1% | -77.3% | 25.5% | 0.76 | 1269 | 97.3% | -53.9% | -172.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 5m | -27.5% | -28.2% | 32.8% | 0.66 | 125 | 17.4% | -69.5% | -44.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 15m | -88.9% | -91.3% | 34.6% | 0.88 | 2157 | 15.9% | -79.4% | -104.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 1h | -47.5% | -48.6% | 24.7% | 0.45 | 150 | 97.3% | -53.8% | -144.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 15m | -79.6% | -81.4% | 31.3% | 0.92 | 2206 | 17.4% | -69.3% | -97.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 1h | -60.8% | -62.2% | 28.4% | 0.69 | 370 | 17.4% | -69.2% | -78.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 1h | -72.0% | -73.0% | 48.1% | 0.83 | 946 | 15.9% | -78.7% | -87.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 1h | -76.1% | -77.1% | 47.0% | 0.69 | 992 | 97.3% | -53.8% | -173.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 15m | -91.7% | -92.6% | 30.1% | 0.84 | 2264 | 97.3% | -53.9% | -189.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 1h | -78.8% | -79.6% | 50.2% | 0.78 | 963 | 17.4% | -69.2% | -96.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 15m | -97.2% | -98.1% | 30.6% | 0.90 | 3873 | 15.9% | -79.4% | -113.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 15m | -90.9% | -91.6% | 27.8% | 0.74 | 1483 | 97.3% | -53.9% | -188.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 15m | -88.4% | -89.0% | 30.4% | 0.80 | 1406 | 17.4% | -69.3% | -105.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 15m | -95.9% | -96.1% | 23.0% | 0.57 | 2474 | 97.3% | -53.9% | -193.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 1h | -89.3% | -89.5% | 49.5% | 0.76 | 1201 | 17.4% | -69.2% | -106.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 15m | -95.8% | -95.9% | 23.4% | 0.64 | 2517 | 17.4% | -69.3% | -113.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 5m | -99.4% | -99.5% | 26.0% | 0.70 | 3803 | 17.4% | -69.5% | -116.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 15m | -98.1% | -98.1% | 25.5% | 0.76 | 4015 | 97.3% | -53.9% | -195.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 15m | -98.7% | -98.7% | 28.0% | 0.81 | 4192 | 17.4% | -69.3% | -116.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 15m | -98.5% | -98.5% | 26.2% | 0.61 | 2531 | 15.9% | -79.4% | -114.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 15m | -98.4% | -98.4% | 46.6% | 0.75 | 3813 | 15.9% | -79.4% | -114.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 5m | -99.5% | -99.5% | 29.0% | 0.70 | 4275 | 17.4% | -69.5% | -116.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 5m | -99.7% | -99.7% | 23.4% | 0.66 | 3965 | 97.3% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 5m | -99.9% | -99.9% | 28.6% | 0.69 | 3991 | 15.9% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 15m | -99.2% | -99.2% | 47.6% | 0.80 | 4698 | 15.9% | -79.4% | -115.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 15m | -98.6% | -98.6% | 46.8% | 0.67 | 3901 | 17.4% | -69.3% | -116.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 15m | -98.9% | -98.9% | 41.1% | 0.55 | 3818 | 97.3% | -53.9% | -196.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 5m | -99.8% | -99.8% | 24.6% | 0.59 | 4561 | 97.3% | -53.9% | -197.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 15m | -99.6% | -99.6% | 47.3% | 0.71 | 4739 | 17.4% | -69.3% | -117.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 5m | -99.9% | -99.9% | 29.7% | 0.71 | 4397 | 15.9% | -79.5% | -115.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 5m | -99.9% | -99.9% | 28.8% | 0.73 | 6872 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 15m | -99.6% | -99.6% | 42.3% | 0.60 | 4620 | 97.3% | -53.9% | -196.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 5m | -100.0% | -100.0% | 25.8% | 0.67 | 6904 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 5m | -100.0% | -100.0% | 30.7% | 0.79 | 6712 | 15.9% | -79.5% | -115.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 5m | -100.0% | -100.0% | 21.0% | 0.54 | 7471 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 5m | -100.0% | -100.0% | 23.5% | 0.61 | 7630 | 15.9% | -79.5% | -115.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 5m | -100.0% | -100.0% | 18.6% | 0.48 | 7544 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 5m | -100.0% | -100.0% | 25.7% | 0.72 | 11801 | 15.9% | -79.5% | -115.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 5m | -100.0% | -100.0% | 41.5% | 0.64 | 11192 | 15.9% | -79.5% | -115.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 5m | -100.0% | -100.0% | 31.1% | 0.36 | 10781 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 5m | -100.0% | -100.0% | 22.8% | 0.58 | 12423 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 5m | -100.0% | -100.0% | 38.5% | 0.37 | 11067 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 5m | -100.0% | -100.0% | 42.4% | 0.65 | 13793 | 15.9% | -79.5% | -115.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 5m | -100.0% | -100.0% | 19.0% | 0.48 | 12478 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 5m | -100.0% | -100.0% | 33.0% | 0.41 | 13488 | 97.3% | -53.9% | -197.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 5m | -100.0% | -100.0% | 39.8% | 0.40 | 13732 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 1h | -87.0% | -87.0% | 47.4% | 0.65 | 1190 | 97.3% | -53.8% | -184.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |

## WHY THIS COULD STOP WORKING

Generic risks that apply to anything in this report (strategy-specific reasons are added once real strategies and data are run):

- Regime change: a trend follower dies in chop and a mean reverter dies in a trend.
- One lucky period: check the three-slice returns and trade count before trusting a number.
- Costs are modelled, not measured: real slippage in thin books and on stops is worse.
- Bar data hides intrabar order: when a bar touches both stop and target, the true order is unknown.
- Funding, liquidations and exchange outages are not modelled unless a funding column was supplied.
- Selection bias: the more strategies tried, the more likely the best one is luck.
- Crowding: an edge others find gets arbitraged away.