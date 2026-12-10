# grid_bot/ — Neutral Futures Grid (Binance / OKX / Pionex mirror)

A ready-to-run **neutral grid bot** mirroring the futures grid bots of Binance, OKX and
Pionex, driven by this lab's existing CSV data (`../data/<SYMBOL>_<TF>.csv`).
The main single-asset pipeline (`../run.py`) and the hourly paper books are untouched.

Research/backtest only: **no order code, no API keys, no live connectivity.** This track
reproduces how those bots behave — it does not place real orders.

## How the mirror works (neutral mode, all three venues)

The creation price splits the range into cells:

- **Cells below creation price → LONG mode:** buy at the cell's lower line, sell at its
  upper line (one spacing harvest per round trip).
- **Cells above creation price → SHORT mode:** sell at the cell's upper line, buy back
  at its lower line.
- Each cell holds at most one lot and flips its resting order after filling.
- Grid orders rest passively → **maker fee**; a stop-bounds breach force-closes all
  inventory at **taker** and halts the bot (Binance-style stop-loss).
- **Trailing stop (per held cell, optional):** each open lot carries a stop that ratchets
  at every bar close — long: `max(stop, close − dist)`, short: `min(stop, close + dist)` —
  and exits at **taker** intrabar when touched (gap-through fills at the open; the cell
  cannot re-open during the exit bar). Distance modes: `--trail-mode pct` (% of price)
  or `--trail-mode atr` (× ATR14). This is what stops counter-trend inventory from
  accumulating all the way to the stop bound in a breakout.
- Notional per cell = `investment × leverage / remaining_cells` (re-normalized when a
  long/short direction filter removes half the grid). Geometric grids use the geometric
  cell mid `sqrt(lo·hi)`.

## Field mapping (creation screen → `GridConfig`)

| Venue field | `--flag` / config |
|---|---|
| Trading pair | `--symbol` (USDT-M perps in `../data/`) |
| Direction: Long / Short / **Neutral** | `--direction neutral` (default) |
| Lower / upper price (auto-suggested or manual) | `--lower/--upper`, or auto-range (below) |
| Number of grids | `--grids` |
| Arithmetic / Geometric | `--type` (preset default) |
| Leverage | `--leverage` (preset default 3×) |
| Investment amount | `--investment` |
| Stop-loss trigger (bounds outside range) | `--stop-buffer-pct` (% outside range; default 5) |
| Trailing stop (per position) | `--trail-mode pct|atr|off`, `--trail-pct`, `--trail-atr-mult` (default off) |
| Maker/taker fees | `--preset binance|okx|pionex` (VIP-0 perp ≈ 0.02% / 0.05% — verify live) |

## Files

| File | Purpose |
|---|---|
| `grid_engine.py` | Per-cell grid engine: OHLC conservative sweep fills, stop force-close, funding on held inventory, fill recording. Ported from the audited ALPHA grid implementation + lab adaptations (CSV loader, funding, exact accounting identity). |
| `presets.py` | Exchange presets: `binance`, `okx`, `pionex` (fees, default grid type/leverage). |
| `run_grid.py` | CLI runner: loads a lab CSV, builds the grid, simulates, writes `report.md` + `results.csv` + `trades.csv`. |
| `selftest_grid.py` | 31 hand-computed checks (levels, modes, re-normalization, round-trip PnL, stop halt/force-close, funding sign, trailing-stop ratchet/gap/block, spacing-vs-cost, worst-case bounds, inventory caps, ADX/ER gates, re-centering, ATR range, stop-resume cooldown, forced slip, no-same-bar rule, real-CSV load). Run first. |
| `results_grid/` | Demo runs on real data (see below). `trades.csv` is git-ignored. |

## Usage

```powershell
cd quant_lab\quant_lab\grid_bot

python selftest_grid.py        # must pass 31/31 first

# with per-cell trailing stop (2% of price, or 2x ATR14):
python run_grid.py --symbol BTCUSDT --tf 1h --preset binance --trail-mode pct --trail-pct 2 `
    --out results_grid/BTCUSDT_1h_binance_neutral_trailpct2
python run_grid.py --symbol BTCUSDT --tf 1h --preset binance --trail-mode atr --trail-atr-mult 2 `
    --out results_grid/BTCUSDT_1h_binance_neutral_trailatr2

# AUTO range (venue-style suggestion): range = first 30d low/high ±1% pad,
# bot "created" at that window's close -> simulation from there (causal, no look-ahead)
python run_grid.py --symbol BTCUSDT --tf 1h --preset binance --out results_grid/BTCUSDT_1h_binance_neutral

# MANUAL range, OKX-style creation:
python run_grid.py --symbol SOLUSDT --tf 5m --preset okx --type arithmetic --grids 100 `
    --lower 60 --upper 120 --leverage 3 --investment 10000 --stop-buffer-pct 5 `
    --out results_grid/SOLUSDT_5m_manual
```

## Demo results on lab data (auto-range, Binance preset, 60 geometric grids, 3×, 10,000 USDT)

Bot created 2024-01-31 from the first 30 days (range = that window's low/high ±1%),
stops ±5% outside the range. All four runs ended by **top-stop breach** — price
trending out of the range is exactly what kills a neutral grid:

| Run | Range | Simulated until | Net PnL | Fees | Round trips | MaxDD (net) | B&H same window |
|---|---|---|---:|---:|---:|---:|---:|
| BTCUSDT 1h | 38,163–49,518 | 2024-02-14 (stop top) | **−1,851.52 (−18.52%)** | 35.82 | 116 | 19.06% | +51.12% |
| BTCUSDT 5m | 38,163–49,518 | 2024-02-14 (stop top) | **−1,816.29 (−18.16%)** | 39.42 | 134 | 18.79% | +51.12% |
| ETHUSDT 1h | 2,047–2,747 | 2024-02-18 (stop top) | **−1,963.15 (−19.63%)** | 37.11 | 122 | 19.12% | −22.30% |
| SOLUSDT 1h | 78.18–118.27 | 2024-02-29 (stop top) | **+58.38 (+0.58%)** | 96.04 | 438 | 10.78% | −29.45% |

Read honestly: grid harvesting works (hundreds of round trips), but in a violent
trend breakout the accumulating counter-trend inventory dominates and the stop
liquidates it at taker. SOL survived longest (99.3% of bars in-range) and roughly
broke even after funding (+78.04). The 1h-vs-5m BTC agreement (−18.5% vs −18.2%)
is a good consistency check. **This is a mirror of the mechanics, not a claim of edge** —
range placement, stop distance and grid density are the whole game; test neighborhoods
(±20% range width, grid counts, stop buffers) before believing any single config.

**With trailing stop ON (same BTC 1h window):** `--trail-mode pct --trail-pct 2` →
net **−196.62 (−1.97%)**, MaxDD **3.09%**, 42 trailing exits, 0 cells left at the stop
(vs −18.52% / 19.06% / 33 force-closed without). `--trail-mode atr --trail-atr-mult 2`
→ net **−147.07 (−1.47%)**, MaxDD **2.38%**, 56 trailing exits. One window only —
promising mechanics, not validated edge; run the neighborhood checks before trusting it.

## All-12-pairs sweep (`run_grid_all.py`, 2026-12-10)

Same config on every scanner-registry pair (Binance symbols, 1h data fetched to
2026-11-16; creation = listing + 30d auto-range, so windows differ per pair — newer
listings start later: HYPE 2025-05-30, XAUT/NVDA 2026-03-26, SPCX 2026-05-21).
Full outputs: `results_grid/ALL12_baseline/`, `ALL12_trailpct2/`, `ALL12_trailatr2/`
(per-pair reports + `summary.csv`). Every pair eventually hit its ±5% stop bound.

| Pair | Baseline net % (MaxDD %) | Trail pct2 net % | Trail ATR2 net % |
|---|---:|---:|---:|
| ARB/USD | **+11.83** (19.1) | −10.20 | −9.66 |
| SUI/USD | +2.14 (1.3) | +0.69 | **+1.27** |
| SOL/USD | +0.58 (10.8) | −5.13 | −5.24 |
| NVDA/USD | +0.26 (2.2) | −0.66 | −0.51 |
| JUP/USD | −0.01 (6.5) | −5.17 | −0.55 |
| 1000PEPE/USD | −2.23 (1.9) | −0.73 | −0.99 |
| SPCX/USD | −9.52 (11.9) | −7.01 | −7.18 |
| XAU/USD | −14.40 (15.2) | −3.71 | −2.12 |
| HYPE/USD | −14.82 (18.3) | −2.16 | −1.77 |
| XRP/USD | −15.83 (26.7) | −20.34 | −22.31 |
| BTC/USD | −18.52 (19.1) | −1.97 | −1.47 |
| ETH/USD | −19.63 (19.1) | −2.70 | −2.21 |
| **Mean** | **−6.68** | **−4.74** | **−4.39** |

**Full-spec demo (BTC 1h, same window):** `--range-mode atr --range-k 20 --stop-mode atr
--stop-atr-mult 5 --adx-gate 25 --trail-mode atr --trail-atr-mult 2 --recenter-after-bars 48`
→ net **−37.38 (−0.37%)**, MaxDD **0.70%**, worst-case-at-bounds at creation only
−11.2%/−9.4% of margin, spacing 11.9× round-trip cost, 0 re-centers (stop hit first).
See `results_grid/BTCUSDT_1h_fullspec_demo/`. The ADX gate + ATR trailing is what
kept inventory from accumulating into the February breakout.

Honest read: trailing stops are **tail insurance, not alpha** — they collapse MaxDD
(19%→~2–3% on BTC/ETH) and rescue trend-breakout pairs, but they *destroy* the pairs
where patient harvesting worked (ARB +11.83% → −10%, SOL +0.58% → −5%) and even hurt
XRP (−15.8% → −22.3%, churn). No variant is profitable across the universe (only SUI
stays positive under all three). Range/stop/trail tuning per pair is the whole game;
treat every cell above as configuration-specific, not a pair verdict.

## Design-spec coverage (grid doctrine checklist)

| Spec item | Status here |
|---|---|
| Neutral / directional / geometric grids | ✅ (`--direction`, `--type`) |
| Per-cell trailing stop (pct/ATR) | ✅ `--trail-mode` |
| Range re-centering after breakout (bar-close, N bars outside) | ✅ `--recenter-after-bars` (liquidates at taker, rebuilds range — loss lock-in is explicit in fills) |
| Volatility-scaled range & stops (±k·ATR, spacing from ATR at creation) | ✅ `--range-mode atr`, `--stop-mode atr` |
| Funding-aware perp modelling | ✅ from CSV `funding_rate` (`--no-funding` disables) |
| Regime gate before deployment | ✅ ADX14 gate on new opens (`--adx-gate`) — partial: no BOS/MSS HTF or realized-vol-band filter |
| Spacing must clear fees/slippage/funding | ✅ reported every run (`spacing_report`, warns < 3× round-trip cost; slippage/funding expectations beyond maker fee not auto-added) |
| Worst-case (full inventory at bound) sizing | ✅ reported every run (`worst_case_bounds`) |
| Per-side inventory caps | ✅ `--max-long-cells/--max-short-cells` |
| Hard exit beyond bounds / max-DD kill | ✅ stop bounds (pct or ATR); max-DD kill switch not implemented (drawdown is reported, incl. worst net point + max gross inventory) |
| Realized vs unrealized tracked separately | ✅ in every report (`realized/funding/unrealized`, accounting identity holds) |
| Maker vs taker fills, funding in backtest | ✅ maker for grid fills, taker for stops/trails/re-centers |
| Partial fills / queue position / tick data | ❌ not modelled — touch-fill assumption; use recorded tape (`multivenue/tape.py`) for tick replay when available |
| Macro-event calendar avoidance | ❌ no event calendar (manual windows only) |
| MAE / worst inventory drawdown reporting | ✅ `min_net_equity`, `max_gross_inventory_usd` in metrics/reports |
| Testnet before live | ❌ research only — no live/testnet order code in this lab by design |

## Ported external variant — EMA-midline grid (reviewed 2026-12-10)

A standalone 5m script (10 arithmetic cells, ±1.5·ATR14 around EMA50 midline, ER<0.30
buy gate, 1·ATR stop, 12-bar re-center, 24-bar stop cooldown, max 6 held cells,
long-only) was reviewed, run live once as a sanity check, and its features ported here
in causal form (`--er-gate`, `--midline-span`, `--no-same-bar-roundtrip`,
`--forced-slip-pct`, `--stop-resume-cooldown-bars`, re-center around EMA midline):

- **Their original script, live 60d:** every symbol −35%…−46% of its 500 USDT capital,
  418–464 stops each, fees ≈100 USDT (20% of capital). Halves agree (both negative) —
  regime-independent failure, i.e. parameter failure.
- **Ported to this engine** (same params, 5m data 2026-09-03→11-16, 250 USDT):
  JUP −45.5% (643 stops), SOL −41.3% (665), SUI −49.2% (656), ARB −70.0% (432),
  PEPE −26.6% (813). Fees 50–89 USDT = 20–35% of capital. `results_grid/port_*_5m/`.
- **Root cause, predicted by the doctrine:** spacing = 3·ATR/10 ≈ 0.06–0.27% vs
  round-trip cost 0.04% + forced-exit slip — the spacing check flags 3 of 5 symbols
  live (< 3×). The ±1.5·ATR range exits constantly; the 1·ATR stop fires hundreds of
  times before the 12-bar re-center ever engages. Tight range + tight stop = churn
  liquidation loop.
- **Causal fixes vs the original** (which we did *not* carry over): grid lines/ER gate
  computed from bar *i*'s close were applied to bar *i*'s fills (look-ahead) — here
  gates use the previous bar and rebuilt ranges bind from the next bar; funding is
  charged on inventory held at the funded bar's close, not on positions opened later
  that same bar; stops trigger intrabar on low/high (theirs: close-only).
- Windows differ (theirs: last 60d live at run time; port: 2026-09-03→11-16), so this
  is a directional confirmation, not a tick-equal comparison. Next step per the
  original's own checklist: sweep `k_atr`/`er_max` on a first half only, lock, then
  evaluate once on the second half — on this engine via repeated `run_grid.py` calls.

## Caveats (from the audited source engine — do not ignore)

- **A bar is not a tick.** Fills use a conservative OHLC sweep (bull: open→low→high→close;
  bear: open→high→low→close). This is biased in *both* directions vs tick truth
  (measured +4.16 pp inflated at 0.30% spacing, −3.01 pp deflated at 0.05% spacing against
  a real aggTrades replay). Use for config comparison, **never for sizing capital**.
  Queue position ahead of your resting order is also ignored (touch = fill).
- Funding is charged on inventory held at each funded bar's close from the CSV
  `funding_rate` column (disable with `--no-funding`); spot-grid mirrors would set it off.
- Validate a config only with: >70% bars in-range, fees per fill (maker/taker as above),
  drawdown on **net** equity (realized + unrealized + funding), and PnL stability under
  nearby ranges before calling it validated.
- Leverage multiplies both inventory and liquidation risk; the stop force-close assumes
  fills at the bound price — gaps through it would fill worse live.
