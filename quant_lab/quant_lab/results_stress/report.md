> **Refresh 2026-11-17 STRESS: data 2024-01-01 -> 2026-11-16, costs 2x (8+4 bps)**

# Strategy research report

Costs: 8.0 bps fee/side + 4.0 bps slippage/fill, leverage 1.0x, applied to every run including stops and the final close. Signals at bar close, fills at next open. Ranked by `calmar`. Research only; no orders are placed.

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
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 1h | 56.9% | -31.1% | 30.4% | 1.28 | 92 | -20.5% | -69.2% | 77.4% | - |

## Lost money

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 15m | -0.2% | -11.9% | 39.7% | 1.00 | 73 | 52.9% | -53.9% | -53.1% | LOSES_MONEY,LOSES_TO_BH |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 5m | -3.3% | -7.6% | 39.4% | 0.84 | 33 | 52.9% | -53.9% | -56.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 1h | -32.4% | -58.0% | 23.2% | 0.71 | 112 | 52.9% | -53.8% | -85.3% | LOSES_MONEY,LOSES_TO_BH |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 1h | -38.0% | -57.8% | 28.4% | 0.91 | 299 | -20.5% | -69.2% | -17.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 5m | -25.3% | -34.9% | 35.1% | 0.81 | 202 | -29.9% | -79.5% | 4.6% | LOSES_MONEY,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 1h | -49.4% | -67.9% | 30.5% | 0.83 | 344 | -20.5% | -69.2% | -28.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 1h | -48.8% | -66.0% | 26.6% | 0.57 | 79 | -29.9% | -78.7% | -18.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 15m | -49.8% | -63.1% | 30.3% | 0.87 | 475 | -20.5% | -69.3% | -29.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 1h | -72.7% | -85.1% | 31.1% | 0.90 | 1057 | -29.9% | -78.7% | -42.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 1h | -64.1% | -73.6% | 29.9% | 0.74 | 308 | 52.9% | -53.8% | -117.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 15m | -61.5% | -68.7% | 33.3% | 0.72 | 411 | -29.9% | -79.4% | -31.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 1h | -82.7% | -91.6% | 29.3% | 0.88 | 1066 | -20.5% | -69.2% | -62.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 1h | -59.1% | -65.5% | 32.0% | 0.76 | 362 | 52.9% | -53.8% | -112.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 1h | -73.3% | -80.0% | 32.2% | 0.66 | 367 | -29.9% | -78.7% | -43.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 1h | -84.3% | -91.1% | 31.2% | 0.85 | 583 | -20.5% | -69.2% | -63.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 1h | -58.8% | -63.0% | 27.0% | 0.84 | 596 | -20.5% | -69.2% | -38.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 1h | -89.1% | -95.3% | 34.6% | 0.87 | 555 | -29.9% | -78.7% | -59.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 1h | -82.6% | -86.6% | 26.4% | 0.71 | 329 | -29.9% | -78.7% | -52.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 15m | -77.5% | -80.8% | 25.8% | 0.64 | 558 | 52.9% | -53.9% | -130.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 1h | -90.6% | -93.9% | 26.1% | 0.75 | 1025 | 52.9% | -53.8% | -143.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 1h | -86.3% | -88.4% | 30.6% | 0.72 | 581 | 52.9% | -53.8% | -139.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 15m | -59.5% | -60.9% | 32.1% | 0.81 | 389 | -29.9% | -79.4% | -29.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 1h | -70.7% | -72.3% | 26.1% | 0.68 | 609 | 52.9% | -53.8% | -123.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 15m | -61.3% | -62.4% | 26.8% | 0.53 | 224 | -20.5% | -69.3% | -40.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 1h | -89.9% | -91.5% | 27.9% | 0.63 | 642 | -29.9% | -78.7% | -60.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 5m | -94.1% | -95.4% | 26.3% | 0.58 | 999 | -29.9% | -79.5% | -64.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 1h | -82.8% | -83.7% | 28.3% | 0.69 | 607 | -29.9% | -78.7% | -52.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 1h | -58.1% | -58.6% | 22.1% | 0.36 | 154 | 52.9% | -53.8% | -111.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 1h | -76.2% | -76.9% | 27.2% | 0.59 | 382 | -20.5% | -69.2% | -55.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 15m | -96.3% | -96.9% | 25.9% | 0.72 | 1254 | -20.5% | -69.3% | -75.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 15m | -97.0% | -97.5% | 30.9% | 0.70 | 1351 | -29.9% | -79.4% | -67.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 15m | -96.9% | -97.5% | 24.7% | 0.63 | 1348 | 52.9% | -53.9% | -149.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 5m | -93.6% | -94.1% | 23.1% | 0.65 | 1263 | -20.5% | -69.5% | -73.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 1h | -96.6% | -97.1% | 46.0% | 0.75 | 1218 | -29.9% | -78.7% | -66.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 5m | -95.5% | -95.8% | 21.5% | 0.59 | 1325 | 52.9% | -53.9% | -148.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 15m | -98.7% | -98.9% | 28.7% | 0.77 | 2309 | -20.5% | -69.3% | -78.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 1h | -94.4% | -94.5% | 44.9% | 0.64 | 1004 | -20.5% | -69.2% | -73.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 15m | -98.9% | -99.0% | 28.8% | 0.69 | 1497 | -29.9% | -79.4% | -69.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 15m | -99.5% | -99.6% | 26.3% | 0.71 | 2353 | 52.9% | -53.9% | -152.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 1h | -93.3% | -93.4% | 41.0% | 0.51 | 1034 | 52.9% | -53.8% | -146.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 15m | -98.9% | -99.0% | 24.1% | 0.61 | 1554 | 52.9% | -53.9% | -151.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 15m | -98.2% | -98.3% | 27.7% | 0.67 | 1464 | -20.5% | -69.3% | -77.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 15m | -99.5% | -99.5% | 31.5% | 0.77 | 2264 | -29.9% | -79.4% | -69.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 1h | -98.0% | -98.0% | 44.6% | 0.63 | 1254 | -20.5% | -69.2% | -77.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 1h | -93.2% | -93.2% | 45.1% | 0.69 | 989 | -29.9% | -78.7% | -63.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 15m | -100.0% | -100.0% | 26.0% | 0.79 | 4032 | -29.9% | -79.4% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 15m | -99.8% | -99.8% | 20.2% | 0.44 | 2625 | -20.5% | -69.3% | -79.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 15m | -99.9% | -99.9% | 18.2% | 0.40 | 2610 | 52.9% | -53.9% | -152.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 15m | -99.9% | -99.9% | 23.8% | 0.46 | 2639 | -29.9% | -79.4% | -70.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 15m | -100.0% | -100.0% | 20.9% | 0.57 | 4164 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 15m | -100.0% | -100.0% | 22.9% | 0.63 | 4361 | -20.5% | -69.3% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 15m | -100.0% | -100.0% | 40.3% | 0.54 | 3990 | -29.9% | -79.4% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 5m | -100.0% | -100.0% | 22.3% | 0.52 | 3980 | -20.5% | -69.5% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 15m | -100.0% | -100.0% | 41.2% | 0.59 | 4912 | -29.9% | -79.4% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 5m | -100.0% | -100.0% | 25.2% | 0.58 | 4176 | -29.9% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 5m | -100.0% | -100.0% | 18.6% | 0.46 | 4152 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 15m | -100.0% | -100.0% | 29.5% | 0.31 | 3993 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 15m | -100.0% | -100.0% | 31.4% | 0.37 | 4833 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 15m | -100.0% | -100.0% | 36.7% | 0.39 | 4079 | -20.5% | -69.3% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 5m | -100.0% | -100.0% | 18.7% | 0.41 | 4771 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 5m | -100.0% | -100.0% | 23.9% | 0.52 | 4479 | -20.5% | -69.5% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 15m | -100.0% | -100.0% | 37.9% | 0.45 | 4962 | -20.5% | -69.3% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 5m | -100.0% | -100.0% | 25.6% | 0.59 | 4592 | -29.9% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 5m | -100.0% | -100.0% | 24.7% | 0.51 | 7198 | -20.5% | -69.5% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 5m | -100.0% | -100.0% | 27.0% | 0.67 | 7030 | -29.9% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 5m | -100.0% | -100.0% | 21.2% | 0.47 | 7244 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 5m | -100.0% | -100.0% | 16.4% | 0.31 | 7848 | -20.5% | -69.5% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 5m | -100.0% | -100.0% | 19.0% | 0.44 | 7988 | -29.9% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 5m | -100.0% | -100.0% | 13.0% | 0.29 | 7907 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 5m | -100.0% | -100.0% | 29.8% | 0.39 | 11702 | -29.9% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 5m | -100.0% | -100.0% | 20.4% | 0.55 | 12428 | -29.9% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 5m | -100.0% | -100.0% | 23.9% | 0.13 | 11554 | -20.5% | -69.5% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 5m | -100.0% | -100.0% | 17.5% | 0.35 | 13011 | -20.5% | -69.5% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 5m | -100.0% | -100.0% | 13.9% | 0.25 | 13095 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 1h | -97.3% | -97.3% | 41.5% | 0.49 | 1240 | 52.9% | -53.8% | -150.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 5m | -100.0% | -100.0% | 15.4% | 0.13 | 11271 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 5m | -100.0% | -100.0% | 26.5% | 0.16 | 14356 | -20.5% | -69.5% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 5m | -38.9% | -38.9% | 31.2% | 0.53 | 128 | -20.5% | -69.5% | -18.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 5m | -100.0% | -100.0% | 31.5% | 0.41 | 14427 | -29.9% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 5m | -100.0% | -100.0% | 18.3% | 0.19 | 14122 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |

## Made money but lost to buy-and-hold

None.

## Full ranking

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 1h | 56.9% | -31.1% | 30.4% | 1.28 | 92 | -20.5% | -69.2% | 77.4% | - |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 15m | -0.2% | -11.9% | 39.7% | 1.00 | 73 | 52.9% | -53.9% | -53.1% | LOSES_MONEY,LOSES_TO_BH |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 5m | -3.3% | -7.6% | 39.4% | 0.84 | 33 | 52.9% | -53.9% | -56.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 1h | -32.4% | -58.0% | 23.2% | 0.71 | 112 | 52.9% | -53.8% | -85.3% | LOSES_MONEY,LOSES_TO_BH |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 1h | -38.0% | -57.8% | 28.4% | 0.91 | 299 | -20.5% | -69.2% | -17.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 5m | -25.3% | -34.9% | 35.1% | 0.81 | 202 | -29.9% | -79.5% | 4.6% | LOSES_MONEY,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 1h | -49.4% | -67.9% | 30.5% | 0.83 | 344 | -20.5% | -69.2% | -28.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 1h | -48.8% | -66.0% | 26.6% | 0.57 | 79 | -29.9% | -78.7% | -18.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 15m | -49.8% | -63.1% | 30.3% | 0.87 | 475 | -20.5% | -69.3% | -29.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 1h | -72.7% | -85.1% | 31.1% | 0.90 | 1057 | -29.9% | -78.7% | -42.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 1h | -64.1% | -73.6% | 29.9% | 0.74 | 308 | 52.9% | -53.8% | -117.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 15m | -61.5% | -68.7% | 33.3% | 0.72 | 411 | -29.9% | -79.4% | -31.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 1h | -82.7% | -91.6% | 29.3% | 0.88 | 1066 | -20.5% | -69.2% | -62.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 1h | -59.1% | -65.5% | 32.0% | 0.76 | 362 | 52.9% | -53.8% | -112.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 1h | -73.3% | -80.0% | 32.2% | 0.66 | 367 | -29.9% | -78.7% | -43.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 1h | -84.3% | -91.1% | 31.2% | 0.85 | 583 | -20.5% | -69.2% | -63.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 1h | -58.8% | -63.0% | 27.0% | 0.84 | 596 | -20.5% | -69.2% | -38.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 1h | -89.1% | -95.3% | 34.6% | 0.87 | 555 | -29.9% | -78.7% | -59.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 1h | -82.6% | -86.6% | 26.4% | 0.71 | 329 | -29.9% | -78.7% | -52.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 15m | -77.5% | -80.8% | 25.8% | 0.64 | 558 | 52.9% | -53.9% | -130.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 1h | -90.6% | -93.9% | 26.1% | 0.75 | 1025 | 52.9% | -53.8% | -143.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 1h | -86.3% | -88.4% | 30.6% | 0.72 | 581 | 52.9% | -53.8% | -139.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 15m | -59.5% | -60.9% | 32.1% | 0.81 | 389 | -29.9% | -79.4% | -29.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 1h | -70.7% | -72.3% | 26.1% | 0.68 | 609 | 52.9% | -53.8% | -123.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 15m | -61.3% | -62.4% | 26.8% | 0.53 | 224 | -20.5% | -69.3% | -40.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 1h | -89.9% | -91.5% | 27.9% | 0.63 | 642 | -29.9% | -78.7% | -60.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 5m | -94.1% | -95.4% | 26.3% | 0.58 | 999 | -29.9% | -79.5% | -64.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 1h | -82.8% | -83.7% | 28.3% | 0.69 | 607 | -29.9% | -78.7% | -52.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 1h | -58.1% | -58.6% | 22.1% | 0.36 | 154 | 52.9% | -53.8% | -111.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 1h | -76.2% | -76.9% | 27.2% | 0.59 | 382 | -20.5% | -69.2% | -55.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 15m | -96.3% | -96.9% | 25.9% | 0.72 | 1254 | -20.5% | -69.3% | -75.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 15m | -97.0% | -97.5% | 30.9% | 0.70 | 1351 | -29.9% | -79.4% | -67.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 15m | -96.9% | -97.5% | 24.7% | 0.63 | 1348 | 52.9% | -53.9% | -149.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 5m | -93.6% | -94.1% | 23.1% | 0.65 | 1263 | -20.5% | -69.5% | -73.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 1h | -96.6% | -97.1% | 46.0% | 0.75 | 1218 | -29.9% | -78.7% | -66.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 5m | -95.5% | -95.8% | 21.5% | 0.59 | 1325 | 52.9% | -53.9% | -148.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 15m | -98.7% | -98.9% | 28.7% | 0.77 | 2309 | -20.5% | -69.3% | -78.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 1h | -94.4% | -94.5% | 44.9% | 0.64 | 1004 | -20.5% | -69.2% | -73.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 15m | -98.9% | -99.0% | 28.8% | 0.69 | 1497 | -29.9% | -79.4% | -69.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 15m | -99.5% | -99.6% | 26.3% | 0.71 | 2353 | 52.9% | -53.9% | -152.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 1h | -93.3% | -93.4% | 41.0% | 0.51 | 1034 | 52.9% | -53.8% | -146.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 15m | -98.9% | -99.0% | 24.1% | 0.61 | 1554 | 52.9% | -53.9% | -151.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 15m | -98.2% | -98.3% | 27.7% | 0.67 | 1464 | -20.5% | -69.3% | -77.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 15m | -99.5% | -99.5% | 31.5% | 0.77 | 2264 | -29.9% | -79.4% | -69.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 1h | -98.0% | -98.0% | 44.6% | 0.63 | 1254 | -20.5% | -69.2% | -77.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 1h | -93.2% | -93.2% | 45.1% | 0.69 | 989 | -29.9% | -78.7% | -63.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 15m | -100.0% | -100.0% | 26.0% | 0.79 | 4032 | -29.9% | -79.4% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 15m | -99.8% | -99.8% | 20.2% | 0.44 | 2625 | -20.5% | -69.3% | -79.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 15m | -99.9% | -99.9% | 18.2% | 0.40 | 2610 | 52.9% | -53.9% | -152.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 15m | -99.9% | -99.9% | 23.8% | 0.46 | 2639 | -29.9% | -79.4% | -70.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 15m | -100.0% | -100.0% | 20.9% | 0.57 | 4164 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 15m | -100.0% | -100.0% | 22.9% | 0.63 | 4361 | -20.5% | -69.3% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 15m | -100.0% | -100.0% | 40.3% | 0.54 | 3990 | -29.9% | -79.4% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 5m | -100.0% | -100.0% | 22.3% | 0.52 | 3980 | -20.5% | -69.5% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 15m | -100.0% | -100.0% | 41.2% | 0.59 | 4912 | -29.9% | -79.4% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 5m | -100.0% | -100.0% | 25.2% | 0.58 | 4176 | -29.9% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 5m | -100.0% | -100.0% | 18.6% | 0.46 | 4152 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 15m | -100.0% | -100.0% | 29.5% | 0.31 | 3993 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 15m | -100.0% | -100.0% | 31.4% | 0.37 | 4833 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 15m | -100.0% | -100.0% | 36.7% | 0.39 | 4079 | -20.5% | -69.3% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 5m | -100.0% | -100.0% | 18.7% | 0.41 | 4771 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 5m | -100.0% | -100.0% | 23.9% | 0.52 | 4479 | -20.5% | -69.5% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 15m | -100.0% | -100.0% | 37.9% | 0.45 | 4962 | -20.5% | -69.3% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 5m | -100.0% | -100.0% | 25.6% | 0.59 | 4592 | -29.9% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 5m | -100.0% | -100.0% | 24.7% | 0.51 | 7198 | -20.5% | -69.5% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 5m | -100.0% | -100.0% | 27.0% | 0.67 | 7030 | -29.9% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 5m | -100.0% | -100.0% | 21.2% | 0.47 | 7244 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 5m | -100.0% | -100.0% | 16.4% | 0.31 | 7848 | -20.5% | -69.5% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 5m | -100.0% | -100.0% | 19.0% | 0.44 | 7988 | -29.9% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 5m | -100.0% | -100.0% | 13.0% | 0.29 | 7907 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 5m | -100.0% | -100.0% | 29.8% | 0.39 | 11702 | -29.9% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 5m | -100.0% | -100.0% | 20.4% | 0.55 | 12428 | -29.9% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 5m | -100.0% | -100.0% | 23.9% | 0.13 | 11554 | -20.5% | -69.5% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 5m | -100.0% | -100.0% | 17.5% | 0.35 | 13011 | -20.5% | -69.5% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 5m | -100.0% | -100.0% | 13.9% | 0.25 | 13095 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 1h | -97.3% | -97.3% | 41.5% | 0.49 | 1240 | 52.9% | -53.8% | -150.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 5m | -100.0% | -100.0% | 15.4% | 0.13 | 11271 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 5m | -100.0% | -100.0% | 26.5% | 0.16 | 14356 | -20.5% | -69.5% | -79.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 5m | -38.9% | -38.9% | 31.2% | 0.53 | 128 | -20.5% | -69.5% | -18.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 5m | -100.0% | -100.0% | 31.5% | 0.41 | 14427 | -29.9% | -79.5% | -70.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 5m | -100.0% | -100.0% | 18.3% | 0.19 | 14122 | 52.9% | -53.9% | -152.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |

## WHY THIS COULD STOP WORKING

Generic risks that apply to anything in this report (strategy-specific reasons are added once real strategies and data are run):

- Regime change: a trend follower dies in chop and a mean reverter dies in a trend.
- One lucky period: check the three-slice returns and trade count before trusting a number.
- Costs are modelled, not measured: real slippage in thin books and on stops is worse.
- Bar data hides intrabar order: when a bar touches both stop and target, the true order is unknown.
- Funding, liquidations and exchange outages are not modelled unless a funding column was supplied.
- Selection bias: the more strategies tried, the more likely the best one is luck.
- Crowding: an edge others find gets arbitraged away.