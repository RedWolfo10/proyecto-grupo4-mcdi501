# Datasets de la Sumativa 3 — S3-T1 (imputación de datos faltantes)

Estos tres archivos CSV **no se versionan** (están en `.gitignore`): se regeneran de forma
reproducible ejecutando el notebook `../s3_t1_imputacion_faltantes.ipynb` (*Restart & Run All*,
`SEED = 42`), en línea con la política de datos del repositorio (no republicar datos de Inside
Airbnb; ver `.gitignore`).

Cada archivo corresponde a una estrategia de tratamiento de los faltantes inducidos en `bedrooms`:

- `s3_bedrooms_eliminacion.csv` — eliminación de las filas con `bedrooms` faltante (listwise).
- `s3_bedrooms_imputacion_simple.csv` — imputación simple por la mediana de los casos completos.
- `s3_bedrooms_imputacion_regresion.csv` — imputación por regresión lineal múltiple
  (`accommodates`, `beds`, `log1p(price_clp)`). **Recomendado** como insumo de modelamiento.

Para generarlos: abrir el notebook y ejecutarlo de principio a fin en el `.venv` del repo.
