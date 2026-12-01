# Objetivo binario de alta ocupación (target-high-occupancy)

Artefacto derivado de la Sumativa 1 (MCDI501). Generado por
`src/mcdi501/data/objetivo_s1.py` a partir de `data/processed/listings_procesado_publicable.csv`.

## Regla

`alta_ocupacion = (estimated_occupancy_l365d >= 174)` — umbral del proyecto (P-02).

## Cifra de control

**858 positivos de 3.313 (25,9 %)**. El generador falla si no se reproduce esta cifra.

## Columnas (`target_high_occupancy.csv`)

| columna | tipo | nota |
|---|---|---|
| `id` | str (seudónimo) | join con el procesado |
| `alta_ocupacion` | int 0/1 | objetivo binario |
| `estimated_occupancy_l365d` | int | **solo trazabilidad**, NO predictor (P-03) |

- SHA-256: `c3efe990693abdaf0cf9f21a498a31e50191e2f19d29e500ee30cfc0eebc8248`
- Finales de línea LF (ver `.gitattributes`); reproducible byte a byte.

## Notas

- **P-11:** el umbral 174 está por debajo del tope de censura de la ocupación (255), por lo que el
  objetivo binario NO se ve afectado por la censura.
- **P-03:** ni el objetivo ni la ocupación estimada (ni los conteos de reseñas que la originan) se
  usan como predictores en el modelamiento. La ocupación se conserva aquí solo para auditar el corte.

## Regenerar

```
python -m mcdi501.data.objetivo_s1
```
