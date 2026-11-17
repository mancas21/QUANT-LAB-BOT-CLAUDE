# quant_lab - strategy vetting engine (research only, no live orders)

Pipeline: COLLECT -> SPEC -> ENGINE -> RANK -> VERIFY (TradingView) -> FORWARD (paper, small, scale)

See `AUDIT.md` for the full architecture & math audit (2026-10-07): engine verified
12/12 selftest checks, one real trade independently recomputed to machine precision,
findings fixed, and the pipeline run on real data.

## Layout
- `engine.py`      backtester: next-bar-open fills, fees + slippage on every fill, intrabar stops, funding column optional, buy-and-hold baseline, look-ahead detector
- `run.py`         runs every strategy x every data file, ranks, writes `results/report.md`, `results.csv`, `trades.csv`
- `selftest.py`    12 checks that the ENGINE is honest (timing, cost math, stops, funding, look-ahead, null test). Run it first.
- `fetch_binance.py` downloads real klines + funding rates from the Binance public vault into `data/`
- `live.py`        PAPER trading runner: follows a strategy on live closed bars, paper ledger + equity in `state/`. No order code, no API keys.
- `strategies/`    one .py per source strategy (placeholders + real examples). Each exposes `STRATEGY` or `STRATEGIES`
- `specs/`         `_SPEC_TEMPLATE.md`: copy to `<strategy_id>.md`, one per strategy
- `pine/`          `strategy_template.pine`: Pine v6 with matching execution/cost settings for verification
- `data/`          put `<SYMBOL>_<TF>.csv` here, e.g. `SOLUSDT_15m.csv` (time, open, high, low, close[, volume, funding_rate])

## Use
    pip install pandas numpy
    python selftest.py
    python fetch_binance.py --symbols BTCUSDT ETHUSDT SOLUSDT --timeframes 1h --start 2024-01 --end 2026-09 --out data
    python run.py --data data --strategies strategies --out results --fee-bps 4 --slip-bps 2 --rank-by calmar
    python run.py --data data --strategies strategies --out results_stress --fee-bps 8 --slip-bps 4   # 2x-cost stress
    python live.py --strategy strategies/atr_donchian.py --symbol BTCUSDT --tf 1h          # one paper pass
    python live.py --strategy strategies/atr_donchian.py --symbol BTCUSDT --tf 1h --loop --every 60   # paper loop

`--rank-by`: calmar | return | excess | sharpe | drawdown.  A "top pick" must be profitable, beat
buy-and-hold, have >= 30 trades and be profitable in 2 of 3 equal time slices.

## Deployment (paper, local PC)

    powershell -NoProfile -ExecutionPolicy Bypass -File setup_task.ps1   # register hourly task
    schtasks /query /tn "QuantLab_PaperHourly"                            # check
    schtasks /delete /tn "QuantLab_PaperHourly" /f                        # remove

Registers `QuantLab_PaperHourly`: runs `run_paper_books.cmd` (windowless via the .vbs) at :05 every
hour — 1h bars close at :00. Refreshes all three paper books, appends to `paper_run.log` (rotates
at 5 MB), catches up after sleep (StartWhenAvailable) and runs on battery. Missed hours are
replayed bar-by-bar with engine semantics by `live.py`.

## Known limits (be honest about these)
- Bar data only: when one bar touches both stop and target, true order is unknown.
- OHLCV cannot test order-flow strategies (Smart Tape / footprint / DOM). Those need tick or L2 data.
- Funding is modelled only if a `funding_rate` column is present (non-zero on settlement bars).
- Slippage is a flat assumption, not measured. Stress-test with 2-3x the cost.
- Leverage is a constant multiple of equity; no liquidation modelling.
