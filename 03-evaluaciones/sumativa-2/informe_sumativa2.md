# Informe técnico — Sumativa 2

**Universidad Andrés Bello — Magíster en Ciencia de Datos e Inteligencia Artificial**
**MCDI501 — Estadística Computacional para la Toma de Decisiones** · Curso MCDI501.202683.1530.EL.ON
**Título:** Validación por simulación y remuestreo de los resultados de la Fase 2 — Airbnb Santiago
**Integrantes:** Alfredo Valenzuela · Mauricio Martínez · María Laura Lanosa
**Docente:** Jean Paul Maidana González
**Fecha:** 2026-12-09 · Santiago de Chile
**Repositorio:** https://github.com/RedWolfo10/proyecto-grupo4-mcdi501

---

## Índice

1. Introducción y conexión con la Sumativa 1
2. Validación bootstrap de intervalos de confianza
3. Validación de pruebas de hipótesis por permutación
4. Estabilidad de correlaciones
5. Simulación Monte Carlo
6. Análisis de robustez
7. Incorporación del feedback del docente
8. Resultados validados y recomendaciones para la Sumativa 3
9. Limitaciones
10. Control de cambios
11. Bibliografía

> El índice se regenera a partir de los encabezados; no se edita a mano.

---

## 1. Introducción y conexión con la Sumativa 1

Esta fase valida, mediante métodos computacionales de simulación y remuestreo, los resultados
inferenciales obtenidos en la Sumativa 1 sobre la alta ocupación de alojamientos de Airbnb en
Santiago (Inside Airbnb, 2026). El trabajo **no es independiente**: cada análisis parte de un
parámetro, intervalo, prueba o correlación ya estimado en la fase anterior, y lo somete a validación
por bootstrap, permutación, simulación Monte Carlo y análisis de robustez.

Se mantiene la base de la Sumativa 1: **3.313 viviendas activas y 64 variables**, verificada por hash
(SHA-256 `4748…c1c1d`) al inicio de cada notebook, sin reimputar ni re-limpiar. El objetivo binario
de alta ocupación se conserva (ocupación estimada ≥ 174 noches/año; 858 anuncios, 25,9 %). Todos los
procedimientos usan semilla fija `RANDOM_SEED = 42` y ≥ 10.000 remuestras o iteraciones, conforme a
las reglas de reproducibilidad del curso (Maidana González, 2026).

## 2. Validación bootstrap de intervalos de confianza

Se revalidaron los cinco intervalos de confianza de la Sumativa 1 con bootstrap no paramétrico
(10.000 remuestras, semilla 42), calculando intervalos por el método percentil y por BCa
(corregido por sesgo y acelerado; Efron & Tibshirani, 1993; Davison & Hinkley, 1997), y
comparándolos con los intervalos originales.

**Tabla 1.** IC bootstrap vs. IC de la Sumativa 1. Fuente: `sumativa2_bootstrap_ic.ipynb`.

| Variable | Estadístico | IC S1 | IC bootstrap (percentil) | Veredicto |
|---|---|---|---|---|
| Capacidad (accommodates) | media 3,40 | [3,35; 3,46] | [3,35; 3,46] | concordante |
| Puntaje de reseñas | media 4,81 | [4,80; 4,82] | [4,80; 4,82] | concordante |
| Nº de comodidades | media 34,56 | [34,07; 35,05] | [34,08; 35,05] | concordante |
| Precio por noche (CLP) | mediana 59.950 | [58.500; 60.813] | [58.402; 60.798] | concordante |
| Ocupación estimada | mediana 84 | [78; 90] | [78; 90] | concordante |

El sesgo bootstrap es cercano a cero en las cinco variables y las correcciones BCa resultan mínimas
(z0 y a pequeños), de modo que percentil y BCa casi coinciden. La validación respalda los intervalos
originales: los métodos paramétricos (t de Student) para las variables acotadas y el bootstrap para
el precio y la ocupación asimétricos fueron elecciones apropiadas.

## 3. Validación de pruebas de hipótesis por permutación

Las tres pruebas de la Sumativa 1 se revalidaron con test de permutación (10.000 permutaciones,
semilla 42; Good, 2005), contrastando el valor p de permutación contra el valor p paramétrico
original.

**Tabla 2.** Permutación vs. valor p paramétrico de la Sumativa 1. Fuente: `sumativa2_permutacion.ipynb`.

| Prueba | Estadístico observado | p paramétrico (S1) | p permutación (S2) | Concordancia |
|---|---|---|---|---|
| Chi-cuadrado: alta ocupación × comuna | χ² = 78,36 (gl 7) | 2,97×10⁻¹⁴ | < 1×10⁻⁴ | concordante |
| Diferencia de medianas: ocupación × Superhost | 66 noches (114 vs. 48) | 5,36×10⁻⁹⁹ | < 1×10⁻⁴ | concordante |
| Spearman: precio × puntaje de reseñas | ρ = 0,069 | 6,65×10⁻⁵ | 0,0002 | concordante |

Cuando el valor p paramétrico es extremadamente pequeño, el valor p de permutación cae por debajo de
la resolución del remuestreo y se reporta como `< 1/(n+1)`, nunca como cero. Las tres pruebas
concuerdan con la Sumativa 1: las conclusiones no dependen de los supuestos paramétricos, lo que es
tranquilizador dada la censura de la ocupación y la fuerte asimetría del precio.

## 4. Estabilidad de correlaciones

Se evaluó la estabilidad de cuatro correlaciones de Spearman de la Sumativa 1 mediante IC bootstrap
al 95 % (10.000 remuestras, semilla 42), remuestreando pares de filas.

**Tabla 3.** IC bootstrap de correlaciones. Fuente: `sumativa2_estabilidad_correlaciones.ipynb`.

| Pareja | ρ (S1) | IC bootstrap 95 % | ¿Excluye 0? | Lectura |
|---|---|---|---|---|
| accommodates × bedrooms | 0,751 | [0,735; 0,767] | sí | fuerte y estable |
| precio × ocupación estimada | −0,170 | [−0,204; −0,137] | sí | débil, estable, negativa |
| precio × puntaje de reseñas | 0,069 | [0,034; 0,103] | sí | significativa pero trivial |
| puntaje de reseñas × ocupación | −0,049 | [−0,086; −0,012] | sí | muy débil |

Las cuatro correlaciones son **estables en dirección** (ningún IC contiene el cero), pero la
estabilidad no equivale a relevancia: la asociación precio–puntaje excluye el cero y aun así es
prácticamente nula. Solo la relación capacidad–dormitorios tiene magnitud fuerte. Estos IC son
individuales (no simultáneos) y el remuestreo por filas no corrige la dependencia por anfitrión ni el
diseño muestral por comuna.

![Distribución bootstrap de la correlación capacidad × dormitorios](figuras_informe/fig3_correlacion_accommodates_bedrooms.png)

**Figura 1.** Distribución bootstrap de la correlación de Spearman entre capacidad y dormitorios, concentrada lejos del cero. Fuente: `sumativa2_estabilidad_correlaciones.ipynb`.

## 5. Simulación Monte Carlo

Se simuló el **ingreso anual por anuncio** combinando el precio por noche y la ocupación estimada,
usando exclusivamente parámetros de la Sumativa 1 (10.000 iteraciones, semilla 42). El precio y la
ocupación se generaron con distribuciones calibradas a la mediana y el rango intercuartílico de S1
(log-normal), respetando la fuerte asimetría del precio y el tope de 255 noches de la ocupación. La
convergencia de la media acumulada se verificó gráficamente.

**Tabla 4.** Resultados de la simulación de ingreso anual. Fuente: `sumativa2_montecarlo.ipynb`.

| Métrica | Valor simulado |
|---|---|
| Ingreso medio anual | 7,66 millones CLP |
| Mediana (P50) | 5,06 millones CLP |
| Percentil 95 (P95) | 23,3 millones CLP |
| P(ingreso > 5.035.800 CLP de referencia) | 0,502 |
| P(ingreso > 10 millones CLP) | 0,270 |
| Anuncios que alcanzan el tope de 255 noches | 17,8 % |

![Distribución simulada del ingreso anual y de la ocupación](figuras_informe/fig1_montecarlo_ingreso.png)

**Figura 2.** Distribución simulada del ingreso anual (izquierda) y de la ocupación recortada en 255 (derecha). Fuente: `sumativa2_montecarlo.ipynb`.

Como control, la mediana de precio simulada (59.561 CLP) y la de ocupación (85 noches) reproducen las
de S1 (59.950 y 84) con desviaciones del 1 %. La media de ingreso supera la mediana por la cola
derecha del precio: un grupo reducido de anuncios de precio alto eleva el promedio, mientras el
alojamiento típico recauda bastante menos.

## 6. Análisis de robustez

Se evaluó la sensibilidad de los cinco estimadores de S1 y de la prueba de ocupación por Superhost
mediante **jackknife** (leave-one-out, n = 3.313), recálculo sin las observaciones más influyentes y
evaluación numérica de la normalidad.

**Tabla 5.** Veredicto de robustez. Fuente: `sumativa2_robustez.ipynb`.

| Resultado | Cambio al perturbar | Veredicto |
|---|---|---|
| Media de capacidad | < 0,51 % | robusto |
| Media de puntaje de reseñas | < 0,51 % | robusto |
| Media de nº de comodidades | < 0,51 % | robusto |
| Mediana de precio | < 0,51 % | robusto |
| Mediana de ocupación | < 0,51 % | robusto |
| Prueba ocupación × Superhost (r) | 0,366 → 0,365 (0,22 %) | robusto |

Ningún estimador cambia materialmente al quitar sus observaciones más influyentes (umbral de cambio
material 5 %), y la prueba de Superhost mantiene decisión, dirección y magnitud. La normalidad se
rechaza con claridad en el precio (asimetría ≈ 55), lo que confirma el uso de la mediana y de métodos
no paramétricos. Las medianas son, por construcción, insensibles a outliers puntuales.

## 7. Incorporación del feedback del docente

El docente recomendó para esta fase validar con bootstrap el intervalo de la proporción de 25,9 % y
considerar que los anuncios de un mismo anfitrión no son independientes. Ambos puntos se abordaron.

**Proporción de alta ocupación (25,9 %).** El bootstrap sobre el vector binario (10.000 remuestras,
semilla 42) entrega un IC percentil y BCa de [0,2442; 0,2741], prácticamente idéntico al intervalo de
Wilson de la Sumativa 1 [0,2443; 0,2742]. La concordancia entre tres métodos de construcción aporta
evidencia de estabilidad de la estimación bajo remuestreo por filas. Fuente: `sumativa2_ic_proporcion.ipynb`.

**No independencia por anfitrión.** Los 3.313 anuncios pertenecen a 2.241 anfitriones; el 17,1 % de
los anfitriones tiene más de un anuncio y el 43,9 % de los anuncios pertenece a anfitriones con
varias publicaciones. Un bootstrap por conglomerados —que remuestrea anfitriones completos en lugar de
anuncios— produce un IC de [0,2384; 0,2800] para la misma proporción, **aproximadamente 39 % más
ancho** que el bootstrap por filas (error estándar de 0,0076 a 0,0106). Fuente:
`sumativa2_independencia_anfitrion.ipynb`.

![IC de la proporción por conglomerados vs. por filas](figuras_informe/fig2_ic_cluster_vs_filas.png)

**Figura 3.** Distribución bootstrap por conglomerados de anfitrión para la proporción de alta ocupación, con el IC por conglomerados (verde) y el IC por filas (azul) superpuestos. Fuente: `sumativa2_independencia_anfitrion.ipynb`.

El hallazgo es empírico, no impuesto: tratar los anuncios como independientes **subestima la
incertidumbre** bajo la agrupación observada. La estimación puntual del 25,9 % no cambia; lo que
cambia es la confianza con que se la reporta.

## 8. Resultados validados y recomendaciones para la Sumativa 3

Los seis componentes de esta fase confirman que los resultados de la Sumativa 1 son reproducibles y
robustos frente a los supuestos paramétricos. El detalle estructurado (parámetros robustos,
correlaciones estables, observaciones influyentes y recomendaciones) se entrega en el archivo
`resultados_validados_s3.md`, que constituye la entrada directa para la Fase 3. En síntesis:

- Los cinco estimadores de S1 y la proporción de alta ocupación son **robustos**; sus intervalos
  resisten remuestreo y perturbación.
- La correlación capacidad–dormitorios es la única asociación **fuerte y estable**; las demás, aunque
  estables en signo, son prácticamente triviales.
- La principal corrección metodológica para S3 es **incorporar la estructura por anfitrión** al medir
  incertidumbre, además de documentar la imputación heredada, aplicar la regla MCAR al precio y
  revisar el VIF de las variables de tamaño.

## 9. Limitaciones

Los intervalos y pruebas de esta fase son válidos **para esta muestra** de anuncios activos; no se
generalizan a todo Santiago. El bootstrap por filas y los intervalos clásicos suponen independencia,
que la estructura por anfitrión viola; el bootstrap por conglomerados corrige parcialmente ese punto,
pero **no** incorpora el diseño estratificado por comuna ni el sesgo de supervivencia por el filtro de
anuncios activos. La ocupación está censurada en 255 noches, por lo que se usa la mediana y no se
comparan medias. No se interpretan asociaciones como relaciones causales.

## 10. Control de cambios

| Fecha | Qué | Fuente notebook | Fuente informe | Estado |
|---|---|---|---|---|
| 2026-12-09 | Versión inicial del informe de S2 ensamblada desde los 7 notebooks en `main` | commits en `main` (hasta `dbfb5f9`) | este documento | borrador |

Sin discrepancias informe↔notebook detectadas en esta versión inicial (las cifras se tomaron de las
salidas ejecutadas de los notebooks validados por revisión de pares).

## 11. Bibliografía

- Davison, A. C., & Hinkley, D. V. (1997). *Bootstrap methods and their application*. Cambridge University Press.
- Efron, B., & Tibshirani, R. J. (1993). *An introduction to the bootstrap*. Chapman & Hall.
- Good, P. (2005). *Permutation, parametric, and bootstrap tests of hypotheses* (3rd ed.). Springer.
- Inside Airbnb. (2026). *Get the data: Santiago, Chile* [Conjunto de datos]. http://insideairbnb.com/get-the-data/
- Maidana González, J. P. (2026). *MCDI501 — Estadística Computacional para la Toma de Decisiones: apuntes, guías y plantillas del curso* [Material docente]. Universidad Andrés Bello. https://github.com/jpmaidana/MCDI501-202683
