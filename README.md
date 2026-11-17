# QUANT-LAB-BOT-CLAUDE

Laboratorio de **validación de estrategias** para perps de crypto (BTC, ETH, SOL),
con forward test en **paper**. No es un bot de ejecución: no hay código de órdenes,
no hay API keys y no se conecta a ninguna cuenta. Solo endpoints públicos.

Pipeline: **COLLECT → SPEC → ENGINE → RANK → VERIFY (TradingView) → FORWARD (paper)**.

## Estado hoy (2026-11-17)

- La tarea `QuantLab_PaperHourly` está registrada y *Listo*: refresca los libros
  cada hora al minuto :05.
- Tres libros paper vivos, 10,000 USDT nominales cada uno:

| libro | posición | equity | vs inicio |
|---|---|---:|---:|
| BTC `DonchianATR_55_20_14x3.0` 1h | SHORT desde 12-nov (entrada 72,461.6; stop 73,571.4) | 9,946.85 | −0.53% |
| ETH `TsMom_168_vol90` 1h | FLAT | 11,324.19 | **+13.24%** |
| ETH `Breakout_ATR_55_20_14x2.0_vol1.5` 1h | FLAT | 9,808.52 | −1.91% |

*(marks de la barra cerrada de 2026-11-17 22:00 UTC)*

- Resultado canónico del backtest (34,5 meses, datos 2024-01-01 → 2026-11-16,
  9 estrategias × 9 ficheros = 81 combinaciones): **1 sola pasa las cuatro
  puertas** — `Breakout_ATR…vol1.5` en ETH 1h, **+74.9%**, MaxDD −29.9%,
  PF 1.36, 92 trades; con costes 2x sigue en +56.9% (PF 1.28, MaxDD −31.1%).
- La ventana **5m real** (primera vez que se mide de verdad) **no produce pick**:
  el único positivo es `ShortMR` en BTC con **+0.4%** (PF 1.02, 33 trades),
  52.7 pp por debajo de B&H. Los costes se comen la señal. Ver `results_5m_real/`.

## Estructura

```
quant_lab/quant_lab/            <- runtime (ruta absoluta usada por la tarea; NO mover)
  engine.py                     backtester: fill al next open, fees+slippage, stops intrabar, funding
  selftest.py                   12 checks de honestidad del motor
  run.py                        grid estrategia x datos -> report.md / results.csv / trades.csv
  fetch_binance.py              descarga klines + funding públicos a data/
  live.py                       runner paper (barras cerradas, replay tras downtime, sin órdenes)
  strategy_pack.py              10 diseños componibles (S01..S10) con walk-forward
  strategies/                   una estrategia por fichero (9 en total)
  specs/                        spec pre-registrada por estrategia (antes de ver resultados)
  pine/                         plantilla Pine v6 para verificar en TradingView
  data/                         9 CSV: BTC/ETH/SOL x 1h/15m/5m, 2024-01-01 -> 2026-11-16 (~80 MB)
  data_snapshots/               copia pre-refresco + MANIFEST_SHA256 (los CSV van ignorados)
  state/                        posición, ledger y equity de los 3 libros paper
  results/                      CANÓNICO 17-nov (81 filas, 1 pick)
  results_stress/               CANÓNICO 17-nov a costes 2x (8+4 bps)
  results_5m_real/              corrida SOLO 5m (17-nov): ningún pick
  results_archive/              corridas superadas, con fecha (ver su README)
  demo_data/ demo_results/      corrida de ejemplo sobre datos sintéticos
  REVIEW_2026-11-17.md          revisión: hallazgos, verificación y cambios
  AUDIT_BTC_SHORT_2026-11-17.md  auditoría del short vivo de BTC (paridad, riesgo, forward)
  AUDIT.md                      auditoría de arquitectura y matemática (7-oct + addendum 8-nov)
  README.md                     guía del laboratorio (inglés)
_SPEC_TEMPLATE.md               plantilla de spec (copia idéntica de specs/_SPEC_TEMPLATE.md)
.zcodeignore                    exclusiones del workspace
.gitignore                      datos, trades, state y logs fuera de git
```

## Cómo se usa

```powershell
cd quant_lab\quant_lab

python selftest.py                       # primero: el motor tiene que pasar 12/12

# backtest sobre los CSV ya descargados
python run.py --data data --strategies strategies --out results --fee-bps 4 --slip-bps 2 --rank-by calmar

# refrescar datos (público, sin claves): meses cerrados + cola diaria del mes en curso
python fetch_binance.py --symbols BTCUSDT ETHUSDT SOLUSDT --timeframes 1h 15m 5m `
                        --start 2024-01 --end 2026-10 --daily-through 2026-11-16 --out data

# un pase paper manual
python live.py --strategy strategies/atr_donchian.py --symbol BTCUSDT --tf 1h

# reinstalar la tarea horaria
powershell -NoProfile -ExecutionPolicy Bypass -File setup_task.ps1
```

Las cuatro puertas de un "top pick": gana dinero, bate buy-and-hold, ≥30 trades
y positivo en 2 de 3 tercios temporales.

## Datos y versiones

- **Klines**: vault público de Binance (`data.binance.vision`). Los meses cerrados
  vienen de los zips mensuales; el mes en curso se completa con zips **diarios**
  (`--daily-through`), nunca con la vela de hoy sin cerrar.
- **Funding del mes en curso**: el vault no publica funding diario ni el mes sin
  cerrar, así que la cola se rellena desde `fapi/v1/fundingRate` (público, sin
  clave) paginando por `fundingTime`. Es el mismo tipo que cobró el exchange.
- El refresco del 17-nov dejó los 9 CSV en **2024-01-01 → 2026-11-16**, sin
  huecos, sin duplicados y sin NaN (`data_report()` = 0 en todo). La copia
  anterior está en `data_snapshots/pre_refresh_2026-11-17/` con su manifiesto
  sha256; los CSV están ignorados por git, el manifiesto no.
- **Git**: repo inicializado en `main` el 17-nov con identidad local
  (`quant-lab <quant-lab@localhost>`), sin tocar la config global. El primer
  commit no incluye datos, `trades.csv`, `state/` ni logs (1,2 MB en 58 ficheros).
- Reproducibilidad: truncando los datos nuevos al 31-oct, el pick vuelve a dar
  **+80.98% / PF 1.40 / 90 trades / DD −27.46%**, exactamente el número del
  8-nov. El −6,1 pp del número nuevo es la cola 1-16 nov, no una regresión.

## Límites conocidos (no ignorarlos)

- Datos de barras: si una barra toca stop y objetivo, el orden real es desconocido.
- OHLCV no puede testear order-flow (footprint, DOM, CVD): hace falta tick o L2.
- El funding solo se modela si el CSV trae `funding_rate`.
- El slippage es un supuesto plano; por eso existe la corrida a costes 2x.
- Sin modelo de liquidación: usar leverage ≤ 1 hasta que exista.
- El pick canónico es 1 de ~81 combinaciones: hay sesgo de selección múltiple.
  El árbitro es el forward paper, no el backtest.

## Cuidado al mover cosas

`run_paper_books.cmd`, `run_paper_books.vbs` y `setup_task.ps1` llevan la ruta
absoluta `C:\Users\Lenovo\Downloads\QUANT-LAB-BOT-CLAUDE\quant_lab\quant_lab`.
Si se cambia de sitio el repo, hay que editar los tres y volver a registrar la
tarea; si no, el libro paper deja de avanzar en silencio.
