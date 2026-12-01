# Sumativa 1 — Análisis exploratorio e inferencial

## Objetivo

(Pendiente de desarrollar según la metodología de 5 pasos.)

## Enunciado y referencia

Referencia a la evaluación oficial del profesor. No se republica material institucional protegido.

## Criterios de aceptación

Ver rúbrica de la asignatura y `docs/modeling-policy.md` para las reglas aplicables.

## Contenido

- Notebook(s):
  - `sumativa1_calidad_datos.ipynb` — punto 1 (preparación y calidad de datos, S1-T1).
  - `sumativa1_eda.ipynb` — punto 2 (análisis exploratorio de datos, S1-T2).
  - `sumativa1_estimacion_ic.ipynb` — punto 3 (estimación puntual e IC 95%, S1-T3).
- Informe: _por crear_ (S1-T5)
- Evidencias/figuras:
  - `docs/hallazgos_s1.csv` — cifras de calidad trazables.
  - `data/derived/target-high-occupancy/` — objetivo binario ≥174 (S1-T0).

## Estado de avance

En desarrollo. Entregados: **calidad de datos** (punto 1, S1-T1), **objetivo binario ≥174** (S1-T0)
y **EDA** (punto 2, S1-T2): descriptiva numérica (mediana principal, precio en log) y categórica
(frecuencias), bivariado (Spearman entre predictores y asociación con la ocupación estimada), con
interpretación contextual. Respeta P-11 (mediana) y P-03 (sin variables de fuga como ejes).
Pendientes: estimación e IC (S1-T3), pruebas de hipótesis (S1-T4) e informe (S1-T5).
