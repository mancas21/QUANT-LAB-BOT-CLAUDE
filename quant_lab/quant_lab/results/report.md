> **Refresh 2026-11-17: data 2024-01-01 -> 2026-11-16, 9 files, baseline costs 4+2 bps**

# Strategy research report

Costs: 4.0 bps fee/side + 2.0 bps slippage/fill, leverage 1.0x, applied to every run including stops and the final close. Signals at bar close, fills at next open. Ranked by `calmar`. Research only; no orders are placed.

## Data

- BTCUSDT_15m.csv: 100896 bars, 2024-01-01 to 2026-11-16, step 0 days 00:15:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- BTCUSDT_1h.csv: 25224 bars, 2024-01-01 to 2026-11-16, step 0 days 01:00:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- BTCUSDT_5m.csv: 302688 bars, 2024-01-01 to 2026-11-16, step 0 days 00:05:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- ETHUSDT_15m.csv: 100896 bars, 2024-01-01 to 2026-11-16, step 0 days 00:15:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- ETHUSDT_1h.csv: 25224 bars, 2024-01-01 to 2026-11-16, step 0 days 01:00:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- ETHUSDT_5m.csv: 302688 bars, 2024-01-01 to 2026-11-16, step 0 days 00:05:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- SOLUSDT_15m.csv: 100896 bars, 2024-01-01 to 2026-11-16, step 0 days 00:15:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- SOLUSDT_1h.csv: 25224 bars, 2024-01-01 to 2026-11-16, step 0 days 01:00:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes
- SOLUSDT_5m.csv: 302688 bars, 2024-01-01 to 2026-11-16, step 0 days 00:05:00, gaps 0, bad bars 0, NaNs 0, duplicate timestamps removed 0, funding column yes

## Top picks

A strategy is a pick only if it made money, beat buy-and-hold, had enough trades (>= 30) and was profitable in at least 2 of 3 equal time slices.

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 1h | 74.9% | -29.9% | 32.6% | 1.36 | 92 | -20.4% | -69.2% | 95.3% | - |

## Lost money

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TsMom_168_vol90 | SOLUSDT | 1h | -2.8% | -69.0% | 34.9% | 1.00 | 1057 | -29.8% | -78.7% | 27.0% | LOSES_MONEY,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 15m | -8.1% | -53.1% | 32.4% | 0.98 | 475 | -20.4% | -69.3% | 12.3% | LOSES_MONEY |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 5m | -4.6% | -23.2% | 36.6% | 0.97 | 202 | -29.8% | -79.5% | 25.2% | LOSES_MONEY |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 1h | -13.2% | -50.6% | 30.1% | 0.97 | 299 | -20.4% | -69.2% | 7.2% | LOSES_MONEY,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 1h | -15.6% | -44.1% | 29.0% | 0.97 | 596 | -20.4% | -69.2% | 4.8% | LOSES_MONEY,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 1h | -23.5% | -62.1% | 32.8% | 0.93 | 344 | -20.4% | -69.2% | -3.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 1h | -23.3% | -53.5% | 24.1% | 0.79 | 112 | 53.1% | -53.8% | -76.4% | LOSES_MONEY,LOSES_TO_BH |
| TsMom_168_vol90 | ETHUSDT | 1h | -37.6% | -71.7% | 33.0% | 0.96 | 1066 | -20.4% | -69.2% | -17.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 15m | -36.0% | -55.2% | 34.1% | 0.86 | 411 | -29.8% | -79.4% | -6.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 15m | -35.8% | -52.6% | 33.4% | 0.90 | 389 | -29.8% | -79.4% | -6.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 1h | -44.2% | -63.5% | 27.8% | 0.61 | 79 | -29.8% | -78.7% | -14.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 1h | -44.0% | -61.7% | 31.8% | 0.84 | 308 | 53.1% | -53.8% | -97.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 1h | -37.2% | -50.7% | 32.9% | 0.86 | 362 | 53.1% | -53.8% | -90.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 1h | -58.7% | -73.9% | 32.4% | 0.76 | 367 | -29.8% | -78.7% | -28.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 1h | -68.3% | -85.5% | 32.2% | 0.90 | 583 | -20.4% | -69.2% | -47.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 1h | -67.8% | -81.6% | 30.8% | 0.86 | 1025 | 53.1% | -53.8% | -120.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 1h | -78.8% | -93.5% | 36.4% | 0.90 | 555 | -29.8% | -78.7% | -49.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 15m | -57.9% | -66.3% | 28.5% | 0.76 | 558 | 53.1% | -53.9% | -111.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 1h | -39.6% | -45.0% | 28.6% | 0.85 | 609 | 53.1% | -53.8% | -92.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 1h | -72.4% | -78.8% | 32.9% | 0.80 | 581 | 53.1% | -53.8% | -125.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 1h | -74.6% | -81.0% | 27.1% | 0.76 | 329 | -29.8% | -78.7% | -44.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 1h | -65.2% | -69.9% | 29.2% | 0.80 | 607 | -29.8% | -78.7% | -35.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 15m | -79.2% | -83.5% | 31.5% | 0.92 | 2309 | -20.4% | -69.3% | -58.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 5m | -80.6% | -84.9% | 29.0% | 0.71 | 999 | -29.8% | -79.5% | -50.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 15m | -49.9% | -52.3% | 28.6% | 0.62 | 224 | -20.4% | -69.3% | -29.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 15m | -85.5% | -89.2% | 32.2% | 0.81 | 1351 | -29.8% | -79.4% | -55.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 1h | -78.3% | -81.7% | 30.7% | 0.73 | 642 | -29.8% | -78.7% | -48.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 5m | -69.3% | -72.0% | 25.6% | 0.82 | 1263 | -20.4% | -69.5% | -48.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 15m | -84.2% | -87.3% | 27.4% | 0.77 | 1348 | 53.1% | -53.9% | -137.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 15m | -84.2% | -87.2% | 27.0% | 0.83 | 1254 | -20.4% | -69.3% | -63.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 1h | -84.9% | -87.9% | 48.7% | 0.85 | 1218 | -29.8% | -78.7% | -55.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 5m | -28.7% | -29.5% | 32.8% | 0.65 | 128 | -20.4% | -69.5% | -8.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 15m | -91.0% | -93.2% | 30.1% | 0.84 | 2353 | 53.1% | -53.9% | -144.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 5m | -77.4% | -79.2% | 25.7% | 0.76 | 1325 | 53.1% | -53.9% | -130.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 1h | -49.8% | -50.8% | 24.0% | 0.44 | 154 | 53.1% | -53.8% | -102.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 1h | -62.0% | -63.2% | 28.5% | 0.69 | 382 | -20.4% | -69.2% | -41.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 15m | -96.8% | -98.2% | 30.7% | 0.90 | 4032 | -29.8% | -79.4% | -67.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 15m | -91.8% | -93.0% | 34.3% | 0.88 | 2264 | -29.8% | -79.4% | -62.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 1h | -77.6% | -78.6% | 46.9% | 0.69 | 1034 | 53.1% | -53.8% | -130.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 1h | -80.7% | -81.5% | 49.8% | 0.78 | 1004 | -20.4% | -69.2% | -60.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 15m | -93.3% | -94.3% | 30.9% | 0.79 | 1497 | -29.8% | -79.4% | -63.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 15m | -89.8% | -90.4% | 30.4% | 0.80 | 1464 | -20.4% | -69.3% | -69.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 15m | -92.8% | -93.4% | 27.8% | 0.74 | 1554 | 53.1% | -53.9% | -145.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 15m | -95.8% | -96.2% | 23.5% | 0.64 | 2625 | -20.4% | -69.3% | -75.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 1h | -90.6% | -90.9% | 49.2% | 0.76 | 1254 | -20.4% | -69.2% | -70.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 15m | -96.7% | -97.0% | 23.0% | 0.57 | 2610 | 53.1% | -53.9% | -149.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 15m | -98.1% | -98.3% | 25.8% | 0.76 | 4164 | 53.1% | -53.9% | -151.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 1h | -76.8% | -76.9% | 48.0% | 0.82 | 989 | -29.8% | -78.7% | -47.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 15m | -98.7% | -98.9% | 28.0% | 0.81 | 4361 | -20.4% | -69.3% | -78.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 15m | -98.6% | -98.8% | 26.3% | 0.61 | 2639 | -29.8% | -79.4% | -68.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 15m | -98.7% | -98.8% | 46.6% | 0.75 | 3990 | -29.8% | -79.4% | -68.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 15m | -99.3% | -99.4% | 47.5% | 0.80 | 4912 | -29.8% | -79.4% | -69.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 5m | -99.5% | -99.6% | 25.8% | 0.70 | 3980 | -20.4% | -69.5% | -79.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 15m | -99.2% | -99.2% | 40.9% | 0.55 | 3993 | 53.1% | -53.9% | -152.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 15m | -99.7% | -99.7% | 42.0% | 0.60 | 4833 | 53.1% | -53.9% | -152.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 5m | -99.8% | -99.8% | 23.3% | 0.66 | 4152 | 53.1% | -53.9% | -152.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 5m | -99.9% | -99.9% | 28.5% | 0.69 | 4176 | -29.8% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 5m | -99.7% | -99.7% | 28.6% | 0.70 | 4479 | -20.4% | -69.5% | -79.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 15m | -99.7% | -99.7% | 47.1% | 0.71 | 4962 | -20.4% | -69.3% | -79.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 5m | -99.9% | -99.9% | 24.4% | 0.59 | 4771 | 53.1% | -53.9% | -153.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 15m | -98.9% | -98.9% | 46.8% | 0.67 | 4079 | -20.4% | -69.3% | -78.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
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
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 1h | -88.5% | -88.5% | 47.2% | 0.65 | 1240 | 53.1% | -53.8% | -141.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 5m | -100.0% | -100.0% | 30.8% | 0.36 | 11271 | 53.1% | -53.9% | -153.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |

## Made money but lost to buy-and-hold

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 15m | 8.2% | -9.6% | 41.1% | 1.20 | 73 | 53.1% | -53.9% | -44.9% | LOSES_TO_BH |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 5m | 0.4% | -6.5% | 45.5% | 1.02 | 33 | 53.1% | -53.9% | -52.7% | LOSES_TO_BH |

## Full ranking

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 1h | 74.9% | -29.9% | 32.6% | 1.36 | 92 | -20.4% | -69.2% | 95.3% | - |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 15m | 8.2% | -9.6% | 41.1% | 1.20 | 73 | 53.1% | -53.9% | -44.9% | LOSES_TO_BH |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 5m | 0.4% | -6.5% | 45.5% | 1.02 | 33 | 53.1% | -53.9% | -52.7% | LOSES_TO_BH |
| TsMom_168_vol90 | SOLUSDT | 1h | -2.8% | -69.0% | 34.9% | 1.00 | 1057 | -29.8% | -78.7% | 27.0% | LOSES_MONEY,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 15m | -8.1% | -53.1% | 32.4% | 0.98 | 475 | -20.4% | -69.3% | 12.3% | LOSES_MONEY |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 5m | -4.6% | -23.2% | 36.6% | 0.97 | 202 | -29.8% | -79.5% | 25.2% | LOSES_MONEY |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 1h | -13.2% | -50.6% | 30.1% | 0.97 | 299 | -20.4% | -69.2% | 7.2% | LOSES_MONEY,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 1h | -15.6% | -44.1% | 29.0% | 0.97 | 596 | -20.4% | -69.2% | 4.8% | LOSES_MONEY,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 1h | -23.5% | -62.1% | 32.8% | 0.93 | 344 | -20.4% | -69.2% | -3.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 1h | -23.3% | -53.5% | 24.1% | 0.79 | 112 | 53.1% | -53.8% | -76.4% | LOSES_MONEY,LOSES_TO_BH |
| TsMom_168_vol90 | ETHUSDT | 1h | -37.6% | -71.7% | 33.0% | 0.96 | 1066 | -20.4% | -69.2% | -17.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 15m | -36.0% | -55.2% | 34.1% | 0.86 | 411 | -29.8% | -79.4% | -6.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 15m | -35.8% | -52.6% | 33.4% | 0.90 | 389 | -29.8% | -79.4% | -6.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 1h | -44.2% | -63.5% | 27.8% | 0.61 | 79 | -29.8% | -78.7% | -14.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 1h | -44.0% | -61.7% | 31.8% | 0.84 | 308 | 53.1% | -53.8% | -97.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 1h | -37.2% | -50.7% | 32.9% | 0.86 | 362 | 53.1% | -53.8% | -90.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 1h | -58.7% | -73.9% | 32.4% | 0.76 | 367 | -29.8% | -78.7% | -28.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 1h | -68.3% | -85.5% | 32.2% | 0.90 | 583 | -20.4% | -69.2% | -47.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 1h | -67.8% | -81.6% | 30.8% | 0.86 | 1025 | 53.1% | -53.8% | -120.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 1h | -78.8% | -93.5% | 36.4% | 0.90 | 555 | -29.8% | -78.7% | -49.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 15m | -57.9% | -66.3% | 28.5% | 0.76 | 558 | 53.1% | -53.9% | -111.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 1h | -39.6% | -45.0% | 28.6% | 0.85 | 609 | 53.1% | -53.8% | -92.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 1h | -72.4% | -78.8% | 32.9% | 0.80 | 581 | 53.1% | -53.8% | -125.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 1h | -74.6% | -81.0% | 27.1% | 0.76 | 329 | -29.8% | -78.7% | -44.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 1h | -65.2% | -69.9% | 29.2% | 0.80 | 607 | -29.8% | -78.7% | -35.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 15m | -79.2% | -83.5% | 31.5% | 0.92 | 2309 | -20.4% | -69.3% | -58.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 5m | -80.6% | -84.9% | 29.0% | 0.71 | 999 | -29.8% | -79.5% | -50.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 15m | -49.9% | -52.3% | 28.6% | 0.62 | 224 | -20.4% | -69.3% | -29.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 15m | -85.5% | -89.2% | 32.2% | 0.81 | 1351 | -29.8% | -79.4% | -55.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 1h | -78.3% | -81.7% | 30.7% | 0.73 | 642 | -29.8% | -78.7% | -48.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 5m | -69.3% | -72.0% | 25.6% | 0.82 | 1263 | -20.4% | -69.5% | -48.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 15m | -84.2% | -87.3% | 27.4% | 0.77 | 1348 | 53.1% | -53.9% | -137.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 15m | -84.2% | -87.2% | 27.0% | 0.83 | 1254 | -20.4% | -69.3% | -63.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 1h | -84.9% | -87.9% | 48.7% | 0.85 | 1218 | -29.8% | -78.7% | -55.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 5m | -28.7% | -29.5% | 32.8% | 0.65 | 128 | -20.4% | -69.5% | -8.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 15m | -91.0% | -93.2% | 30.1% | 0.84 | 2353 | 53.1% | -53.9% | -144.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 5m | -77.4% | -79.2% | 25.7% | 0.76 | 1325 | 53.1% | -53.9% | -130.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 1h | -49.8% | -50.8% | 24.0% | 0.44 | 154 | 53.1% | -53.8% | -102.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 1h | -62.0% | -63.2% | 28.5% | 0.69 | 382 | -20.4% | -69.2% | -41.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 15m | -96.8% | -98.2% | 30.7% | 0.90 | 4032 | -29.8% | -79.4% | -67.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 15m | -91.8% | -93.0% | 34.3% | 0.88 | 2264 | -29.8% | -79.4% | -62.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 1h | -77.6% | -78.6% | 46.9% | 0.69 | 1034 | 53.1% | -53.8% | -130.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 1h | -80.7% | -81.5% | 49.8% | 0.78 | 1004 | -20.4% | -69.2% | -60.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 15m | -93.3% | -94.3% | 30.9% | 0.79 | 1497 | -29.8% | -79.4% | -63.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 15m | -89.8% | -90.4% | 30.4% | 0.80 | 1464 | -20.4% | -69.3% | -69.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 15m | -92.8% | -93.4% | 27.8% | 0.74 | 1554 | 53.1% | -53.9% | -145.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 15m | -95.8% | -96.2% | 23.5% | 0.64 | 2625 | -20.4% | -69.3% | -75.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 1h | -90.6% | -90.9% | 49.2% | 0.76 | 1254 | -20.4% | -69.2% | -70.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 15m | -96.7% | -97.0% | 23.0% | 0.57 | 2610 | 53.1% | -53.9% | -149.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 15m | -98.1% | -98.3% | 25.8% | 0.76 | 4164 | 53.1% | -53.9% | -151.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 1h | -76.8% | -76.9% | 48.0% | 0.82 | 989 | -29.8% | -78.7% | -47.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 15m | -98.7% | -98.9% | 28.0% | 0.81 | 4361 | -20.4% | -69.3% | -78.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 15m | -98.6% | -98.8% | 26.3% | 0.61 | 2639 | -29.8% | -79.4% | -68.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 15m | -98.7% | -98.8% | 46.6% | 0.75 | 3990 | -29.8% | -79.4% | -68.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 15m | -99.3% | -99.4% | 47.5% | 0.80 | 4912 | -29.8% | -79.4% | -69.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 5m | -99.5% | -99.6% | 25.8% | 0.70 | 3980 | -20.4% | -69.5% | -79.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 15m | -99.2% | -99.2% | 40.9% | 0.55 | 3993 | 53.1% | -53.9% | -152.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 15m | -99.7% | -99.7% | 42.0% | 0.60 | 4833 | 53.1% | -53.9% | -152.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 5m | -99.8% | -99.8% | 23.3% | 0.66 | 4152 | 53.1% | -53.9% | -152.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 5m | -99.9% | -99.9% | 28.5% | 0.69 | 4176 | -29.8% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 5m | -99.7% | -99.7% | 28.6% | 0.70 | 4479 | -20.4% | -69.5% | -79.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 15m | -99.7% | -99.7% | 47.1% | 0.71 | 4962 | -20.4% | -69.3% | -79.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 5m | -99.9% | -99.9% | 24.4% | 0.59 | 4771 | 53.1% | -53.9% | -153.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 15m | -98.9% | -98.9% | 46.8% | 0.67 | 4079 | -20.4% | -69.3% | -78.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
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
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 1h | -88.5% | -88.5% | 47.2% | 0.65 | 1240 | 53.1% | -53.8% | -141.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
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