# Proyecto Grupo 4 — MCDI501 (Airbnb Santiago)

Estadística Computacional para la Toma de Decisiones (MCDI501). Repositorio de entregables del Grupo 4.

Caso de aplicación: **anuncios de Airbnb en Santiago**, continuando la base trabajada en MCDI500 con
autorización del profesor. La estructura sigue la organización oficial de la asignatura
(`jpmaidana/MCDI501-202683`).

## Objetivo analítico

Clasificar alojamientos de **alta ocupación** (≥ 174 noches/año) a partir de atributos del anuncio,
usando inferencia, remuestreo y modelamiento predictivo. La ocupación es **estimada**, no observada.

## Estructura

- `01-apuntes/`, `02-diapositivas/`, `04-plantillas/` — carpetas de la estructura del curso.
- `03-evaluaciones/` — trabajo y entregables por evaluación.
- `data/` — capas `raw/interim/processed/derived`. Los CSV de Inside Airbnb **no se versionan**
  (licencia CC BY 4.0); se versiona una versión ofuscada y publicable del procesado, verificada por
  hash. La documentación de procedencia y las reglas de modelamiento se mantienen fuera del
  repositorio público.
- `src/mcdi501/` — código de preparación y análisis.
- `tests/` — pruebas de datos y reproducibilidad.

## Reproducibilidad

```
pip install -r requirements.txt
```

Cada notebook de `03-evaluaciones/` corre de principio a fin (Restart & Run All) y verifica por hash
la integridad del conjunto de datos de entrada.

## Evaluaciones

1. Formativa 1 — EDA e inferencia.
2. Sumativa 1 — Análisis exploratorio e inferencial.
3. Formativa 2 — Modelamiento predictivo.
4. Sumativa 2 — Validación, simulación y remuestreo.
5. Sumativa 3 — Modelamiento predictivo integrado.
