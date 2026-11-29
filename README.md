# Proyecto Grupo 4 — MCDI501 (Airbnb Santiago)

Estadística Computacional para la Toma de Decisiones (MCDI501). Repositorio de entregables del Grupo 4.

Caso de aplicación: **anuncios de Airbnb en Santiago**, continuando la base trabajada en MCDI500 con autorización expresa del profesor. La estructura sigue la organización oficial de la asignatura (`jpmaidana/MCDI501-202683`): apuntes, diapositivas, evaluaciones y plantillas. El caso del profesor (Give Me Some Credit) se usa solo como referencia de material, no como dataset de este proyecto.

## Objetivo analítico

Clasificar alojamientos de **alta ocupación** (≥174 noches/año) a partir de atributos del anuncio, usando inferencia, remuestreo y modelamiento predictivo. La ocupación es **estimada**, no observada (ver `docs/modeling-policy.md`).

## Estructura

- `01-apuntes/` — notas y notebooks propios del grupo por semana.
- `02-diapositivas/` — referencias y metadatos (no se republican diapositivas institucionales).
- `03-evaluaciones/` — trabajo y entregables por evaluación (5 evaluaciones del curso).
- `04-plantillas/` — plantillas propias o referencias a las oficiales.
- `data/` — capas `raw/interim/processed/derived` (ver `docs/data-lineage.md`). Los CSV **no se versionan**.
- `src/mcdi501/` — código de preparación (`data/`), análisis (`analysis/`) y modelamiento (`modeling/`).
- `tests/` — validaciones de datos, transformaciones y reproducibilidad.
- `docs/` — procedencia, diccionario, política de modelamiento y decisiones.

## Datos

Los datos de Inside Airbnb **no se incluyen** en el repositorio (ver `data/README.md` y `docs/data-lineage.md`). Se documentan fuente, muestreo, hashes y procedimiento de obtención.

## Evaluaciones

1. Formativa 1 — EDA e inferencia.
2. Sumativa 1 — Análisis exploratorio e inferencial.
3. Formativa 2 — Modelamiento predictivo.
4. Sumativa 2 — Validación, simulación y remuestreo.
5. Sumativa 3 — Modelamiento predictivo integrado.

## Procedencia

Este repositorio se reconstruyó desde una estructura limpia, migrando selectivamente los activos de datos y preparación de MCDI500. El historial anterior se conserva en el tag `pre-reconstruccion-mcdi501`. MCDI500 permanece intacto como asignatura histórica.
