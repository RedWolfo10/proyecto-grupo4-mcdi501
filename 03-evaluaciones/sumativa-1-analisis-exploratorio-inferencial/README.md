# Sumativa 1 — Análisis exploratorio e inferencial

## Objetivo

Caracterizar el conjunto de anuncios de Airbnb en Santiago y sentar la base inferencial del
proyecto: calidad de datos, estadística descriptiva, estimación con intervalos de confianza y
pruebas de hipótesis sobre el objetivo de alta ocupación.

## Enunciado y referencia

Evaluación oficial del profesor. No se republica material institucional protegido.

## Criterios de aceptación

Rúbrica de la asignatura y reglas de `docs/modeling-policy.md`.

## Contenido

- Notebooks:
  - `sumativa1_calidad_datos.ipynb` — preparación y calidad de datos.
  - `sumativa1_eda.ipynb` — análisis exploratorio (descriptiva, categóricas, bivariado).
  - `sumativa1_estimacion_ic.ipynb` — estimación puntual e intervalos de confianza (incluye la
    proporción de la variable objetivo).
  - `sumativa1_pruebas_hipotesis.ipynb` — pruebas de hipótesis.
- Evidencias:
  - `docs/hallazgos_s1.csv` — cifras de calidad trazables.
  - `data/derived/target-high-occupancy/` — objetivo binario de alta ocupación (≥ 174 noches).

## Estado de avance

Bloques técnicos completos: calidad de datos, objetivo binario, análisis exploratorio, estimación
con intervalos de confianza (medias, medianas y proporción del objetivo) y pruebas de hipótesis.
La ocupación continua se describe con la mediana (censura en 255) y no se usan como predictores las
variables derivadas de reseñas. Pendiente: informe técnico en PDF.
