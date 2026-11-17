> **ACTUALIZACION 2026-11-08: BTC/ETH/SOL perps 1h + BTC 15m, 2024-01 a 2026-10 (34 meses), datos reales con funding**

# Strategy research report

Costs: 4.0 bps fee/side + 2.0 bps slippage/fill, leverage 1.0x, applied to every run including stops and the final close. Signals at bar close, fills at next open. Ranked by `calmar`. Research only; no orders are placed.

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
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 1h | 81.0% | -27.5% | 33.3% | 1.40 | 90 | -1.4% | -69.2% | 82.4% | - |

## Lost money

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 5m | -4.3% | -23.2% | 36.5% | 0.97 | 200 | 15.9% | -79.5% | -20.2% | LOSES_MONEY,LOSES_TO_BH |
| TsMom_168_vol90 | SOLUSDT | 1h | -20.6% | -69.0% | 34.5% | 0.98 | 1046 | -6.3% | -78.7% | -14.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 1h | -19.6% | -50.6% | 29.4% | 0.96 | 296 | -1.4% | -69.2% | -18.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 1h | -24.5% | -62.1% | 32.9% | 0.92 | 340 | -1.4% | -69.2% | -23.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 1h | -22.2% | -53.5% | 24.5% | 0.80 | 110 | 83.0% | -53.8% | -105.2% | LOSES_MONEY,LOSES_TO_BH |
| MomTrend_12_26_50_3 | ETHUSDT | 1h | -19.5% | -43.3% | 28.5% | 0.96 | 585 | -1.4% | -69.2% | -18.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 15m | -23.5% | -41.9% | 34.3% | 0.93 | 370 | 15.9% | -79.4% | -39.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 1h | -42.0% | -71.7% | 33.0% | 0.96 | 1041 | -1.4% | -69.2% | -40.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 1h | -41.5% | -63.5% | 28.6% | 0.62 | 77 | -6.3% | -78.7% | -35.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 15m | -39.1% | -55.2% | 33.6% | 0.84 | 402 | 15.9% | -79.4% | -55.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 1h | -39.1% | -50.7% | 32.5% | 0.86 | 360 | 83.0% | -53.8% | -122.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 1h | -47.9% | -61.7% | 31.7% | 0.83 | 303 | 83.0% | -53.8% | -130.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 1h | -57.4% | -73.9% | 32.8% | 0.76 | 363 | -6.3% | -78.7% | -51.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 1h | -73.3% | -85.5% | 32.0% | 0.89 | 575 | -1.4% | -69.2% | -71.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 15m | -58.0% | -66.3% | 28.4% | 0.76 | 549 | 83.0% | -53.9% | -141.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 1h | -71.6% | -81.5% | 30.5% | 0.85 | 1014 | 83.0% | -53.8% | -154.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 1h | -82.8% | -93.5% | 36.1% | 0.90 | 548 | -6.3% | -78.7% | -76.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 1h | -41.3% | -45.0% | 28.5% | 0.84 | 600 | 83.0% | -53.8% | -124.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 15m | -83.4% | -89.2% | 32.2% | 0.81 | 1292 | 15.9% | -79.4% | -99.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 1h | -76.2% | -81.0% | 27.0% | 0.76 | 326 | -6.3% | -78.7% | -69.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 1h | -74.6% | -78.8% | 33.0% | 0.79 | 572 | 83.0% | -53.8% | -157.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 1h | -66.2% | -69.9% | 28.9% | 0.79 | 599 | -6.3% | -78.7% | -59.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 15m | -47.4% | -50.0% | 28.6% | 0.63 | 217 | 17.4% | -69.3% | -64.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 5m | -78.3% | -82.3% | 29.4% | 0.71 | 943 | 15.9% | -79.5% | -94.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 5m | -66.3% | -69.0% | 25.6% | 0.83 | 1202 | 17.4% | -69.5% | -83.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 1h | -83.9% | -86.8% | 48.7% | 0.85 | 1198 | -6.3% | -78.7% | -77.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 15m | -83.5% | -86.2% | 26.7% | 0.83 | 1204 | 17.4% | -69.3% | -100.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 15m | -90.5% | -93.4% | 31.4% | 0.80 | 1434 | 15.9% | -79.4% | -106.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 1h | -60.6% | -62.5% | 28.6% | 0.70 | 374 | -1.4% | -69.2% | -59.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 5m | -75.1% | -77.3% | 25.5% | 0.76 | 1269 | 97.3% | -53.9% | -172.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 1h | -78.0% | -80.3% | 30.7% | 0.73 | 625 | -6.3% | -78.7% | -71.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 5m | -27.5% | -28.2% | 32.8% | 0.66 | 125 | 17.4% | -69.5% | -44.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 15m | -88.9% | -91.3% | 34.6% | 0.88 | 2157 | 15.9% | -79.4% | -104.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 1h | -76.0% | -77.9% | 47.2% | 0.69 | 1022 | 83.0% | -53.8% | -159.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 15m | -79.6% | -81.4% | 31.3% | 0.92 | 2206 | 17.4% | -69.3% | -97.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 1h | -48.1% | -49.2% | 24.5% | 0.45 | 151 | 83.0% | -53.8% | -131.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 15m | -85.5% | -87.2% | 27.3% | 0.76 | 1330 | 83.0% | -53.9% | -168.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 1h | -79.5% | -81.1% | 50.1% | 0.78 | 991 | -1.4% | -69.2% | -78.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 1h | -74.0% | -74.9% | 48.3% | 0.82 | 972 | -6.3% | -78.7% | -67.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 15m | -97.2% | -98.1% | 30.6% | 0.90 | 3873 | 15.9% | -79.4% | -113.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 15m | -92.0% | -92.8% | 30.1% | 0.84 | 2323 | 83.0% | -53.9% | -175.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 15m | -88.4% | -89.0% | 30.4% | 0.80 | 1406 | 17.4% | -69.3% | -105.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 1h | -86.8% | -87.4% | 47.6% | 0.65 | 1222 | 83.0% | -53.8% | -169.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 1h | -89.5% | -90.1% | 49.4% | 0.76 | 1232 | -1.4% | -69.2% | -88.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 15m | -91.9% | -92.5% | 28.0% | 0.74 | 1531 | 83.0% | -53.9% | -174.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 15m | -96.5% | -96.7% | 22.9% | 0.57 | 2557 | 83.0% | -53.9% | -179.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 15m | -95.8% | -95.9% | 23.4% | 0.64 | 2517 | 17.4% | -69.3% | -113.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 5m | -99.4% | -99.5% | 26.0% | 0.70 | 3803 | 17.4% | -69.5% | -116.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 15m | -98.7% | -98.7% | 28.0% | 0.81 | 4192 | 17.4% | -69.3% | -116.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 15m | -98.2% | -98.3% | 25.7% | 0.76 | 4123 | 83.0% | -53.9% | -181.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 15m | -98.5% | -98.5% | 26.2% | 0.61 | 2531 | 15.9% | -79.4% | -114.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 15m | -98.4% | -98.4% | 46.6% | 0.75 | 3813 | 15.9% | -79.4% | -114.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 5m | -99.5% | -99.5% | 29.0% | 0.70 | 4275 | 17.4% | -69.5% | -116.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 5m | -99.7% | -99.7% | 23.4% | 0.66 | 3965 | 97.3% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 5m | -99.9% | -99.9% | 28.6% | 0.69 | 3991 | 15.9% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 15m | -99.2% | -99.2% | 47.6% | 0.80 | 4698 | 15.9% | -79.4% | -115.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 15m | -98.6% | -98.6% | 46.8% | 0.67 | 3901 | 17.4% | -69.3% | -116.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 15m | -99.1% | -99.1% | 40.9% | 0.55 | 3926 | 83.0% | -53.9% | -182.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 5m | -99.8% | -99.8% | 24.6% | 0.59 | 4561 | 97.3% | -53.9% | -197.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 15m | -99.6% | -99.6% | 47.3% | 0.71 | 4739 | 17.4% | -69.3% | -117.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 5m | -99.9% | -99.9% | 29.7% | 0.71 | 4397 | 15.9% | -79.5% | -115.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 15m | -99.6% | -99.6% | 42.1% | 0.60 | 4748 | 83.0% | -53.9% | -182.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 5m | -99.9% | -99.9% | 28.8% | 0.73 | 6872 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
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

## Made money but lost to buy-and-hold

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 15m | 9.4% | -9.6% | 41.7% | 1.23 | 72 | 83.0% | -53.9% | -73.6% | LOSES_TO_BH |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 5m | 0.4% | -6.5% | 45.5% | 1.02 | 33 | 97.3% | -53.9% | -96.9% | LOSES_TO_BH |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 15m | 2.0% | -51.2% | 33.3% | 1.00 | 448 | 17.4% | -69.3% | -15.4% | LOSES_TO_BH |

## Full ranking

| Strategy | Asset | TF | Return | MaxDD | Win% | PF | Trades | B&H Ret | B&H DD | vs B&H | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 1h | 81.0% | -27.5% | 33.3% | 1.40 | 90 | -1.4% | -69.2% | 82.4% | - |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 15m | 9.4% | -9.6% | 41.7% | 1.23 | 72 | 83.0% | -53.9% | -73.6% | LOSES_TO_BH |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 5m | 0.4% | -6.5% | 45.5% | 1.02 | 33 | 97.3% | -53.9% | -96.9% | LOSES_TO_BH |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 15m | 2.0% | -51.2% | 33.3% | 1.00 | 448 | 17.4% | -69.3% | -15.4% | LOSES_TO_BH |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 5m | -4.3% | -23.2% | 36.5% | 0.97 | 200 | 15.9% | -79.5% | -20.2% | LOSES_MONEY,LOSES_TO_BH |
| TsMom_168_vol90 | SOLUSDT | 1h | -20.6% | -69.0% | 34.5% | 0.98 | 1046 | -6.3% | -78.7% | -14.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 1h | -19.6% | -50.6% | 29.4% | 0.96 | 296 | -1.4% | -69.2% | -18.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 1h | -24.5% | -62.1% | 32.9% | 0.92 | 340 | -1.4% | -69.2% | -23.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 1h | -22.2% | -53.5% | 24.5% | 0.80 | 110 | 83.0% | -53.8% | -105.2% | LOSES_MONEY,LOSES_TO_BH |
| MomTrend_12_26_50_3 | ETHUSDT | 1h | -19.5% | -43.3% | 28.5% | 0.96 | 585 | -1.4% | -69.2% | -18.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 15m | -23.5% | -41.9% | 34.3% | 0.93 | 370 | 15.9% | -79.4% | -39.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 1h | -42.0% | -71.7% | 33.0% | 0.96 | 1041 | -1.4% | -69.2% | -40.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 1h | -41.5% | -63.5% | 28.6% | 0.62 | 77 | -6.3% | -78.7% | -35.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 15m | -39.1% | -55.2% | 33.6% | 0.84 | 402 | 15.9% | -79.4% | -55.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 1h | -39.1% | -50.7% | 32.5% | 0.86 | 360 | 83.0% | -53.8% | -122.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 1h | -47.9% | -61.7% | 31.7% | 0.83 | 303 | 83.0% | -53.8% | -130.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 1h | -57.4% | -73.9% | 32.8% | 0.76 | 363 | -6.3% | -78.7% | -51.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 1h | -73.3% | -85.5% | 32.0% | 0.89 | 575 | -1.4% | -69.2% | -71.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 15m | -58.0% | -66.3% | 28.4% | 0.76 | 549 | 83.0% | -53.9% | -141.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 1h | -71.6% | -81.5% | 30.5% | 0.85 | 1014 | 83.0% | -53.8% | -154.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 1h | -82.8% | -93.5% | 36.1% | 0.90 | 548 | -6.3% | -78.7% | -76.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 1h | -41.3% | -45.0% | 28.5% | 0.84 | 600 | 83.0% | -53.8% | -124.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 15m | -83.4% | -89.2% | 32.2% | 0.81 | 1292 | 15.9% | -79.4% | -99.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 1h | -76.2% | -81.0% | 27.0% | 0.76 | 326 | -6.3% | -78.7% | -69.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 1h | -74.6% | -78.8% | 33.0% | 0.79 | 572 | 83.0% | -53.8% | -157.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | SOLUSDT | 1h | -66.2% | -69.9% | 28.9% | 0.79 | 599 | -6.3% | -78.7% | -59.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 15m | -47.4% | -50.0% | 28.6% | 0.63 | 217 | 17.4% | -69.3% | -64.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | SOLUSDT | 5m | -78.3% | -82.3% | 29.4% | 0.71 | 943 | 15.9% | -79.5% | -94.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | ETHUSDT | 5m | -66.3% | -69.0% | 25.6% | 0.83 | 1202 | 17.4% | -69.5% | -83.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 1h | -83.9% | -86.8% | 48.7% | 0.85 | 1198 | -6.3% | -78.7% | -77.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 15m | -83.5% | -86.2% | 26.7% | 0.83 | 1204 | 17.4% | -69.3% | -100.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 15m | -90.5% | -93.4% | 31.4% | 0.80 | 1434 | 15.9% | -79.4% | -106.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 1h | -60.6% | -62.5% | 28.6% | 0.70 | 374 | -1.4% | -69.2% | -59.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Breakout_ATR_55_20_14x2.0_vol1.5 | BTCUSDT | 5m | -75.1% | -77.3% | 25.5% | 0.76 | 1269 | 97.3% | -53.9% | -172.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 1h | -78.0% | -80.3% | 30.7% | 0.73 | 625 | -6.3% | -78.7% | -71.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | ETHUSDT | 5m | -27.5% | -28.2% | 32.8% | 0.66 | 125 | 17.4% | -69.5% | -44.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | SOLUSDT | 15m | -88.9% | -91.3% | 34.6% | 0.88 | 2157 | 15.9% | -79.4% | -104.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 1h | -76.0% | -77.9% | 47.2% | 0.69 | 1022 | 83.0% | -53.8% | -159.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 15m | -79.6% | -81.4% | 31.3% | 0.92 | 2206 | 17.4% | -69.3% | -97.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| ShortMR_8_21_0.03_0.01 | BTCUSDT | 1h | -48.1% | -49.2% | 24.5% | 0.45 | 151 | 83.0% | -53.8% | -131.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 15m | -85.5% | -87.2% | 27.3% | 0.76 | 1330 | 83.0% | -53.9% | -168.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 1h | -79.5% | -81.1% | 50.1% | 0.78 | 991 | -1.4% | -69.2% | -78.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 1h | -74.0% | -74.9% | 48.3% | 0.82 | 972 | -6.3% | -78.7% | -67.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | SOLUSDT | 15m | -97.2% | -98.1% | 30.6% | 0.90 | 3873 | 15.9% | -79.4% | -113.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | BTCUSDT | 15m | -92.0% | -92.8% | 30.1% | 0.84 | 2323 | 83.0% | -53.9% | -175.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 15m | -88.4% | -89.0% | 30.4% | 0.80 | 1406 | 17.4% | -69.3% | -105.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 1h | -86.8% | -87.4% | 47.6% | 0.65 | 1222 | 83.0% | -53.8% | -169.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 1h | -89.5% | -90.1% | 49.4% | 0.76 | 1232 | -1.4% | -69.2% | -88.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 15m | -91.9% | -92.5% | 28.0% | 0.74 | 1531 | 83.0% | -53.9% | -174.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | BTCUSDT | 15m | -96.5% | -96.7% | 22.9% | 0.57 | 2557 | 83.0% | -53.9% | -179.5% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | ETHUSDT | 15m | -95.8% | -95.9% | 23.4% | 0.64 | 2517 | 17.4% | -69.3% | -113.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | ETHUSDT | 5m | -99.4% | -99.5% | 26.0% | 0.70 | 3803 | 17.4% | -69.5% | -116.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | ETHUSDT | 15m | -98.7% | -98.7% | 28.0% | 0.81 | 4192 | 17.4% | -69.3% | -116.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| TsMom_168_vol90 | BTCUSDT | 15m | -98.2% | -98.3% | 25.7% | 0.76 | 4123 | 83.0% | -53.9% | -181.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MomTrend_12_26_50_3 | SOLUSDT | 15m | -98.5% | -98.5% | 26.2% | 0.61 | 2531 | 15.9% | -79.4% | -114.3% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | SOLUSDT | 15m | -98.4% | -98.4% | 46.6% | 0.75 | 3813 | 15.9% | -79.4% | -114.2% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | ETHUSDT | 5m | -99.5% | -99.5% | 29.0% | 0.70 | 4275 | 17.4% | -69.5% | -116.9% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | BTCUSDT | 5m | -99.7% | -99.7% | 23.4% | 0.66 | 3965 | 97.3% | -53.9% | -197.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| DonchianATR_55_20_14x3.0 | SOLUSDT | 5m | -99.9% | -99.9% | 28.6% | 0.69 | 3991 | 15.9% | -79.5% | -115.7% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | SOLUSDT | 15m | -99.2% | -99.2% | 47.6% | 0.80 | 4698 | 15.9% | -79.4% | -115.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | ETHUSDT | 15m | -98.6% | -98.6% | 46.8% | 0.67 | 3901 | 17.4% | -69.3% | -116.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| VolAdapt_20_2.0_720_80 | BTCUSDT | 15m | -99.1% | -99.1% | 40.9% | 0.55 | 3926 | 83.0% | -53.9% | -182.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | BTCUSDT | 5m | -99.8% | -99.8% | 24.6% | 0.59 | 4561 | 97.3% | -53.9% | -197.1% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | ETHUSDT | 15m | -99.6% | -99.6% | 47.3% | 0.71 | 4739 | 17.4% | -69.3% | -117.0% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| Donchian_20_10 | SOLUSDT | 5m | -99.9% | -99.9% | 29.7% | 0.71 | 4397 | 15.9% | -79.5% | -115.8% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| MeanRevert_BB_20_2.0_5 | BTCUSDT | 15m | -99.6% | -99.6% | 42.1% | 0.60 | 4748 | 83.0% | -53.9% | -182.6% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
| SMA_cross_20_50 | ETHUSDT | 5m | -99.9% | -99.9% | 28.8% | 0.73 | 6872 | 17.4% | -69.5% | -117.4% | LOSES_MONEY,LOSES_TO_BH,ONE_PERIOD |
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

## WHY THIS COULD STOP WORKING

Generic risks that apply to anything in this report (strategy-specific reasons are added once real strategies and data are run):

- Regime change: a trend follower dies in chop and a mean reverter dies in a trend.
- One lucky period: check the three-slice returns and trade count before trusting a number.
- Costs are modelled, not measured: real slippage in thin books and on stops is worse.
- Bar data hides intrabar order: when a bar touches both stop and target, the true order is unknown.
- Funding, liquidations and exchange outages are not modelled unless a funding column was supplied.
- Selection bias: the more strategies tried, the more likely the best one is luck.
- Crowding: an edge others find gets arbitraged away.