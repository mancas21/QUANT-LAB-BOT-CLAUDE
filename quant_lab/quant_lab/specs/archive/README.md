# Specs archive — retired 2026-12-10

Pre-registered specs for the 9 first-generation strategies, moved here when those
strategies were retired from the active pipeline (see `../../strategies/archive/`).

They are kept because each spec records what was believed BEFORE results were seen,
plus the v1 bug histories ("do not regress" notes). New strategies must copy
`../_SPEC_TEMPLATE.md`, not anything here.

| Spec | Matching strategy |
|---|---|
| `atr_donchian.md` | `strategies/archive/atr_donchian.py` |
| `breakout_atr.md` | `strategies/archive/breakout_atr.py` |
| `mean_revert.md` | `strategies/archive/mean_revert.py` |
| `momentum_trend.md` | `strategies/archive/momentum_trend.py` |
| `short_meanrev.md` | `strategies/archive/short_meanrev.py` |
| `ts_momentum.md` | `strategies/archive/ts_momentum.py` |
| `vol_adapt.md` | `strategies/archive/vol_adapt.py` |

(`example_strategies.py` placeholders had no dedicated spec — they were engine
plumbing tests.)
