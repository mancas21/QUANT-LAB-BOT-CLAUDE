# archive/ — standalone packs retired from the lab root (2026-12-10)

Material that used to sit in the lab root but is **not part of the active pipeline**.
Nothing here is discovered by `run.py` (which only globs `strategies/*.py`), imported by
`engine.py`/`live.py`/`selftest.py`, or touched by the hourly paper task. Kept as a
research record; run manually only if deliberately revived.

| File | What it was |
|---|---|
| `strategy_pack.py` | Standalone pack of 10 composable designs (S01–S10: taker-flow drift, Donchian+flow breakout, squeeze release, VWAP fade, HTF pullback, session breakout, funding fade, OI regime, liquidity sweep, vol-targeted momentum) with its own backtest engine, `evaluate_all`, walk-forward optimization and CLI. Needs taker-buy volume for true flow (falls back to a flagged proxy); S07 needs funding, S08 needs open interest — skipped when absent. Never wired into `run.py`; no canonical results were produced with it. To run: `python archive/strategy_pack.py --data <csv> [--funding f.csv] [--oi oi.csv]` from the lab root. |

The 9 first-generation single-asset strategies live separately in
`../strategies/archive/` (see its README).
