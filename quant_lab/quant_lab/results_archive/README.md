# Resultados archivados

Cada corrida quedó **superada** por otra posterior. Se conservan íntegras, sin
borrar nada, porque son el registro de las decisiones de cada semana.

Canónico actual: `../results/` + `../results_stress/` (17-nov, datos
2024-01-01 → 2026-11-16, 9 estrategias × 9 ficheros = 81 filas, 1 pick).

| carpeta | fecha | datos | filas | costes | top pick |
|---|---|---|---:|---|---|
| `2026-10-07_15m_baseline` | 07-oct | 7 ficheros, hasta 30-sep | 28 | 4+2 bps | ninguno |
| `2026-10-07_15m_stress` | 07-oct | 7 ficheros, hasta 30-sep | 28 | 8+4 bps | ninguno |
| `2026-10-07_5m_DUPLICATE_of_15m_baseline` | 07-oct | 7 ficheros, hasta 30-sep | 28 | 4+2 bps | ninguno |
| `2026-10-07_new_strategies` | 07-oct | 7 ficheros, hasta 30-sep | 63 | 4+2 bps | ninguno |
| `2026-10-13_fixed` | 13-oct | 9 ficheros, hasta 30-sep | 81 | 4+2 bps | `Breakout_ATR...vol1.5` ETH 1h, +93.6% |
| `2026-11-08_canonical` | 08-nov | 9 ficheros, hasta 31-oct | 81 | 4+2 bps | `Breakout_ATR...vol1.5` ETH 1h, +81.0% |
| `2026-11-08_canonical_stress` | 08-nov | 9 ficheros, hasta 31-oct | 81 | 8+4 bps | idem, +62.7% |

## Aviso importante sobre `2026-10-07_5m_DUPLICATE_of_15m_baseline`

No es una corrida de 5 minutos. Es **byte-idéntica** a
`2026-10-07_15m_baseline`. Comprobado por sha256 de los tres ficheros:

```
results.csv  53250D16F7F5BA33...
trades.csv   8FBD0DB8B16CFE4C...
report.md    1942AE144D1FE193...
```

Su propio `report.md` lista ficheros de 15m, 1h y 5m, así que tampoco es una
corrida "solo 5m": es la misma tanda de 7 ficheros copiada. Durante dos semanas
ese directorio hizo creer que existía una medición de 5m que nunca se había
hecho. La primera corrida real de 5m es `../results_5m_real/` (17-nov) y **no
produce ningún pick**.

## Por qué el pick baja de +93.6% a +81.0% a +74.9%

No se contradicen: es la misma estrategia sobre ventanas cada vez más largas.

| corrida | datos hasta | retorno | PF | trades | MaxDD |
|---|---|---:|---:|---:|---:|
| `2026-10-13_fixed` | 2026-09-30 | +93.6% | — | — | — |
| `2026-11-08_canonical` | 2026-10-31 | +81.0% | 1.40 | 90 | −27.5% |
| `../results/` | 2026-11-16 | +74.9% | 1.36 | 92 | −29.9% |

Septiembre fue un mes alcista para ETH; octubre (−16%) y la primera mitad de
noviembre le quitaron 6,1 pp al retorno y 2,4 pp al drawdown. Truncando los datos
nuevos al 31-oct se reproduce +80.98%, así que la caída es del mercado, no del
motor ni de los datos.
