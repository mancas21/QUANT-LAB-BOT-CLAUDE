# QUANT-LAB-BOT-CLAUDE — Full Project Inventory

> **What this project is:** a quantitative **strategy-validation laboratory** for crypto
> perpetual futures (BTC / ETH / SOL, USDT-M), with a forward test in **paper**.
> **What it is not:** an execution bot. There is no order-placement code, no API keys,
> no account connection — only public Binance endpoints.
>
> Pipeline: **COLLECT → SPEC → ENGINE → RANK → FORWARD (paper)** — Python only

_Last verified by running code: 2026-12-10. Engine selftest: **12/12 PASS**; grid selftest: **31/31 PASS**; multivenue selftest: **22/22 PASS**.
Active single-asset strategy set: **artifact20** (20 rule sets from a synthetic-data
artifact, ported 2026-12-10; first generation archived; a 20-strategy
multi-pair import was tried and removed the same day — see §7). A separate **neutral
grid bot track** mirroring Binance/OKX/Pionex futures grids is ready in `grid_bot/` (§3.10)._

---

## 1. What it does, step by step

1. **COLLECT — `fetch_binance.py`**: downloads public klines + funding rates from the
   Binance vault (`data.binance.vision`) into `data/` as `<SYMBOL>_<TF>.csv`. Closed months
   come from monthly zips; the current month is completed with daily zips
   (`--daily-through`), never the unfinished bar. Funding for the current month (not in the
   vault) is paginated from the public `fapi/v1/fundingRate` endpoint.
2. **SPEC — `specs/`**: every strategy must have a pre-registered spec (copied from
   `_SPEC_TEMPLATE.md`) written *before* results are seen, recording source, parameters,
   entry/exit/stop rules, look-ahead audit and expected behaviour.
3. **ENGINE — `engine.py`**: a minimal, honest bar backtester. A strategy returns a target
   position (+1 / −1 / 0) at each bar **close**; the engine fills the change at the next
   bar's **open**. Fees + slippage are charged on *every* fill (including stops and the
   final forced close); stops are checked intrabar with gap handling; funding is charged
   on carried positions when a `funding_rate` column exists; a buy-and-hold baseline and a
   look-ahead detector are built in.
4. **RANK — `run.py`**: runs every strategy in `strategies/` × every CSV in `data/`, excludes
   any strategy that fails the look-ahead gate, computes metrics (return, MaxDD, win rate,
   profit factor, Sharpe, Calmar, exposure, three-slice returns), applies the four gates
   (below) and writes the deliverables.
5. **FORWARD — `live.py`**: a paper-trading runner that follows vetted strategies on live
   *closed* bars through public endpoints, with engine-identical semantics — including a
   bar-by-bar replay (`catch_up`) after downtime, so it never back-fills at today's mark.
   State lives in `state/` (position JSON + trade ledger + equity curve per book).

**The four gates for a "top pick":** makes money · beats buy-and-hold · ≥ 30 trades ·
positive in ≥ 2 of 3 equal time slices.

## 2. What it delivers

| Deliverable | Where |
|---|---|
| Ranked backtest report (Markdown) | `results/report.md` (+ stress / 5m variants) |
| Machine-readable metrics per combination | `results/results.csv` (81 rows canonical) |
| Full trade-by-trade record | `results/trades.csv` (git-ignored, ~43 MB per run) |
| Paper forward-test books | `state/` — JSON position + `*_ledger.csv` + `*_equity.csv` |
| Hourly paper refresh | Windows task `QuantLab_PaperHourly` → `run_paper_books.cmd/.vbs` → `paper_run.log` |
| Audit trail | `AUDIT.md`, `REVIEW_2026-11-17.md`, `AUDIT_BTC_SHORT_2026-11-17.md` |
| Self-verification | `selftest.py` — 12 honesty checks on the engine (must pass before trusting any result) |
| Standalone research pack (archived) | `archive/strategy_pack.py` — 10 composable designs (S01–S10) with walk-forward, **not** wired into `run.py`; archived 2026-12-10 |
| Neutral grid bot (ready) | `grid_bot/` — Binance/OKX/Pionex-mirror neutral futures grid on lab data; `results_grid/` reports |
| Multi-venue data + measurement | `multivenue/` — Binance/OKX/Bybit/Kraken public adapters, registry, outcome ledger w/ expectancy audit, persistent flow tape (vendored from `mancas21/trading-engines`) |

## 3. Full inventory

Total: **~117 files, ~475 MB** (excluding `.git/` and `__pycache__/`). Almost all of the
weight is data/results, which are git-ignored and regenerable.

### 3.1 Repo root

| File | Purpose |
|---|---|
| `README.md` | This inventory document. |
| `_SPEC_TEMPLATE.md` | Copy of `specs/_SPEC_TEMPLATE.md` (spec template, also kept at root). |
| `.gitignore` | Excludes data CSVs, `trades.csv`, `state/`, logs, `__pycache__`. |
| `.zcodeignore` | Workspace exclusions. |
| `.git/` | Git repo, branch `main`, 2 commits (latest: `47e107d` "Audit BTC short…"). The strategy-archiving move described below is **not yet committed**. |

### 3.2 Runtime — `quant_lab/quant_lab/` (13 code/doc files at root + `archive/`, ~0.36 MB)

> ⚠️ This absolute path is hard-coded in `run_paper_books.cmd`, `run_paper_books.vbs` and
> `setup_task.ps1`. **Do not move/rename the folder** without editing all three and
> re-registering the scheduled task.

| File | Purpose |
|---|---|
| `engine.py` (10.3 KB) | Core backtester (`backtest`, `buy_and_hold`, `metrics`, `load_ohlcv`, `data_report`, `check_lookahead`, `Strategy` base class). |
| `selftest.py` (6.6 KB) | 12 honesty checks: timing/no-look-ahead, cost closed-form, intrabar + gap stops, cost monotonicity, look-ahead detector, 40-seed null test, funding both directions. Imports `example_strategies` from `strategies/archive/` for the detector checks. |
| `run.py` (8.1 KB) | Grid runner: discovers `strategies/*.py` (non-recursive), look-ahead gate, backs tests × data files, writes `report.md` / `results.csv` / `trades.csv`. |
| `fetch_binance.py` (8.2 KB) | Public-data downloader (monthly + daily vault zips, funding REST tail). |
| `live.py` (14.7 KB) | Paper runner: closed bars only, engine-faithful fills/stops/funding, `catch_up` replay after downtime, live mark-based stop protection. No orders, no keys. |
| `archive/strategy_pack.py` (38.5 KB) | Standalone pack of 10 composable designs S01–S10 (see §3.5). **Archived 2026-12-10** — no longer in the lab root; nothing imports it. |
| `run_paper_books.cmd` | Hourly refresh of the 3 paper books at minute :05; rotates `paper_run.log` at 5 MB. |
| `run_paper_books.vbs` | Windowless launcher for the `.cmd`. |
| `setup_task.ps1` | Registers `QuantLab_PaperHourly` (hourly at :05, start-when-available, battery-friendly, 15-min limit). |
| `paper_run.log` (209 KB) | Append-only log of the hourly paper runs. |
| `AUDIT.md` | Architecture & math audit (2026-10-07) + addendum (2026-11-08): engine verified to machine precision, findings fixed, paper-book replay hardening. |
| `REVIEW_2026-11-17.md` | Review & reorganisation record: duplicate-5m discovery, data refresh, canonical rotation, `git init`. |
| `AUDIT_BTC_SHORT_2026-11-17.md` | Audit of the live BTC paper short: execution parity 13/13 vs backtest, risk in R, the static-stop finding. |
| `README.md` (3.4 KB) | Short English lab guide (partly stale re: which strategies are active — this root README is canonical). |

### 3.3 Strategies (`strategies/` — ACTIVE: `artifact20.py`, 20 strategies)

`run.py` discovers strategies with a non-recursive `*.py` glob. Active since 2026-12-10:
**`artifact20.py`** — the 20 rule sets from the Claude artifact "20-Strategy Backtest —
Synthetic SOL/USDC" (specs/artifact20.md), ported long-only with 2×ATR stops (deviations
from the artifact's 1%-risk sizing documented in the spec). Real-data 1h run on all 12
pairs: 240 combos, **21 pass all four gates** (46 profitable); at 2× costs **10 survive**
(core: A20_13 ATR Expansion ×5 pairs, A20_12 Squeeze, A20_14 VWAP Spike on PEPE).
Selection-bias warning applies: several top cells ride the PEPE mania tape (B&H +201% /
−91.8% DD). Paper forward test is the arbiter. Full results: `results_artifact20(+_stress)/`.

The first-generation set is preserved in `strategies/archive/` (8 files, 9 strategies + archive README) as a research record:

| File | Label | Family | L/S | Stop |
|---|---|---|---|---|
| `example_strategies.py` | `SMA_cross_20_50`, `Donchian_20_10` | placeholders (engine plumbing) | both / long | none / 3% |
| `atr_donchian.py` | `DonchianATR_55_20_14x3.0` | Donchian breakout | long+short | 3.0×ATR(14) |
| `breakout_atr.py` | `Breakout_ATR_55_20_14x2.0_vol1.5` | breakout + ATR vol-expansion filter | long+short | 2.0×ATR(14) |
| `mean_revert.py` | `MeanRevert_BB_20_2.0_5` | Bollinger mean reversion + time stop | long+short | 3.0×ATR(14) |
| `momentum_trend.py` | `MomTrend_12_26_50_3` | MACD cross + MA regime filter | long+short | 3.0×ATR(14) |
| `short_meanrev.py` | `ShortMR_8_21_0.03_0.01` | short-horizon EMA deviation fade | long+short | 1% fixed |
| `ts_momentum.py` | `TsMom_168_vol90` | time-series momentum + vol cap | long+short | none |
| `vol_adapt.py` | `VolAdapt_20_2.0_720_80` | band mean reversion, calm-vol regime | long+short | 3.0×ATR(14) |

To re-run any of them: copy the `.py` up to `strategies/` and its spec to `specs/`.

### 3.4 Specs (`specs/`)

- `specs/_SPEC_TEMPLATE.md` — the pre-registration template every new strategy must copy.
- `specs/archive/` — the 7 pre-registered specs of the archived strategies
  (`atr_donchian`, `breakout_atr`, `mean_revert`, `momentum_trend`, `short_meanrev`,
  `ts_momentum`, `vol_adapt`) + archive README. They record beliefs *before* results and
  the v1 bug histories ("do not regress").

### 3.5 `archive/strategy_pack.py` — standalone designs S01–S10 (ARCHIVED 2026-12-10)

Moved from the lab root to `archive/` (see `archive/README.md`). Not part of the active
pipeline — `run.py` never discovered it (it only globs `strategies/*.py`) and nothing
imports it; it only ever ran when invoked by hand via its CLI. Self-contained (own
engine, walk-forward, CLI). Each design = signal core + gates + exit/risk:

| ID | Name | Core |
|---|---|---|
| S01 | TFD Taker-Flow Drift Bands | EMA-drift of true taker flow |
| S02 | DFB Donchian+Flow Breakout | N-bar channel breakout |
| S03 | SQZ Squeeze Release | BB inside Keltner → release |
| S04 | VWF VWAP Fade | rolling-VWAP sigma extreme (range only) |
| S05 | TPB HTF Trend Pullback | RSI(2) extreme in HTF trend |
| S06 | SBO Session Range Breakout | Asia-range break (UTC) |
| S07 | FUN Funding Extreme Fade | funding z-score extreme *(needs funding)* |
| S08 | OIP OI/Price Regime | OI z + price move *(needs open interest)* |
| S09 | LSR Liquidity Sweep Reversal | sweep of N-bar extreme + reclaim |
| S10 | TSM Vol-Targeted Momentum | N-bar return / realised vol, hysteresis |

### 3.6 Data (`data/` — 18 CSVs, ~81 MB, git-ignored)

USDT-M perps, columns: `open_time` (ms), `open, high, low, close, volume, funding_rate`.
Original lab set verified: 0 gaps, 0 bad bars, 0 NaN, 0 duplicates.

| Timeframe | Bars | Files |
|---|---:|---|
| 1h | 25,224/pair | BTC, ETH, SOL, XRP, SUI, ARB, 1000PEPE (2024-01-01 → 2026-11-16); JUP 24,486 (from 2024-01-31); HYPE 12,854 (from listing 2025-05-30); XAUT + NVDA 5,650 (from 2026-03-26); SPCX 4,316 (from 2026-05-21) |
| 15m | 100,896/pair | BTC, ETH, SOL only |
| 5m | 302,688/pair | BTC, ETH, SOL only |

The 9 extra 1h files (XRP/HYPE/SUI/XAUT/SPCX/NVDA/ARB/JUP/1000PEPE) were fetched
2026-12-10 for the all-12 grid sweep (§3.10) — early-month 404s are listing dates, not gaps.

- `data_snapshots/` (68.9 MB): pre-refresh copy of all 9 CSVs (2026-11-17) + SHA-256 manifest
  (the manifest is versioned; the CSVs are ignored).
- `data_5m_recent/` (git-ignored): 5m klines Sep–Nov 2026 for JUP/SOL/SUI/ARB/1000PEPE, fetched for the ported-variant comparison (§3.10).
- `demo_data/SYNTH_1h.csv` (0.67 MB): synthetic random-walk data written by `selftest.py`
  so `run.py` can be exercised end-to-end (see `demo_results/`).

### 3.7 Results (canonical + archive, ~333 MB of `trades.csv`)

| Folder | Window / costs | Contents |
|---|---|---|
| `results/` | to 2026-11-16 · 4+2 bps | **Canonical**: 81 rows, 1 pick |
| `results_stress/` | to 2026-11-16 · 8+4 bps (2×) | Canonical stress run |
| `results_5m_real/` | 5m only · 4+2 bps | First true 5m measurement: **no pick** |
| `results_artifact20/` (+`_stress`) | artifact20 × 12 pairs 1h · 4+2 (8+4) bps | 240 combos: 21 gate-passers baseline, 10 at 2× costs (A20_13 core survivor ×5 pairs) |
| `results_archive/` | 7 dated runs (Oct–Nov 2026) | Superseded runs kept intact + README index, incl. the byte-identical "5m duplicate" warning |
| `demo_results/` | synthetic demo | Example output for plumbing checks |

### 3.8 Paper books (`state/` — 9 files; advancing hourly again, see §9)

Three books, 10,000 USDT nominal each. Last bar processed: **2026-12-10 15:00 UTC**.

| Book | Position | Equity (stored) | vs start | Ledger lines (incl. header) |
|---|---|---:|---:|---:|
| BTC `DonchianATR_55_20_14x3.0` 1h | FLAT | 9,997.17 | −0.03% | 136 |
| ETH `TsMom_168_vol90` 1h | SHORT since 2026-12-06 08:00 UTC @ 1,400.95 | 11,005.95 | +10.06% | 254 |
| ETH `Breakout_ATR_55_20_14x2.0_vol1.5` 1h | FLAT | 9,468.84 | −5.31% | 5 |

Per book: `<tag>.json` (position/cash/stop/blocked/last bar), `<tag>_ledger.csv` (every
ENTER/EXIT/FUNDING event, single 11-column schema), `<tag>_equity.csv` (mark-to-market curve).

### 3.9 Operations

- Windows task **`QuantLab_PaperHourly`** — registered, *Ready*/*Enabled*, hourly at :05
  (1h bars close at :00), runs `run_paper_books.vbs` → `.cmd` → three `live.py` passes
  (pointing at `strategies/archive/…`, see §9), logs to `paper_run.log` (rotates at
  5 MB), catches up after sleep, battery-friendly. **Verified firing 2026-12-10.**

### 3.10 Neutral grid bot track (`grid_bot/`) — Binance / OKX / Pionex mirror

Ready-to-run neutral **futures grid** mirroring the three venues' grid bots, reading the
same `data/` CSVs. Research/backtest only (no orders/keys). See `grid_bot/README.md`.

| File | Purpose |
|---|---|
| `grid_engine.py` | Per-cell neutral grid engine: long cells below creation price, short cells above; arithmetic/geometric levels; conservative OHLC-sweep fills (maker fees); stop-bounds breach force-closes at taker and halts; **per-cell trailing stop** (pct or ATR-multiple ratchet, taker exit); perp funding on held inventory; every fill recorded. Ported from the audited ALPHA grid implementation. |
| `presets.py` | Exchange presets `binance` / `okx` / `pionex` (creation-screen defaults; VIP-0 perp fees maker 0.02% / taker 0.05%). |
| `run_grid.py` | CLI: auto range (window or ATR-scaled around close/EMA midline, causal) or manual `--lower/--upper`; `--grids/--type/--leverage/--investment/--stop-mode pct|atr/--trail-mode pct|atr/--adx-gate/--er-gate/--recenter-after-bars/--max-*-cells/--no-same-bar-roundtrip/--forced-slip-pct/--stop-resume-cooldown-bars`; spacing + worst-case-bounds checks in every report; writes `report.md`/`results.csv`/`trades.csv`. |
| `run_grid_all.py` | Same config across all 12 scanner-registry pairs (Binance symbols). |
| `selftest_grid.py` | 31 hand-computed checks — all passing (incl. caps, ADX/ER gates, re-centering, ATR range, stop-resume, forced slip). |
| `results_grid/port_*_5m/` | Ported external EMA-midline variant (their params, causal fixes): −27%…−70% across JUP/SOL/SUI/ARB/PEPE, 432–813 stops each — tight-range churn failure, confirmed independently (see grid README). |
| `results_grid/` | Demo runs: BTC 1h & 5m, ETH/SOL 1h, trail variants, **plus ALL12 sweeps** (`run_grid_all.py`: all 12 scanner pairs × baseline/trail-pct2/trail-atr2, 2026-12-10). Baseline mean −6.68% (ARB +11.83% best, ETH −19.63% worst; all stop-halted); trailing cuts MaxDD ~19%→2–3% but destroys harvesting winners (ARB +11.8%→−10%) — insurance, not alpha. Mechanics mirror, not an edge claim. |

### 3.11 Multi-venue data + measurement track (`multivenue/`)

Vendored 2026-12-10 from the sibling repo `mancas21/trading-engines` (read-only data
doctrine there; validation stays here — no signals/orders crossed over). See its README.

| File | Origin | Role |
|---|---|---|
| `http_io.py`, `types_.py`, `pairs.py`, `flow.py`, `outcomes.py`, `recorder.py`, `venues/{binance,okx,bybit,kraken}.py` | vendored verbatim | Public multi-venue adapters (no keys), canonical pair registry with per-venue symbols + price/size multipliers, fixed-window CVD, ceil-closed-bar exit selection, SQLite outcome ledger with integrity guards (raw forward returns, direction=0/basis exclusions, unclosed-bar refusal). |
| `market_state.py` | vendored verbatim (bridge `core.py`) | Live Binance Futures state: tape delta/CVD, depth imbalance EMA, liquidations, derivatives. |
| `ledger.py` | new | Expectancy audit over the recorder DB + significance gate (n≥50, \|t\|≥1.65). |
| `tape.py` | new | JSONL persistence for tape/depth + fixed-interval CVD bar aggregation (bridge state alone is memory-only). |
| `fetch_venues.py` | new | One-shot live CLI: all venues per pair (default = all 12 registry pairs), reference-scale mids, spread-normalized basis, 60 s delta, OI; failures named, absent ≠ zero. Live-verified 2026-12-10 on all 12 pairs. |
| `selftest_multivenue.py` | new | 20 offline checks — all passing. |

OKX contract sizes normalized: `ctVal` measured live 2026-12-10 for all 12 instruments
and recorded as registry `size_mult` (BTC 0.01 … XRP 100, PEPE 10M); OKX OI converted
USD→reference units in `fetch_venues`. Live-verified comparable deltas across venues.

### 3.12 Size summary

| Area | Files | Size |
|---|---:|---:|
| Code + docs (repo root + runtime) | ~23 | ~0.4 MB |
| `data/` | 18 | ~81 MB |
| `data_snapshots/` | 10 | 68.9 MB |
| `results/` + `results_stress/` + `results_5m_real/` | 9 | 117.1 MB |
| `results_archive/` | 22 | 215.6 MB |
| `demo_data/` + `demo_results/` | 4 | 0.7 MB |
| `state/` | 9 | 0.09 MB |
| `grid_bot/` (code + demo results) | ~17 | ~0.3 MB |
| `multivenue/` (vendored + new) | ~16 | ~0.2 MB |
| **Total (excl. `.git/`, `__pycache__/`)** | **~117** | **~475 MB** |

## 4. How to use

```powershell
cd quant_lab\quant_lab

python selftest.py            # FIRST: engine must pass 12/12

# backtest whatever is in strategies/ (currently EMPTY -> "No strategies found")
python run.py --data data --strategies strategies --out results --fee-bps 4 --slip-bps 2 --rank-by calmar
python run.py --data data --strategies strategies --out results_stress --fee-bps 8 --slip-bps 4   # 2x-cost stress

# refresh data (public, no keys): closed months + daily tail of the current month
python fetch_binance.py --symbols BTCUSDT ETHUSDT SOLUSDT --timeframes 1h 15m 5m `
    --start 2024-01 --end 2026-10 --daily-through 2026-11-16 --out data

# one paper pass (any path works; the hourly task uses strategies/archive/…)
python live.py --strategy strategies/<name>.py --symbol BTCUSDT --tf 1h

# neutral grid bot (Binance/OKX/Pionex mirror; see grid_bot/README.md)
cd grid_bot
python selftest_grid.py        # must pass 13/13 first
python run_grid.py --symbol BTCUSDT --tf 1h --preset binance --out results_grid/BTCUSDT_1h_binance_neutral
cd ..

# (re)install the hourly paper task
powershell -NoProfile -ExecutionPolicy Bypass -File setup_task.ps1
schtasks /query /tn "QuantLab_PaperHourly"     # check
schtasks /delete /tn "QuantLab_PaperHourly" /f # remove
```

**Adding a strategy:** create `strategies/<id>.py` exposing `STRATEGY` or `STRATEGIES`
(subclassing `engine.Strategy`, causal signals only — channels `.shift(1)`, stop distances
knowable at the signal bar), copy `specs/_SPEC_TEMPLATE.md` to `specs/<id>.md` and fill it
*before* running, then run baseline + 2×-cost stress and judge by the four gates.

## 5. Canonical results (archived 1st generation, 2026-11-17)

34.5 months, 2024-01-01 → 2026-11-16, 9 strategies × 9 files = **81 combinations**:

- **Exactly one pick:** `Breakout_ATR_55_20_14x2.0_vol1.5` on ETHUSDT 1h —
  **+74.9%**, MaxDD −29.9%, PF 1.36, 92 trades, 32.6% win, +95.3 pp vs B&H, Calmar 2.51.
  At 2× costs: +56.9%, PF 1.28, MaxDD −31.1%.
- **5m real run: no pick.** Only positive cell: `ShortMR` BTC +0.4% (PF 1.02, 33 trades),
  52.7 pp below B&H — costs eat the signal.
- **Reproducibility:** truncating the new data to 2026-10-31 reproduces the 8-nov pick
  exactly (+80.98%, PF 1.40, 90 trades, DD −27.46%); the −6.1 pp difference is the
  1–16 Nov tail, not a regression.
- **Selection warning:** 1 pick out of 81 combinations carries multiple-testing bias.
  The forward paper test — not the backtest — is the arbiter.

## 6. Known limits (do not ignore)

- Bar data: if one bar touches both stop and target, the true order is unknown.
- OHLCV cannot test order-flow ideas (footprint, DOM, CVD) — that needs tick/L2 data.
- Funding is modelled only when the CSV carries a `funding_rate` column.
- Slippage is a flat assumption, not measured — hence the mandatory 2×-cost stress run.
- No liquidation model: keep leverage ≤ 1 until one exists.
- Fractional position sizing is unrepresentable (`_signals` collapses to sign ±1/0).

## 7. History in brief

- **2026-10-07** — engine audited (12/12), data pipeline built; textbook strategies lose at
  realistic costs. Paper runner added; replay hardening after a 32-day gap.
- **2026-10-13** — five more strategies + specs; first top pick appears.
- **2026-11-08** — data to 31-oct; pick +81.0%; paper book opened for it.
- **2026-11-17** — fake "5m" run exposed as a byte-identical duplicate; first *real* 5m run
  (no pick); data refreshed to 16-nov with funding-REST tail; `git init`; BTC-short audit.
- **2026-12-10** — the 9 first-generation strategies were archived out of the active
  pipeline; a 20-strategy multi-pair (MINIMAX) import was built in a parallel track,
  run once on the honest engine (no pick; best MP-STRAT-13 +2.59%, Sharpe 0.13), and then
  **removed entirely** at the user's request. The active pipeline is clean and empty.

## 8. Safety statement

Research only. No live orders, no API keys, no exchange connectivity beyond public
market-data endpoints. Paper books simulate fills with the same fee/slippage conventions
as the backtester. Nothing in this repo places a real trade.

## 9. Paper-hourly task — FIXED 2026-12-10

**What was broken:** after the 1st-generation strategies were archived on 2026-12-10,
`run_paper_books.cmd` still invoked `strategies/atr_donchian.py`,
`strategies/ts_momentum.py` and `strategies/breakout_atr.py`, which no longer exist at
those paths. The task fired on time every hour but each of the three `live.py` passes
died with `FileNotFoundError`, freezing the books at last bar 2026-12-10 14:00 UTC.

**Fix applied:** the three paths in `run_paper_books.cmd` now point at
`strategies/archive/atr_donchian.py`, `strategies/archive/ts_momentum.py` and
`strategies/archive/breakout_atr.py`. The active pipeline stays clean/empty; the paper
forward test simply follows the archived files (the same files the books were opened
with, so there is no strategy change mid-book).

**Verified end-to-end:** `schtasks /run /tn "QuantLab_PaperHourly"` at 11:42 local —
all three books replayed their missed bar(s) via `catch_up` (engine semantics, no
back-filling at today's mark) and advanced to last closed bar **2026-12-10 15:00 UTC**:
BTC DonchianATR FLAT 9,997.17 · ETH TsMom SHORT 11,005.95 · ETH BreakoutATR FLAT 9,468.84.

**To pause/remove the task:**

```powershell
schtasks /change /tn "QuantLab_PaperHourly" /disable   # pause
schtasks /delete /tn "QuantLab_PaperHourly" /f          # remove
```
