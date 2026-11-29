# Política de modelamiento (MCDI501 — Airbnb)

Reglas derivadas de la retroalimentación del profesor (`Grupo-Airbnb.pdf`). Son criterios verificables; las cifras son controles de consistencia a contrastar con los datos reales.

## Objetivo

- **Ocupación estimada**, no observada. Inside Airbnb la calcula como `2 × reseñas_12m × estadía`, con `estadía = max(3, noches_mínimas)` y **tope de 255 noches** (P-01).
- **Objetivo binario de alta ocupación: ≥174 noches/año**. Referencia: 858 de 3.313 viviendas activas (~26 %) (P-02).

## Prevención de fuga de información (P-03)

Quedan **excluidas como predictores** (directa o indirectamente), porque el objetivo se construye con ellas:
- reseñas de los últimos 12 meses, reseñas totales, reseñas por mes, reseñas del último mes;
- noches mínimas;
- ingreso estimado;
- cualquier variable derivada del análisis de texto de reseñas.

Razón: evitar que el modelo reconstruya el objetivo a partir de las variables usadas para generarlo (p. ej. reseñas/mes separa casi sola el objetivo, AUC ~0,90).

## Predictores candidatos permitidos (P-04)

Precio, comuna, capacidad, dormitorios, baños, tipo de propiedad, comodidades, puntajes de reseñas, antigüedad del anuncio, número de anuncios del anfitrión.

- **Superanfitrión (P-05)**: usar con cautela (Airbnb lo otorga en parte por estadías del último año). Evaluar inclusión con análisis de sensibilidad; no asumir independencia del objetivo.

## Calidad de datos (P-06, P-07)

- Documentar los **30 anuncios activos sin precio** excluidos (Sumativa 1).
- Faltantes numéricos mínimos: 32 en camas, 1 en dormitorios (ya imputados). Contrastar con el archivo real.

## Imputación experimental de precio — Sumativa 3 (P-08, P-09)

- Generar artificialmente **10–15 % de faltantes en el precio**, con **semilla fija**, **conservando los originales**, en un **conjunto derivado independiente** (`data/derived/sumativa-3-price-imputation/`). El dataset canónico no se modifica.
- Registrar qué observaciones se ocultaron; reproducible; evaluar la imputación contra el valor original.
- log(precio) correlaciona con capacidad (0,61), dormitorios (0,55), baños (0,55): la regresión de imputación tiene variables útiles.

## Dependencia entre observaciones (P-10)

- 3.313 viviendas de 2.241 anfitriones; uno con 52 anuncios; Santiago concentra 42 %.
- Tratar como independientes **declarando el supuesto**; incluir nº de anuncios del anfitrión como predictor; prueba de sensibilidad dejando **un anuncio por anfitrión**.

## Otros criterios

- Inversión solo como motivación; **no** afirmar rentabilidad sin costos/precio de compra (P-14).
- **Sin análisis de texto** de reseñas (P-15).
- Ocupación continua: 439 anuncios (13 %) topados en 255; describir con **mediana** (el objetivo binario no se afecta, umbral bajo el tope) (P-11).
- Muestra ~27 % por comuna → **autoponderada**, no ponderar (P-12).
- **Chi-cuadrado** objetivo × comuna, agrupando comunas pequeñas (P-13).
