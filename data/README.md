# Datos (no versionados)

Los archivos de datos **no se incluyen** en este repositorio público, por las directrices de Inside Airbnb (CC BY 4.0 con solicitud de no republicar). Se conservan hashes, procedencia y scripts de reproducción.

## Capas
- `raw/` — descarga original de Inside Airbnb, si se conserva localmente.
- `interim/` — muestra estratificada ~5.106 (de MCDI500).
- `processed/` — 3.313 viviendas activas.
- `derived/` — objetivo de alta ocupación y experimento de imputación (Sumativa 3).

## Cómo obtener los datos
1. Recuperar la muestra estratificada desde el almacenamiento privado del equipo, o regenerarla con `src/mcdi501/data/generar_muestra.py` a partir del `listings.csv.gz` de la fuente (semilla fija).
2. Colocar los archivos en la capa correspondiente.
3. Verificar los hashes en `docs/data-lineage.md`.

No subir estos CSV al repositorio público.
