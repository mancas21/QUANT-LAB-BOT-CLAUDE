# Auditoría: short de BTC — 2026-11-17 23:58 UTC

Libro: `DonchianATR_55_20_14x3.0` · BTCUSDT · 1h · paper (sin órdenes, sin claves).

## Veredicto

| | |
|---|---|
| **Ejecución** | Correcta y **idéntica al backtest**: 13 de 13 cierres con diferencia de precio `0.00000000`. |
| **Riesgo de origen** | Pequeño: 1R = **137,92 USDT** = 1,38% del equity de entrada. Ya está en **+6,8R**. |
| **Riesgo vivo** | El stop está a **+13,3%**, pero la salida normal (canal de 20 barras) está a **+0,79%**. |
| **Registro forward** | El reloj horario real empezó el **16-nov 19:05 UTC**: 1,2 días, no 6 semanas. |
| **Acción** | Ninguna. La posición está dentro de spec; no se toca a mitad de trade. |

## 1. La entrada, paso a paso

| comprobación | valor | fuente |
|---|---|---|
| barra de señal | 2026-11-12 13:00 UTC | — |
| close de la barra | 72.476,10 | `data/BTCUSDT_1h.csv` |
| mínimo previo de 55 barras | 72.691,00 | `rolling(55).min().shift(1)` |
| ¿rompe a la baja? | **sí**, 72.476,10 < 72.691,00 | — |
| open de la barra de fill | 72.476,10 (14:00) | — |
| fill con 2 bps de slip | **72.461,60478** | ledger, exacto |
| ATR(14) × 3 | 1.109,8286 | `stop_distance()` |
| stop | **73.571,43335** | ledger, exacto |
| qty | 0,124273456 BTC = 9.005 USDT | 1,00× el cash de entonces |
| fee de entrada | 3,602 USDT | ledger |

La señal es genuina (cierre por debajo del canal de 55, sin incluir la barra actual) y
el fill es el open siguiente menos slippage, como manda el motor.

## 2. Fidelidad al backtest

- **13 cierres, 13 coincidencias exactas** en precio, hora y motivo (6 stops, 7 señales).
- El backtest sobre la misma ventana reproduce este mismo trade abierto con
  `pnl +942,69` a 16-nov; el libro lo marca a `+940,86` bruto al mark de 22:00.
- El orden de eventos del replay (`funding` → señal al open → stop intrabar) es el
  mismo en `engine.py` L172-193 y en `live.py` L202-224.
- **Única diferencia, documentada**: el primer trade (7-oct 15:37) se abrió al mark
  vivo (83.238,15) y no al open de 16:00 (83.411,30), porque el libro se creó a
  media barra. Cerró en −5,41 USDT; irrelevante.

## 3. Riesgo vivo (mark 64.890,70; última barra cerrada 22:00 UTC)

| métrica | valor |
|---|---:|
| nocional | 8.064,19 USDT = **0,81×** equity |
| 1R original (qty × distancia al stop) | 137,92 USDT (1,38% del equity) |
| no realizado bruto | **+940,86** USDT (−3,60 de fee de entrada = +937,26) |
| en R | **+6,82R** |
| mejor mark del trade | +1.226,49 (close 62.592,30, 15-nov 01:00) |
| devuelto desde el máximo | −288,04 |
| si salta el stop **hoy** | trade cierra en **−141,58** → equity 8.864,41 (−1.082,44 vs hoy) |
| si cierra en el canal (65.425,50) | **+871,15** → equity 9.877,14 (−69,71 vs hoy) |
| precio de equilibrio del libro (volver a 10.000) | **64.488,83** (−0,62% desde el mark) |

Desglose: `18.011,0441 (cash) − 0,124273456 × 64.890,70 = 9.946,85`, que cuadra con
`10.000 − 1.006,84 (cerrado) + 16,44 (funding) + 940,86 − 3,60 = 9.946,86`.

## 4. Funding

16 eventos desde la entrada (00/08/16 UTC), **+4,54 USDT netos a favor** del short
(media 3,36e-05; mínimo −1,27e-05, máximo 1,00e-04). En todo el libro: +16,44.
El short cobra cuando el rate es positivo, que ha sido el caso casi siempre.

## 5. Los dos hallazgos que importan

### A. El stop no protege el beneficio, y es por diseño

El stop es **estático**: se fija al entrar (`engine.py` L169) y nunca se mueve. La
spec lo dice explícitamente (`specs/atr_donchian.md` L36: *"fill −/+ 3.0 × ATR(14)
at the signal bar"*). No es un bug de paridad: el libro hace lo mismo.

Consecuencia práctica: el stop de 73.571 es un seguro contra un cisne (+13,3%),
**no la salida normal**. La salida normal es el canal de 20 barras, que hoy está en
**65.425,50**, a +0,79% del mark. Ese es el nivel que decide el trade. Y baja cada
hora que pasa sin nuevos máximos.

### B. El "forward test" tiene 1,2 días, no 6 semanas

- `StartBoundary` de `QuantLab_PaperHourly`: **2026-11-16 14:05 −05:00 = 19:05 UTC**.
- La curva de equity del libro tiene **12 puntos** y un hueco máximo de **32 días**
  (7-oct → 8-nov → 16-nov).
- Entre el 7-oct y el 16-nov el libro avanzó con `catch_up()`, es decir, **replay
  fiel del motor**, no con un reloj forward.

El replay está verificado (13/13 cierres exactos), pero **no es evidencia
independiente**: es el backtest ejecutado por el runner paper. Lo que prueba es que
la ejecución paper reproduce el backtest, no que el edge exista en vivo. El forward
test real de este libro empieza el 16-nov a las 19:05 UTC.

## 6. Contexto del libro (no solo del trade)

| | |
|---|---:|
| trades cerrados | 13 (3 ganadores, 23%) |
| pnl cerrado | −1.006,84 |
| fees pagadas | 102,26 |
| funding neto | +16,44 |
| equity | 9.946,85 (−0,53% vs inicio) |
| mínimo | 8.999,65 (−10,0% vs inicio, 12-nov) |
| desde el mínimo | +10,5% |

Un 23% de acierto es normal en un trend follower: el resultado depende de que los
pocos ganadores sean grandes. El short actual es, de hecho, el ganador que paga el
chop: +938 no realizados frente a −1.007 realizados.

## 7. Qué vigilar

1. **Cierre 1h > 65.425,50** → salida por señal al open siguiente. Nivel móvil.
2. **73.571,43** → stop. El trade cerraría en −141,58 (no en −1.082: esa es la
   diferencia contra el equity de hoy, que incluye el beneficio abierto).
3. **00:00 UTC** → evento de funding; lo aplica el run de las 00:05 UTC.
4. Si se quisiera asegurar el beneficio, las palancas son la variación #1 de la spec
   (`exit_=10`) o un trailing stop. **Las dos son hipótesis nuevas**: necesitan su
   propia corrida y su propio forward. No se cambia la regla a mitad de trade.

## Cómo reproducir

```powershell
cd quant_lab\quant_lab
python -I -c "import json; s=json.load(open('state/DonchianATR_55_20_14x3.0_BTCUSDT_1h.json')); print(s)"
python selftest.py
```

El detalle del trade actual está en
`state/DonchianATR_55_20_14x3.0_BTCUSDT_1h_ledger.csv` (última fila `ENTER` del
12-nov 14:00) y en `paper_run.log` (última línea del libro BTC).
