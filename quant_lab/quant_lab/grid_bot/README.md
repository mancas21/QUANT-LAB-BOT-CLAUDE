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
| `selftest_grid.py` | 19 hand-computed checks (levels, modes, re-normalization, round-trip PnL, stop halt/force-close, funding sign, trailing-stop ratchet/gap/block, real-CSV load). Run first. |
| `results_grid/` | Demo runs on real data (see below). `trades.csv` is git-ignored. |

## Usage

```powershell
cd quant_lab\quant_lab\grid_bot

python selftest_grid.py        # must pass 19/19 first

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
