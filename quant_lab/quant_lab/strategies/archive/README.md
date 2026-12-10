# Strategies archive — retired 2026-12-10

These 9 strategies were the first generation of the quant_lab pipeline. They are
**no longer part of the active pipeline**: `run.py` discovers strategies with a
non-recursive `glob("*.py")` over `strategies/`, so anything in this `archive/`
subfolder is ignored automatically. They are kept here as a research record so the
results, specs and lessons stay reproducible.

To bring one back temporarily, copy its `.py` up to `strategies/` (and its spec from
`specs/archive/` to `specs/`) and run `run.py` / `live.py` as before.

## The 9 retired strategies

| # | File | Strategy (`label()`) | Family | Long/Short | Stop |
|---|------|---------------------|--------|-----------|------|
| 1 | `example_strategies.py` | `SMA_cross_20_50` + `Donchian_20_10` | placeholders (engine plumbing tests) | both / long-only | none / 3% |
| 2 | `atr_donchian.py` | `DonchianATR_55_20_14x3.0` | trend breakout | long+short | 3.0×ATR(14) |
| 3 | `breakout_atr.py` | `Breakout_ATR_55_20_14x2.0_vol1.5` | breakout + vol-expansion filter | long+short | 2.0×ATR(14) |
| 4 | `mean_revert.py` | `MeanRevert_BB_20_2.0_5` | Bollinger mean reversion + time stop | long+short | 3.0×ATR(14) |
| 5 | `momentum_trend.py` | `MomTrend_12_26_50_3` | MACD cross + MA regime filter | long+short | 3.0×ATR(14) |
| 6 | `short_meanrev.py` | `ShortMR_8_21_0.03_0.01` | short-horizon EMA deviation fade | long+short | 1% fixed |
| 7 | `ts_momentum.py` | `TsMom_168_vol90` | time-series momentum + vol cap | long+short | none |
| 8 | `vol_adapt.py` | `VolAdapt_20_2.0_720_80` | band mean reversion in calm-vol regime | long+short | 3.0×ATR(14) |

(`example_strategies.py` exports 2 placeholder strategies, hence 9 total across the
8 files. It is still imported by `selftest.py` to verify the look-ahead detector, so
its import path in `selftest.py` points here.)

## Canonical results at retirement (2026-11-17 data, 2024-01-01 → 2026-11-16)

81 combinations (9 strategies × 9 data files), costs 4 bps fee + 2 bps slippage.

- **Top pick (1 of 81):** `Breakout_ATR_55_20_14x2.0_vol1.5` on ETHUSDT 1h
  - Baseline: **+74.9%**, MaxDD −29.9%, PF 1.36, 92 trades, win 32.6%
  - Stress 2x costs: +56.9%, PF 1.28, MaxDD −31.1%
  - Beats B&H by +95.3 pp; Calmar 2.51
- **5m real run:** no pick. Only positive: `ShortMR_8_21_0.03_0.01` BTC +0.4% (PF 1.02,
  33 trades) — 52.7 pp below B&H. Costs eat the signal.
- Every textbook strategy loses money at 1h with realistic costs. The null test
  (40 random books, 30/40 beat B&H by luck) is why the forward paper test is the
  arbiter, not the backtest.

Full record: `../../results/report.md`, `../../results_stress/report.md`,
`../../results_5m_real/report.md`, `../../AUDIT.md`, `../../REVIEW_2026-11-17.md`,
`../../AUDIT_BTC_SHORT_2026-11-17.md`.

## Specs

The matching pre-registered specs live in `../../specs/archive/` (same filenames,
`.md`). `_SPEC_TEMPLATE.md` stays in `specs/` because new strategies must copy it.

## Why retire them

A 20-strategy multi-pair import was tried on 2026-12-10 and removed the same day; the
active pipeline is currently empty (see the root README). The engine, selftest, data
pipeline, and paper runner are unchanged and remain the arbiter. These files are kept
only so old results stay reproducible and the bug histories (v1 regressions noted in
each file's docstring) stay on record.
