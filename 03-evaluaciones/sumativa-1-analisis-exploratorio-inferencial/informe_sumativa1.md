# Informe técnico de avance — Sumativa 1

**Universidad Andrés Bello — Magíster en Ciencia de Datos e Inteligencia Artificial**
**MCDI501 — Estadística Computacional para la Toma de Decisiones** · Curso MCDI501.202683.1530.EL.ON
**Título:** Caracterización e inferencia preliminar sobre la alta ocupación de alojamientos de Airbnb en Santiago
**Integrantes:** Alfredo Valenzuela · Mauricio Martínez · María Laura Lanosa
**Docente:** Jean Paul Maidana González
**Fecha:** 2026-12-02 · Santiago de Chile
**Repositorio:** https://github.com/RedWolfo10/proyecto-grupo4-mcdi501

---

## Índice

1. Introducción al problema
2. Preparación y calidad de datos
3. Análisis exploratorio de datos
4. Estimación puntual e intervalos de confianza
5. Pruebas de hipótesis
6. Interpretación preliminar y próximos pasos
7. Control de cambios
8. Bibliografía

> El índice se regenera a partir de los encabezados; no se edita a mano.

---

## 1. Introducción al problema

El proyecto analiza anuncios de Airbnb en Santiago de Chile con el objetivo de caracterizar y, más
adelante, clasificar los alojamientos de **alta ocupación**. La ocupación no es un dato observado:
Inside Airbnb la **estima** a partir de las reseñas, con un tope de 255 noches al año. Definimos el
objetivo binario de alta ocupación como una ocupación estimada de **174 noches o más**. Este informe
reporta el avance de la fase exploratoria e inferencial sobre una captura transversal de 3.313
viviendas activas.

## 2. Preparación y calidad de datos

Se trabajó sobre el conjunto procesado de **3.313 viviendas activas y 64 variables**, cuya integridad
se verificó por hash antes del análisis (reproducibilidad). No se reimputaron valores: la preparación
previa ya había tratado los faltantes, y aquí solo se verificó y documentó la calidad.

- No se observan faltantes en las variables de análisis (`price_clp`, `accommodates`, `bedrooms`,
  `estimated_occupancy_l365d`, entre otras).
- Las variables se clasificaron por **tipo estadístico** (nominal, binaria, discreta, continua), no
  por tipo de dato de programación.
- Se marcaron como **no utilizables como predictores** las variables derivadas de reseñas
  (reseñas por mes, reseñas del último año, noches mínimas, ingreso estimado), porque intervienen en
  la construcción del objetivo (prevención de fuga de información).
- La preparación previa documentó la exclusión de los 30 anuncios activos sin precio.

**Tabla 1.** Clasificación de variables por tipo estadístico y uso. Fuente: `sumativa1_calidad_datos.ipynb`.

| variable | dtype | rol | únicos | % nulos | uso |
|---|---|---|---|---|---|
| `id` | str | identificador | 3313 | 0.0 | identificador |
| `host_id` | str | alta cardinalidad | 2241 | 0.0 | identificador |
| `neighbourhood_cleansed` | str | nominal (comuna) | 26 | 0.0 | predictor permitido (P-04) |
| `room_type` | str | nominal | 1 | 0.0 | predictor permitido (P-04) |
| `host_is_superhost` | str | binaria | 2 | 0.0 | predictor permitido (P-04) |
| `accommodates` | int64 | discreta | 16 | 0.0 | predictor permitido (P-04) |
| `bedrooms` | float64 | discreta | 9 | 0.0 | predictor permitido (P-04) |
| `banos_numero` | float64 | continua | 11 | 0.0 | predictor permitido (P-04) |
| `price_clp` | float64 | continua | 2467 | 0.0 | predictor permitido (P-04) |
| `estimated_occupancy_l365d` | int64 | discreta | 69 | 0.0 | objetivo |
| `review_scores_rating` | float64 | continua | 97 | 0.0 | predictor permitido (P-04) |
| `reviews_per_month` | float64 | continua | 734 | 0.0 | insumo del objetivo (P-03) |
| `number_of_reviews_ltm` | int64 | discreta | 125 | 0.0 | insumo del objetivo (P-03) |
| `minimum_nights` | float64 | discreta | 21 | 0.0 | insumo del objetivo (P-03) |
| `estimated_revenue_l365d` | float64 | continua | 3015 | 0.0 | insumo del objetivo (P-03) |
| `calculated_host_listings_count` | int64 | discreta | 53 | 0.0 | predictor permitido (P-04) |

## 3. Análisis exploratorio de datos

La descripción de las variables continuas usa la **mediana** como medida principal, porque la
ocupación está censurada en 255 noches y el precio es muy asimétrico; la media se reporta como
referencia.

- **Precio por noche:** fuertemente asimétrico (asimetría ≈ 55; curtosis en exceso ≈ 3.135), con un
  máximo de 37.034.022 CLP que se conserva como observación. Mediana ≈ 59.950 CLP; media ≈ 98.274 CLP.
- **Ocupación estimada:** mediana 84 noches frente a media 107; 439 anuncios (13 %) en el tope de 255.
- **Oferta:** concentrada en pocas comunas (Santiago ≈ 42 %, seguida de Las Condes y Providencia);
  predominan las unidades completas; alrededor del 57 % de los anfitriones son Superhost.
- **Relaciones (Spearman):** capacidad, dormitorios y baños están fuertemente asociadas entre sí
  (0,65–0,79); el precio sube con el tamaño (0,48–0,51); la asociación de los atributos con la
  ocupación estimada es débil.

**Figura 1.** Distribución del precio (escala logarítmica) y de la ocupación. Fuente: `sumativa1_eda.ipynb`.
**Figura 2.** Matriz de correlación de Spearman entre predictores. Fuente: `sumativa1_eda.ipynb`.


## 4. Estimación puntual e intervalos de confianza

Se estimaron cinco variables numéricas con intervalos de confianza al 95 %. Para las variables
acotadas y aproximadamente simétricas se usó la media con intervalo por *t* de Student; para el
precio y la ocupación, asimétricos, la mediana con intervalo por *bootstrap* (semilla 42, 10.000
remuestras). Además se estimó la **proporción** de la variable objetivo.

**Tabla 2.** Estimaciones puntuales e IC 95%. Fuente: `sumativa1_estimacion_ic.ipynb`.

| Variable | Estimación | IC 95% | Método | n |
|---|---|---|---|---|
| Capacidad (accommodates) | 3,40 | [3,35; 3,46] | media + t | 3.313 |
| Puntaje de reseñas | 4,81 | [4,80; 4,82] | media + t | 3.313 |
| Nº de comodidades | 34,56 | [34,07; 35,05] | media + t | 3.313 |
| Precio por noche (CLP) | 59.950 (mediana) | [58.500; 60.813] | mediana + bootstrap | 3.313 |
| Ocupación estimada (noches) | 84 (mediana) | [78; 90] | mediana + bootstrap | 3.313 |
| Proporción de alta ocupación | 0,259 | [0,244; 0,274] (Wilson) | proporción (Wilson; Wald [0,244; 0,274]) | 3.313 |

La proporción de alta ocupación cumple la condición de validez de la aproximación normal
(n·p̂ = 858 ≥ 10 y n·(1−p̂) = 2.455 ≥ 10). **Interpretación frecuentista:** el 95 % se refiere al
procedimiento; si repitiéramos el muestreo, aproximadamente el 95 % de los intervalos construidos de
la misma forma contendría el parámetro poblacional.

**Figura 3.** Intervalos de confianza al 95 % por variable (forest plot normalizado). Fuente: `sumativa1_estimacion_ic.ipynb`.

## 5. Pruebas de hipótesis

Se realizaron tres pruebas con nivel de significancia α = 0,05, eligiendo procedimientos coherentes
con el tipo de variable y con la censura de la ocupación.

**Tabla 3.** Pruebas de hipótesis. Fuente: `sumativa1_pruebas_hipotesis.ipynb`.

| Prueba | H0 | Estadístico | p-valor | Tamaño del efecto | Decisión |
|---|---|---|---|---|---|
| Chi-cuadrado: alta ocupación × comuna (8 grupos) | independencia | χ² = 78,36 (gl 7) | 2,97×10⁻¹⁴ | V de Cramér = 0,154 | se rechaza H0 |
| Mann-Whitney: ocupación × Superhost | igual distribución | U = 1.919.640 | 5,36×10⁻⁹⁹ | r = 0,366 | se rechaza H0 |
| Spearman: precio × puntaje de reseñas | ρ = 0 | ρ = 0,069 | 6,65×10⁻⁵ | ρ = 0,069 | se rechaza H0 |

Para el chi-cuadrado se agruparon las comunas pequeñas (frecuencia esperada mínima 18,9; 100 % de
las celdas con esperada ≥ 5). La ocupación mediana de los Superhost (114 noches) supera a la de los
no-Superhost (48), con un tamaño de efecto moderado; debe leerse como **asociación**, no causa, y con
cautela porque el estatus Superhost se otorga en parte por estadías recientes. La correlación
precio–puntaje es estadísticamente significativa pero **prácticamente nula** (ρ = 0,069): significancia
no equivale a relevancia práctica.

**Figura 4.** Proporción de alta ocupación por comuna (prueba chi-cuadrado). **Figura 5.** Dispersión precio × puntaje de reseñas (Spearman). Fuente: `sumativa1_pruebas_hipotesis.ipynb`.

## 6. Interpretación preliminar y próximos pasos

Aproximadamente **uno de cada cuatro** alojamientos activos es de alta ocupación. La alta ocupación
se asocia con la comuna y con el estatus Superhost, mientras que los atributos de tamaño y el precio
muestran asociaciones débiles con la ocupación estimada. Esto anticipa que clasificar la alta
ocupación solo con atributos del anuncio —sin las variables derivadas de reseñas, excluidas por fuga—
será exigente, lo que es esperable.

Próximos pasos: remuestreo y simulación, e imputación experimental del precio, como base para el
modelamiento predictivo de las etapas siguientes, que parten de estos parámetros, intervalos y
pruebas.

## 7. Control de cambios

| Fecha | Qué | Fuente notebook | Fuente informe | Estado |
|---|---|---|---|---|
| 2026-12-02 | Versión inicial del informe ensamblada desde los 4 notebooks | commits en `main` del repo | este documento | borrador |

Sin discrepancias informe↔notebook detectadas en esta versión inicial (el informe se construyó
leyendo las salidas ejecutadas de los notebooks).

## 8. Bibliografía

- Inside Airbnb. (2026). *Get the data: Santiago, Chile* [Conjunto de datos]. http://insideairbnb.com/get-the-data/
- Maidana González, J. P. (2026). *MCDI501 — Estadística Computacional para la Toma de Decisiones: apuntes, guías y plantillas del curso* [Material docente]. Universidad Andrés Bello. https://github.com/jpmaidana/MCDI501-202683
- Maidana González, J. P. (2026). *Variables estadísticas y tipos de datos* [Apunte de la Semana 1, MCDI501]. Universidad Andrés Bello.
- Newcombe, R. G. (1998). Interval estimation for the difference between independent proportions: Comparison of eleven methods. *Statistics in Medicine, 17*(8), 873–890.
