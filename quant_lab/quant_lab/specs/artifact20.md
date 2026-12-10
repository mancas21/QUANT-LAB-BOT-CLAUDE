# SPEC: artifact20   (file: strategies/artifact20.py)

## Source
- Origin: Claude artifact "20-Strategy Backtest — Synthetic SOL/USDC"
  (https://claude.ai/code/artifact/05d8103d-9955-4bc0-816f-08e754ea5d7e), 2026-12-10
- Author / version: artifact screen, ported to quant_lab verbatim rules
- Original type: [x] complete strategy set (20 rule sets, full entry/exit/stop/sizing specs published)
- Faithfulness: [x] adapted (engine constraints below — every change listed)

## What the artifact is (and is not)
A methodology demo on a **seeded synthetic** SOL/USDC 1h tape (4320 bars,
2026-03-30 → 2026-09-25, B&H −41.8%), regime-switching random walk with vol
clustering. Its rankings (only STRAT-20 and STRAT-14 positive-Sharpe with trades)
are properties of that synthetic tape. This port tests the identical rule sets
on **real Binance data** inside the lab engine; artifact numbers are never
compared directly.

## Market
- Asset(s) tested: BTC/ETH/SOL + XRP/HYPE/SUI/XAU(XAUT)/SPCX/NVDA/ARB/JUP/PEPE (1h files in data/)
- Timeframe(s) tested: 1h (artifact's frame; 15m/5m available in data/ for BTC/ETH/SOL)
- Long only / long+short: long only (per artifact methodology)
- Data needed: OHLCV (+ volume for STRAT-14/17/19)

## The 20 rule sets (as specified in the artifact)
| ID | Name | Entry | Exit |
|---|---|---|---|
| 01 | EMA 9/21 + EMA200 filter | EMA9×↑EMA21 while Close>EMA200 | EMA9×↓EMA21 |
| 02 | Supertrend (10,3) | flip bullish | flip bearish |
| 03 | Donchian (20) | Close > prior 20 high | Close < prior 10 low |
| 04 | ADX(14)>25 + DI cross | +DI×↑−DI while ADX>25 | −DI×↑+DI or ADX<20 |
| 05 | Parabolic SAR (0.02/0.2) | SAR flips below price | flips above |
| 06 | RSI(14) MR | RSI<30 | RSI>70 |
| 07 | Bollinger %B (20,2) | Close < lower band | Close > midline |
| 08 | Z-Score (20,±2σ) | z<−2 | z>0 |
| 09 | Stochastic (14,3,3) | %K×↑%D both<20 | %K×↓%D both>80 |
| 10 | Williams %R (14) | crosses back above −80 | rises above −20 |
| 11 | Keltner Fade (20,1.5) | Close < lower KC | Close > EMA20 midline |
| 12 | BB-KC Squeeze Breakout | prev-bar squeeze + 4-bar momentum>0 + Close>prior-20 high | 4-bar momentum<0 |
| 13 | ATR Expansion Breakout | ATR14>1.5×SMA50(ATR) & Close>prior-10 high | ATR<SMA50(ATR) |
| 14 | VWAP + Volume Spike | Close>session VWAP & Vol>2×avg20 & Close>prior-5 high | Close<session VWAP |
| 15 | Opening Range Breakout | Close>OR high (first 2h UTC) | Close<OR low; stop = OR low (structural) |
| 16 | MACD Hist + RSI confirm | hist×↑0 while RSI<55 rising | hist×↓0 |
| 17 | VWAP Trend + EMA Cross | EMA9×↑EMA21 while Close>session VWAP | EMA cross↓ or Close<VWAP |
| 18 | Ichimoku Breakout | Close>cloud & Tenkan>Kijun | Close<cloud |
| 19 | CVD Proxy Delta | 5-bar Σ(Vol×sign(Close−Open))>0 & Close>prior-10 high | proxy<0 |
| 20 | MTF RSI + MACD | 1h RSI<40 rising while completed-4h MACD hist>0 | 1h RSI>60 |

Default stop (artifact): 2×ATR(14) below entry, fixed — except STRAT-02/05
(line-trailing) and STRAT-15 (structural OR low). Sizing (artifact): 1% equity
risk vs stop distance, notional ≤3×.

## Assumptions / deviations forced by this lab's engine (flagged, not hidden)
1. **Sizing:** lab engine is sign-only, 100% notional, 1× — the artifact's
   1%-risk/3× sizing cannot be represented. All returns here are lab-convention;
   only within-run rankings are meaningful.
2. **STRAT-02/05 stops:** engine stops are fixed at entry, so the artifact's
   risk distance (2×ATR14) is used as a fixed stop; the trailing *line* remains
   the signal exit (flip), which is the larger part of those systems.
3. **STRAT-15 stop distance** is computed at the signal bar (Close − OR low);
   the fill happens next open, so the realized stop differs slightly from a
   live structural stop.
4. **ATR:** simple rolling-mean TR (lab convention) except Supertrend/ADX/RSI,
   which use Wilder smoothing (standard for those indicators; artifact unspecified).
5. **STRAT-12 squeeze** interpreted as BB-inside-KC on the *previous* bar +
   breakout/momentum now (causal); artifact wording is one line.
6. **STRAT-20 4h MACD** uses only completed 4h blocks (block end ≤ bar open) —
   no partial-block look-ahead.
7. Costs in lab runs: 4 bps fee + 2 bps slippage per fill (artifact: 5 + 2 bps).
   Funding charged from the CSV `funding_rate` column (artifact: none modelled).

## Look-ahead audit
- All windows trailing; Donchian/OR/VWAP levels use prior bars or same-day
  completed range; cross events evaluated at bar close, filled next open by the
  engine; MTF block alignment uses completed blocks only. Verified by run.py's
  detector on the grid run. N

## Expected behaviour (written BEFORE seeing real-data results)
- Works in: whatever regime each family assumes (trend filters in trends,
  MR in chop) — on real tape most textbook rules are expected to lose after
  costs, per this lab's canonical 1st-generation results.
- Fails in: regime opposite to each thesis; synthetic-tape rankings (STRAT-20/14
  top) are NOT predictions for real data.
- Expected trade count: varies 0 (STRAT-13-type rare triggers) to hundreds.

## Results (filled by run.py, never by hand)
- Real-data 1h run: `results_artifact20/` (2026-12-10). Synthetic artifact
  results are NOT reproduced here — see artifact URL above.
- Verified in TradingView: removed from this lab (Python only, 2026-12-10).
- Forward test stage: [ ] not started  [x] paper (only if a pick survives gates)

## Variations worth testing (each needs a reason, no blind optimisation)
1. Risk-sizing via a future engine extension (artifact's 1% sizing) — reason:
   sizing, not signals, may drive the artifact's ranking gaps.
2. STRAT-19 with real taker flow from multivenue tape once recorded — reason:
   proxy delta ≠ footprint delta.
3. STRAT-20 with true multi-timeframe data feed — reason: block-aligned 4h from
   1h bars is an approximation of a native 4h series.
