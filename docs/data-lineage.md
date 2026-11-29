# Procedencia y linaje de datos (MCDI501 — Airbnb)

## Fuente

Inside Airbnb, Santiago de Chile. Universo documentado en MCDI500: 18.904 anuncios. Licencia de datos CC BY 4.0; las directrices comunitarias piden no republicar los archivos. **Los CSV no se versionan** en este repositorio público.

## Capas de datos

| Capa | Contenido | Origen | Filas |
|------|-----------|--------|------:|
| `raw/` | descarga original de Inside Airbnb (si se conserva) | fuente | — |
| `interim/` | **muestra estratificada por comuna** (semilla fija) | MCDI500 `listings.csv` | ~5.106 |
| `processed/` | viviendas activas, preparación validada | MCDI500 `listings_procesado.csv` | 3.313 |
| `derived/target-high-occupancy/` | objetivo binario ≥174 | pipeline | 3.313 |
| `derived/sumativa-3-price-imputation/` | experimento de imputación (separado) | pipeline, semilla fija | — |

> El archivo heredado `data/raw/listings.csv` de MCDI500 **no es la descarga cruda**: es la muestra estratificada; por eso aquí se clasifica como `interim/`.

## Pipeline reproducible

```
Fuente Inside Airbnb → muestreo estratificado (semilla) → validación →
selección de viviendas activas → procesamiento → generación de objetivo (≥174) →
conjuntos derivados por evaluación
```

Cada paso documenta inputs, outputs, reglas, parámetros, semillas y hashes. No se modifica el dataset de origen. No se genera una nueva captura de Inside Airbnb sin decisión explícita.

## Hashes de origen (migrados desde MCDI500)

- muestra (→ interim): `e08acbb5a96d11916e70d78b968930e295c8e39ef441871e5fb1ee17aad71042`
- procesado (→ processed): `4768b63c0891bda301ae00d211d3ba42407650223c1831fc81c6f3f4d95e0590`

## Obtención de los datos

Ver `data/README.md`. Si la muestra histórica no puede re-descargarse de la fuente, se conserva en almacenamiento privado compartido por el equipo y se referencia por hash.
