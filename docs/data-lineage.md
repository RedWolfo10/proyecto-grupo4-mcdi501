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
- procesado publicable (→ processed, versionado): `4748308320625a2f7c61214b5488f3433b9b35183d85ebf34522781e136c1c1d`
- objetivo binario (→ derived/target-high-occupancy, versionado): `c3efe990693abdaf0cf9f21a498a31e50191e2f19d29e500ee30cfc0eebc8248`

## Versión publicable del procesado

`data/processed/listings_procesado_publicable.csv` es la **única capa de datos versionada** en el
repositorio (el resto sigue sin versionarse por licencia CC BY 4.0 de Inside Airbnb). Se deriva de
`listings_procesado.csv` con `src/mcdi501/data/generar_publicable.py`, que ofusca para publicación:
el identificador del anuncio (`id`) pasa a un seudónimo estable (SHA-256 truncado) y las coordenadas
(`latitude`/`longitude`) se redondean a 2 decimales (~1 km). El `host_id` ya venía seudonimizado desde
MCDI500. Decisión del equipo: DEC-MCDI501-002 (repo metodológico). 3.313 filas × 64 columnas.

## Obtención de los datos

Ver `data/README.md`. Si la muestra histórica no puede re-descargarse de la fuente, se conserva en almacenamiento privado compartido por el equipo y se referencia por hash.
