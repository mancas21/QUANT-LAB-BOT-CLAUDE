# QUANT LAB — Architecture & Math Audit (2026-10-07)

Auditor scope: engine correctness, execution model, cost/funding math, risk controls,
data pipeline, and operational readiness. Everything below was verified by running code,
not by reading alone.

## Verdict

**The engine math is sound.** The execution model (signal at bar close → fill at next
bar open → costs on every fill → intrabar stops with gap handling → funding on carried
positions) is internally consistent and matched independent recomputation to machine
precision on real market data. The architecture is a *research lab*, correctly refusing
to place orders; the missing production piece was a live forward-test runner, which this
audit added (`live.py`, paper-only).

**The honest headline result:** every textbook strategy tested (SMA cross, Donchian,
ATR-stopped Donchian, TS momentum) **loses money on real BTC/ETH/SOL perp data at
realistic costs**, and loses more at 2x costs. That is the engine doing its job.

## Verification performed

| # | Property | Method | Result |
|---|---|---|---|
| 1 | No look-ahead in fills (signal bar k, fill open of k+1) | selftest check 2 | PASS |
| 2 | Fee+slippage round-trip matches closed form | selftest check 3 (exact to 1e-9) | PASS |
| 3 | Intrabar stop exits at stop price; gap-through fills at open | selftest checks 4–5 | PASS |
| 4 | Higher costs strictly reduce final equity | selftest check 6 | PASS |
| 5 | Look-ahead detector catches `shift(-1)` cheats, passes honest strategies | selftest checks 7 | PASS |
| 6 | Null test: random positions lose on average after costs | selftest check 8 (40 seeds) | PASS |
| 7 | Funding: long pays `qty·close·rate`, short receives it | selftest checks 9 (added this audit) | PASS |
| 8 | Engine PnL on REAL data reproducible from raw CSV | independent recompute of Donchian BTC trade incl. 5 funding events | exact match |
| 9 | Stress: 2x costs degrade every result monotonically | `results_stress/` vs `results/` | confirmed |
| 10 | Engine runs on pandas 3.0.5 / numpy 2.4.6 | full selftest + pipeline | PASS |

## Findings and dispositions

| # | Severity | Finding | Disposition |
|---|---|---|---|
| 1 | Medium | `load_ohlcv` misparsed timestamps stored as strings (common in exchange exports) and pre-2025 ms vs 2025+ µs epochs from Binance vault files | **Fixed**: numeric coercion + s/ms/µs unit detection |
| 2 | Medium | Funding path had no closed-form test | **Fixed**: two selftest checks added (12/12 now pass) |
| 3 | Low | Duplicate timestamps silently dropped | **Fixed**: count now reported in the data section |
| 4 | Low | `stop_distance()` contract (value at the *signal* bar, unshifted) easy to violate by double-shifting | **Fixed**: contract spelled out in `Strategy` docstring |
| 5 | Low | Fractional target positions silently collapsed to sign (0.5 ≡ 1.0) | Documented in `Strategy` docstring |
| 6 | Low | Look-ahead detector samples 8 bars on the first data file only — a smoke test, not a proof | Documented; keep as gate, not guarantee |
| 7 | Info | Sharpe includes zero-return flat bars (calendar-time Sharpe — honest for a book that is flat, deflates vs trading-time Sharpe) | Left as is |
| 8 | Info | No liquidation modelling: with leverage, cash goes negative and equity can pass through zero | Documented in README; use leverage ≤ 1 until liquidation logic exists |
| 9 | Info | Flat slippage on stop fills is optimistic (real stops slip more in thin books) | 2x-cost stress run is the standard practice here |
| 10 | Info | Funding is charged on the exit bar when the position is open at bar start — conservative by up to one bar vs Binance's exact settlement instant | Accepted (conservative direction) |
| 11 | Info | `run.py` look-ahead gate runs per-strategy on the first data file only | Accepted for cost; a cheat is time-invariant in practice |

## What is now running (put to work)

1. **Real data pipeline** — `fetch_binance.py`: BTC/ETH/SOL USDT-M perps, 1h (33 months,
   24,096 bars each) + BTC 15m (96,384 bars), with 3,012 funding events per symbol merged
   onto the containing bars. Zero gaps, zero bad bars.
2. **Real strategies + specs** — `strategies/atr_donchian.py` (exercises `stop_distance`),
   `strategies/ts_momentum.py` (funding-aware shorts, vol filter), each with a spec in
   `specs/` written before results were seen.
3. **Baseline + stress results** — `results/report.md`, `results_stress/report.md`.
4. **Live paper runner** — `live.py`: follows a strategy on closed bars from Binance
   public endpoints, paper-fills at mark with fee/slippage, monitors stops every poll,
   applies funding only to events after entry, keeps JSON state + trade ledger + equity
   curve in `state/`. **Contains no order-placement code and needs no API keys.**
   Currently live on BTC (DonchianATR) and ETH (TsMom).

## Reading the results like a quant

- Round trip costs 12 bps at defaults. SMA 20/50 on BTC 1h traded 553 times in 33 months
  → ~660+ bps of pure cost drag, before any edge. Churn, not signal, is the killer at 1h/15m.
- Trend strategies show 25–35% win rates with PF < 1: the right tail is not fat enough
  at these frequencies/costs on this window. That matches the literature.
- No "top pick" passed the four gates (profitable, beats B&H, ≥30 trades, 2/3 slices).
  That is the correct outcome for placeholder strategies and is exactly what the pipeline
  is designed to reveal before money is at risk.

## Path forward (in order)

1. Forward-test the current paper books for ≥ 4 weeks; compare paper fills vs the
   backtest's assumptions bar by bar.
2. Only then consider: maker-only execution (lower fee tier), higher timeframes / slower
   signals (fewer round trips), and per-strategy regime filters — each one change at a
   time, re-run baseline + stress.
3. Add liquidation modelling before any leveraged deployment; add measured (not assumed)
   slippage from live paper fills.
4. Never scale size on the strength of the backtest alone — the null test shows 30/40
   random books beat B&H by luck.

---

# Addendum 2026-11-08 — informe mensual, replay de paper books, y auditoría del top pick

## 1. live.py endurecido (hallazgos de la primera resincronización tras 32 días sin poll)

| # | Severidad | Hallazgo | Disposición |
|---|---|---|---|
| 12 | Alta | Un resume tras downtime cobraba TODOS los eventos de funding pendientes al mark de HOY (método incorrecto) | **Fix**: `catch_up()` re-repite las barras perdidas con semántica exacta del engine (funding al close histórico, stops intrabar, flips en opens, regla `blocked`) |
| 13 | Alta | Ledger CSV con esquemas distintos por tipo de evento (ENTER/EXIT/FUNDING) → filas ragged, CSV inservible para pandas | **Fix**: esquema único de 11 columnas + reparación de los 2 ledgers existentes |
| 14 | Media | Replay con warmup truncado: señales de barras antiguas calculadas con ~227 barras de historia (ventana vol de TsMom = 720) → 1 salida espuria en el libro ETH | **Fix**: warmup 1000→1500 (clamp por mercado); documentado el límite de fidelidad (downtime < warmup − lookback máximo) |
| 15 | Baja | `new_funding_events` con limit=5 perdía eventos en resumes largos | **Fix**: startTime + limit=1000 |

Verificación aritmética de ambos libros contra sus ledgers reconcilia **exactamente**
(BTC flat: 10,000 − 874.37 + 11.90 = 9,137.53; ETH short abierto: 9,132.51 cash + 33.03 no realizado = 9,165.54).

## 2. Resultado del forward test paper (2026-10-07 → 2026-11-08, 32 días, reconstruido por replay)

| Libro | Trades | Aciertos | PnL realizado | Funding | Equity | Ret mes | Nota |
|---|---|---|---|---|---|---|---|
| DonchianATR BTC 1h | 12 | 3 | −874.37 | +11.90 | 9,137.53 | **−8.6%** | 7 de 12 salidas por stop en whipsaw |
| TsMom ETH 1h | 26 | 6 | −889.64 | +22.16 | 9,165.54 | **−8.3%** | churn alto (26 idas y vueltas) |

Consistente con el veredicto del backtest (PF<1 por churn): el mes bajista no los salvó
porque los stops y flips se los comieron. El pipeline dijo que no confiáramos en ellos;
el forward test lo confirma.

## 3. Dataset y pipeline actualizados

- Datos refrescados a 2026-10-31 (34 meses): BTC/ETH/SOL 1h (24,816 barras c/u) + 15m/5m
  (los 5m/15m de ETH/SOL añadidos por la sesión del 13-oct). Funding 3,102 eventos/símbolo.
- Octubre 2026 fue bajista fuerte: BTC −9%, ETH −16%, SOL −19% → B&H: BTC +83.0%, ETH −1.4%, SOL −6.3%.
- Pipeline re-coriendo (baseline + stress 2x) con las 7 estrategias × 10 archivos.

## 4. Auditoría del nuevo top pick: Breakout_ATR_55_20_14x2.0_vol1.5 en ETHUSDT 1h

La sesión del 13-oct añadió 5 estrategias con specs (breakout_atr, mean_revert,
momentum_trend, short_meanrev, vol_adapt). La única que pasa las cuatro puertas:

- Baseline: **+81.0%**, MaxDD −27.5%, PF 1.40, 90 trades, vs B&H +82.4pp, sin flags.
- Stress 2x costos: **+62.7%**, PF 1.31 — sigue siendo el #1; baja sensibilidad a costos (90 trades).
- 90 trades repartidos en los 34 meses (1–5/mes, sin tramo de suerte).
- Código auditado: canales `.shift(1)`, filtro vol ATR-vs-ATR causal, `stop_distance`
  sin shift (contrato correcto), detector de look-ahead OK.
- **Verificación independiente a precisión de máquina**: trade #20 recomputado desde el
  CSV crudo (fills con slippage, ambos fees, funding firmado, denominador compuesto
  `eq_entry=12,941.12`) → pnl y ret match exacto. (Nota: mi primer intento "falló" por
  un error de signo MÍO en el término funding; el engine estaba en lo correcto.)

**Advertencia de selección**: es 1 pick de ~70 combinaciones estrategia×archivo — puede
ser suerte (sesgo de selección múltiple). Por eso se abrió libro paper hoy para
Breakout_ATR ETH 1h: el forward test de ≥4 semanas es el árbitro. No escalar tamaño
basándose solo en el backtest.

## 5. Estado operativo

- Libros paper activos: BTC DonchianATR (FLAT), ETH TsMom (SHORT desde 2026-11-07),
  ETH BreakoutATR (FLAT, nuevo). `state/` con JSON + ledger + equity curve.
- Recordatorio operativo: en Windows el modo `--loop` requiere la terminal abierta o
  Programador de tareas; sin ello, el runner solo avanza cuando se ejecuta a mano
  (el replay hace que eso sea seguro y fiel).
