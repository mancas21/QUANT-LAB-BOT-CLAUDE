> **STRESS 2x costos (8bps+4bps), 34 meses, incluye estrategias oct-13**

# Strategy research report

Costs: 8.0 bps fee/side + 4.0 bps slippage/fill, leverage 1.0x, applied to every run including stops and the final close. Signals at bar close, fills at next open. Ranked by `calmar`. Research only; no orders are placed.

## Data

- BTCUSDT_15m.csv: 99264 bars, 2024-01-01 to 2026-10-31, step 0 days 00:15:00, gaps 1, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- BTCUSDT_1h.csv: 24816 bars, 2024-01-01 to 2026-10-31, step 0 days 01:00:00, gaps 1, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- BTCUSDT_5m.csv: 289152 bars, 2024-01-01 to 2026-09-30, step 0 days 00:05:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- ETHUSDT_15m.csv: 96384 bars, 2024-01-01 to 2026-09-30, step 0 days 00:15:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- ETHUSDT_1h.csv: 24816 bars, 2024-01-01 to 2026-10-31, step 0 days 01:00:00, gaps 1, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- ETHUSDT_5m.csv: 289152 bars, 2024-01-01 to 2026-09-30, step 0 days 00:05:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- SOLUSDT_15m.csv: 96384 bars, 2024-01-01 to 2026-09-30, step 0 days 00:15:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- SOLUSDT_1h.csv: 24816 bars, 2024-01-01 to 2026-10-31, step 0 days 01:00:00, gaps 1, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- SOLUSDT_5m.csv: 289152 bars, 2024-01-01 to 2026-09-30, step 0 days 00:05:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes

## Top picks

A strategy is a pick only if it made money, beat buy-and-hold, had enough trades (>= 30) and was profitable in at least 2 of 3 equal time slices.

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 1h | 62.7% | -28.6% | 31.1% | 1.31 | 90 | -1.5% | -69.2% | 64.2% | - |

## Lost money

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 5m | -3.3% | -7.6% | 39.4% | 0.84 | 33 | 97.0% | -53.9% | -100.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 1h | -31.3% | -58.0% | 23.6% | 0.72 | 110 | 82.8% | -53.8% | -114.0% | LOSES_MONEY,LOSES_TO_BH |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 1h | -46.2% | -66.0% | 27.3% | 0.58 | 77 | -6.4% | -78.7% | -39.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 5m | -24.9% | -34.9% | 35.0% | 0.82 | 200 | 15.7% | -79.5% | -40.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 15m | -42.6% | -59.0% | 31.0% | 0.89 | 448 | 17.3% | -69.3% | -59.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 1h | -49.8% | -67.9% | 30.3% | 0.83 | 340 | -1.5% | -69.2% | -48.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 1h | -42.4% | -57.8% | 28.0% | 0.90 | 296 | -1.5% | -69.2% | -40.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 1h | -66.4% | -73.6% | 29.7% | 0.73 | 303 | 82.8% | -53.8% | -149.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 1h | -72.2% | -80.0% | 32.5% | 0.67 | 363 | -6.4% | -78.7% | -65.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 1h | -77.4% | -85.1% | 30.8% | 0.90 | 1046 | -6.4% | -78.7% | -71.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 1h | -83.4% | -91.4% | 29.2% | 0.87 | 1041 | -1.5% | -69.2% | -81.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 15m | -63.1% | -68.7% | 32.8% | 0.71 | 402 | 15.7% | -79.4% | -78.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 1h | -60.2% | -65.5% | 31.9% | 0.76 | 360 | 82.8% | -53.8% | -143.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 1h | -86.7% | -91.1% | 31.0% | 0.84 | 575 | -1.5% | -69.2% | -85.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 1h | -91.1% | -95.3% | 34.5% | 0.87 | 548 | -6.4% | -78.7% | -84.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 15m | -77.4% | -80.5% | 25.7% | 0.64 | 549 | 82.8% | -53.9% | -160.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 1h | -83.6% | -86.6% | 26.4% | 0.71 | 326 | -6.4% | -78.7% | -77.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 1h | -60.2% | -61.8% | 26.5% | 0.83 | 585 | -1.5% | -69.2% | -58.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 1h | -91.6% | -93.8% | 25.7% | 0.75 | 1014 | 82.8% | -53.8% | -174.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 15m | -59.1% | -60.2% | 26.7% | 0.54 | 217 | 17.3% | -69.3% | -76.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 5m | -93.0% | -94.3% | 26.6% | 0.58 | 943 | 15.7% | -79.5% | -108.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 1h | -75.1% | -76.1% | 27.3% | 0.59 | 374 | -1.5% | -69.2% | -73.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 1h | -87.2% | -88.3% | 30.8% | 0.72 | 572 | 82.8% | -53.8% | -170.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 1h | -89.6% | -90.5% | 27.8% | 0.63 | 625 | -6.4% | -78.7% | -83.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 15m | -96.3% | -97.2% | 30.8% | 0.70 | 1292 | 15.7% | -79.4% | -112.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 1h | -56.5% | -57.1% | 22.5% | 0.37 | 151 | 82.8% | -53.8% | -139.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 15m | -50.8% | -51.2% | 33.0% | 0.83 | 370 | 15.7% | -79.4% | -66.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 1h | -71.2% | -71.8% | 26.0% | 0.67 | 600 | 82.8% | -53.8% | -154.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 15m | -95.9% | -96.5% | 25.7% | 0.72 | 1204 | 17.3% | -69.3% | -113.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 5m | -92.3% | -92.9% | 23.3% | 0.66 | 1202 | 17.3% | -69.5% | -109.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 1h | -83.2% | -83.7% | 28.0% | 0.69 | 599 | -6.4% | -78.7% | -76.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 15m | -98.3% | -98.7% | 29.2% | 0.69 | 1434 | 15.7% | -79.4% | -114.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 5m | -94.7% | -95.1% | 21.2% | 0.60 | 1269 | 97.0% | -53.9% | -191.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 1h | -92.8% | -93.1% | 41.2% | 0.51 | 1022 | 82.8% | -53.8% | -175.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 1h | -96.3% | -96.7% | 46.2% | 0.75 | 1198 | -6.4% | -78.7% | -89.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 15m | -97.1% | -97.4% | 24.6% | 0.63 | 1330 | 82.8% | -53.9% | -179.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 1h | -94.0% | -94.2% | 45.2% | 0.64 | 991 | -1.5% | -69.2% | -92.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 1h | -92.2% | -92.4% | 45.6% | 0.69 | 972 | -6.4% | -78.7% | -85.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 15m | -99.2% | -99.3% | 31.9% | 0.77 | 2157 | 15.7% | -79.4% | -114.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 1h | -96.8% | -97.0% | 41.9% | 0.49 | 1222 | 82.8% | -53.8% | -179.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 1h | -97.7% | -97.8% | 44.9% | 0.63 | 1232 | -1.5% | -69.2% | -96.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 15m | -98.7% | -98.8% | 24.3% | 0.62 | 1531 | 82.8% | -53.9% | -181.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 15m | -98.6% | -98.6% | 28.6% | 0.77 | 2206 | 17.3% | -69.3% | -115.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 15m | -97.8% | -97.9% | 27.6% | 0.67 | 1406 | 17.3% | -69.3% | -115.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 15m | -99.5% | -99.6% | 26.3% | 0.71 | 2323 | 82.8% | -53.9% | -182.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 15m | -100.0% | -100.0% | 25.9% | 0.79 | 3873 | 15.7% | -79.4% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 15m | -99.8% | -99.8% | 18.2% | 0.40 | 2557 | 82.8% | -53.9% | -182.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 15m | -99.9% | -99.9% | 23.7% | 0.46 | 2531 | 15.7% | -79.4% | -115.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 15m | -99.8% | -99.8% | 20.2% | 0.44 | 2517 | 17.3% | -69.3% | -117.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 5m | -100.0% | -100.0% | 22.5% | 0.52 | 3803 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 15m | -100.0% | -100.0% | 40.4% | 0.54 | 3813 | 15.7% | -79.4% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 15m | -100.0% | -100.0% | 20.8% | 0.57 | 4123 | 82.8% | -53.9% | -182.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 15m | -100.0% | -100.0% | 22.9% | 0.63 | 4192 | 17.3% | -69.3% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 5m | -100.0% | -100.0% | 25.2% | 0.58 | 3991 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 5m | -100.0% | -100.0% | 18.7% | 0.46 | 3965 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 15m | -100.0% | -100.0% | 37.0% | 0.39 | 3901 | 17.3% | -69.3% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 15m | -100.0% | -100.0% | 41.4% | 0.59 | 4698 | 15.7% | -79.4% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 5m | -100.0% | -100.0% | 18.7% | 0.41 | 4561 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 5m | -100.0% | -100.0% | 24.2% | 0.52 | 4275 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 15m | -100.0% | -100.0% | 38.3% | 0.45 | 4739 | 17.3% | -69.3% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 5m | -100.0% | -100.0% | 25.9% | 0.59 | 4397 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 15m | -100.0% | -100.0% | 29.5% | 0.31 | 3926 | 82.8% | -53.9% | -182.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 15m | -100.0% | -100.0% | 31.4% | 0.37 | 4748 | 82.8% | -53.9% | -182.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 5m | -100.0% | -100.0% | 24.8% | 0.51 | 6872 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 5m | -100.0% | -100.0% | 27.1% | 0.67 | 6712 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 5m | -100.0% | -100.0% | 21.3% | 0.47 | 6904 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 5m | -100.0% | -100.0% | 16.5% | 0.31 | 7471 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 5m | -100.0% | -100.0% | 19.0% | 0.44 | 7630 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 5m | -100.0% | -100.0% | 20.6% | 0.55 | 11801 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 5m | -100.0% | -100.0% | 30.2% | 0.39 | 11192 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 5m | -100.0% | -100.0% | 17.7% | 0.35 | 12423 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 5m | -100.0% | -100.0% | 14.0% | 0.25 | 12478 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 5m | -100.0% | -100.0% | 24.1% | 0.13 | 11067 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 5m | -100.0% | -100.0% | 15.6% | 0.13 | 10781 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 5m | -100.0% | -100.0% | 26.7% | 0.16 | 13732 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 5m | -100.0% | -100.0% | 31.8% | 0.41 | 13793 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 5m | -100.0% | -100.0% | 18.5% | 0.19 | 13488 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 5m | -100.0% | -100.0% | 13.3% | 0.29 | 7544 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 5m | -37.7% | -37.7% | 31.2% | 0.54 | 125 | 17.3% | -69.5% | -54.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |

## Made money but lost to buy-and-hold

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 15m | 1.0% | -11.9% | 40.3% | 1.02 | 72 | 82.8% | -53.9% | -81.7% | LOSES_TO_BH |

## Full ranking

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 1h | 62.7% | -28.6% | 31.1% | 1.31 | 90 | -1.5% | -69.2% | 64.2% | - |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 15m | 1.0% | -11.9% | 40.3% | 1.02 | 72 | 82.8% | -53.9% | -81.7% | LOSES_TO_BH |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 5m | -3.3% | -7.6% | 39.4% | 0.84 | 33 | 97.0% | -53.9% | -100.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 1h | -31.3% | -58.0% | 23.6% | 0.72 | 110 | 82.8% | -53.8% | -114.0% | LOSES_MONEY,LOSES_TO_BH |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 1h | -46.2% | -66.0% | 27.3% | 0.58 | 77 | -6.4% | -78.7% | -39.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 5m | -24.9% | -34.9% | 35.0% | 0.82 | 200 | 15.7% | -79.5% | -40.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 15m | -42.6% | -59.0% | 31.0% | 0.89 | 448 | 17.3% | -69.3% | -59.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 1h | -49.8% | -67.9% | 30.3% | 0.83 | 340 | -1.5% | -69.2% | -48.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 1h | -42.4% | -57.8% | 28.0% | 0.90 | 296 | -1.5% | -69.2% | -40.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 1h | -66.4% | -73.6% | 29.7% | 0.73 | 303 | 82.8% | -53.8% | -149.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 1h | -72.2% | -80.0% | 32.5% | 0.67 | 363 | -6.4% | -78.7% | -65.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 1h | -77.4% | -85.1% | 30.8% | 0.90 | 1046 | -6.4% | -78.7% | -71.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 1h | -83.4% | -91.4% | 29.2% | 0.87 | 1041 | -1.5% | -69.2% | -81.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 15m | -63.1% | -68.7% | 32.8% | 0.71 | 402 | 15.7% | -79.4% | -78.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 1h | -60.2% | -65.5% | 31.9% | 0.76 | 360 | 82.8% | -53.8% | -143.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 1h | -86.7% | -91.1% | 31.0% | 0.84 | 575 | -1.5% | -69.2% | -85.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 1h | -91.1% | -95.3% | 34.5% | 0.87 | 548 | -6.4% | -78.7% | -84.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 15m | -77.4% | -80.5% | 25.7% | 0.64 | 549 | 82.8% | -53.9% | -160.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 1h | -83.6% | -86.6% | 26.4% | 0.71 | 326 | -6.4% | -78.7% | -77.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 1h | -60.2% | -61.8% | 26.5% | 0.83 | 585 | -1.5% | -69.2% | -58.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 1h | -91.6% | -93.8% | 25.7% | 0.75 | 1014 | 82.8% | -53.8% | -174.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 15m | -59.1% | -60.2% | 26.7% | 0.54 | 217 | 17.3% | -69.3% | -76.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 5m | -93.0% | -94.3% | 26.6% | 0.58 | 943 | 15.7% | -79.5% | -108.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 1h | -75.1% | -76.1% | 27.3% | 0.59 | 374 | -1.5% | -69.2% | -73.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 1h | -87.2% | -88.3% | 30.8% | 0.72 | 572 | 82.8% | -53.8% | -170.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 1h | -89.6% | -90.5% | 27.8% | 0.63 | 625 | -6.4% | -78.7% | -83.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 15m | -96.3% | -97.2% | 30.8% | 0.70 | 1292 | 15.7% | -79.4% | -112.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 1h | -56.5% | -57.1% | 22.5% | 0.37 | 151 | 82.8% | -53.8% | -139.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 15m | -50.8% | -51.2% | 33.0% | 0.83 | 370 | 15.7% | -79.4% | -66.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 1h | -71.2% | -71.8% | 26.0% | 0.67 | 600 | 82.8% | -53.8% | -154.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 15m | -95.9% | -96.5% | 25.7% | 0.72 | 1204 | 17.3% | -69.3% | -113.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 5m | -92.3% | -92.9% | 23.3% | 0.66 | 1202 | 17.3% | -69.5% | -109.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 1h | -83.2% | -83.7% | 28.0% | 0.69 | 599 | -6.4% | -78.7% | -76.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 15m | -98.3% | -98.7% | 29.2% | 0.69 | 1434 | 15.7% | -79.4% | -114.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 5m | -94.7% | -95.1% | 21.2% | 0.60 | 1269 | 97.0% | -53.9% | -191.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 1h | -92.8% | -93.1% | 41.2% | 0.51 | 1022 | 82.8% | -53.8% | -175.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 1h | -96.3% | -96.7% | 46.2% | 0.75 | 1198 | -6.4% | -78.7% | -89.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 15m | -97.1% | -97.4% | 24.6% | 0.63 | 1330 | 82.8% | -53.9% | -179.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 1h | -94.0% | -94.2% | 45.2% | 0.64 | 991 | -1.5% | -69.2% | -92.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 1h | -92.2% | -92.4% | 45.6% | 0.69 | 972 | -6.4% | -78.7% | -85.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 15m | -99.2% | -99.3% | 31.9% | 0.77 | 2157 | 15.7% | -79.4% | -114.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 1h | -96.8% | -97.0% | 41.9% | 0.49 | 1222 | 82.8% | -53.8% | -179.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 1h | -97.7% | -97.8% | 44.9% | 0.63 | 1232 | -1.5% | -69.2% | -96.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 15m | -98.7% | -98.8% | 24.3% | 0.62 | 1531 | 82.8% | -53.9% | -181.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 15m | -98.6% | -98.6% | 28.6% | 0.77 | 2206 | 17.3% | -69.3% | -115.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 15m | -97.8% | -97.9% | 27.6% | 0.67 | 1406 | 17.3% | -69.3% | -115.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 15m | -99.5% | -99.6% | 26.3% | 0.71 | 2323 | 82.8% | -53.9% | -182.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 15m | -100.0% | -100.0% | 25.9% | 0.79 | 3873 | 15.7% | -79.4% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 15m | -99.8% | -99.8% | 18.2% | 0.40 | 2557 | 82.8% | -53.9% | -182.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 15m | -99.9% | -99.9% | 23.7% | 0.46 | 2531 | 15.7% | -79.4% | -115.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 15m | -99.8% | -99.8% | 20.2% | 0.44 | 2517 | 17.3% | -69.3% | -117.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 5m | -100.0% | -100.0% | 22.5% | 0.52 | 3803 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 15m | -100.0% | -100.0% | 40.4% | 0.54 | 3813 | 15.7% | -79.4% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 15m | -100.0% | -100.0% | 20.8% | 0.57 | 4123 | 82.8% | -53.9% | -182.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 15m | -100.0% | -100.0% | 22.9% | 0.63 | 4192 | 17.3% | -69.3% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 5m | -100.0% | -100.0% | 25.2% | 0.58 | 3991 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 5m | -100.0% | -100.0% | 18.7% | 0.46 | 3965 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 15m | -100.0% | -100.0% | 37.0% | 0.39 | 3901 | 17.3% | -69.3% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 15m | -100.0% | -100.0% | 41.4% | 0.59 | 4698 | 15.7% | -79.4% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 5m | -100.0% | -100.0% | 18.7% | 0.41 | 4561 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 5m | -100.0% | -100.0% | 24.2% | 0.52 | 4275 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 15m | -100.0% | -100.0% | 38.3% | 0.45 | 4739 | 17.3% | -69.3% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 5m | -100.0% | -100.0% | 25.9% | 0.59 | 4397 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 15m | -100.0% | -100.0% | 29.5% | 0.31 | 3926 | 82.8% | -53.9% | -182.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 15m | -100.0% | -100.0% | 31.4% | 0.37 | 4748 | 82.8% | -53.9% | -182.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 5m | -100.0% | -100.0% | 24.8% | 0.51 | 6872 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 5m | -100.0% | -100.0% | 27.1% | 0.67 | 6712 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 5m | -100.0% | -100.0% | 21.3% | 0.47 | 6904 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 5m | -100.0% | -100.0% | 16.5% | 0.31 | 7471 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 5m | -100.0% | -100.0% | 19.0% | 0.44 | 7630 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 5m | -100.0% | -100.0% | 20.6% | 0.55 | 11801 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 5m | -100.0% | -100.0% | 30.2% | 0.39 | 11192 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 5m | -100.0% | -100.0% | 17.7% | 0.35 | 12423 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 5m | -100.0% | -100.0% | 14.0% | 0.25 | 12478 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 5m | -100.0% | -100.0% | 24.1% | 0.13 | 11067 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 5m | -100.0% | -100.0% | 15.6% | 0.13 | 10781 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 5m | -100.0% | -100.0% | 26.7% | 0.16 | 13732 | 17.3% | -69.5% | -117.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 5m | -100.0% | -100.0% | 31.8% | 0.41 | 13793 | 15.7% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 5m | -100.0% | -100.0% | 18.5% | 0.19 | 13488 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 5m | -100.0% | -100.0% | 13.3% | 0.29 | 7544 | 97.0% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 5m | -37.7% | -37.7% | 31.2% | 0.54 | 125 | 17.3% | -69.5% | -54.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |

## WHY THIS COULD STOP WORKING

Generic risks that apply to anything in this report (strategy-specific reasons are added once real strategies and data are run):

- Regime change: a trend follower dies in chop and a mean reverter dies in a trend.
- One lucky period: check the three-slice returns and trade count before trusting a number.
- Costs are modelled, not measured: real slippage in thin books and on stops is worse.
- Bar data hides intrabar order: when a bar touches both stop and target, the true order is unknown.
- Funding, liquidations and exchange outages are not modelled unless a funding column was supplied.
- Selection bias: the more strategies tried, the more likely the best one is luck.
- Crowding: an edge others find gets arbitraged away.