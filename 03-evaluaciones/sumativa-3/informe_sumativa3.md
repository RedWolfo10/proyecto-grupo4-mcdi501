<!--
Informe Sumativa 3 - MCDI501. Ensamblado con la skill `informe`.
Reglas: cifras trazables al notebook/tarea fuente; nada inventado; "PENDIENTE" donde falte material.
El indice se regenera desde los encabezados en cada cambio.
-->

# Informe Final Integrado — Sumativa 3 (Fase 4)

**Universidad Andrés Bello**
**Magíster en Ciencia de Datos para la Toma de Decisiones**
**Asignatura:** MCDI501 — Estadística Computacional para la Toma de Decisiones
**Evaluación:** Sumativa 3 — Cierre y comunicación del proyecto (Fase 4)
**Proyecto:** Predicción de alta ocupación de anuncios de Airbnb en Santiago

**Integrantes:** Alfredo Valenzuela · Mauricio Martínez · María Laura Lanosa
**Docente:** Jean Paul Maidana
**Fecha:** 2026-12-15
**Repositorio:** https://github.com/RedWolfo10/proyecto-grupo4-mcdi501

---

## Índice

1. Resumen ejecutivo
2. Introducción
3. Datos y contexto
   - 3.1 Conjunto de datos
   - 3.2 Variable objetivo
   - 3.3 Variables predictoras y prevención de fuga
   - 3.4 Procedencia y trazabilidad entre fases
4. Metodología integrada (S1 → S2 → S3)
   - 4.1 Sumativa 1 — Exploración e inferencia
   - 4.2 Sumativa 2 — Validación por remuestreo y simulación
   - 4.3 Sumativa 3 — Modelamiento y cierre
   - 4.4 Reproducibilidad
5. Manejo de datos faltantes
   - 5.1 Punto de partida: faltantes de la Sumativa 1
   - 5.2 Imputación por regresión sobre faltantes inducidos
   - 5.3 Comparación de tres estrategias
6. Clasificación: tres modelos de regresión logística y selección del modelo final
   - 6.1 Preparación de datos
   - 6.2 Tres modelos
   - 6.3 Desempeño y selección del modelo final
   - 6.4 Interpretación de los coeficientes
7. Estabilidad y diagnóstico del modelo final
   - 7.1 Marco de análisis
   - 7.2 Estabilidad de los coeficientes por bootstrap
   - 7.3 Diagnóstico de supuestos
   - 7.4 Limitaciones del análisis
8. Impacto de la estrategia de imputación
   - 8.1 Pregunta y diseño
   - 8.2 Observación metodológica central
   - 8.3 Interpretación y recomendación
9. Discusión y conclusiones
   - 9.1 Síntesis del proyecto
   - 9.2 Lectura para la toma de decisiones
   - 9.3 Decisiones metodológicas y su fundamento
   - 9.4 Limitaciones
   - 9.5 Trabajo futuro
10. Bibliografía
11. Control de cambios

---

## 1. Resumen ejecutivo

Este informe integra el trabajo de las tres evaluaciones del curso sobre un mismo caso: los
anuncios de Airbnb en Santiago (Inside Airbnb). El objetivo de decisión es **predecir si un anuncio
alcanza alta ocupación**, definida como una ocupación estimada anual mayor o igual a 174 noches, un
umbral que corresponde al 25,9 % de los 3.313 anuncios activos de la base.

La Sumativa 1 estableció la base: calidad de los datos, análisis exploratorio, estimaciones con
intervalos de confianza y pruebas de hipótesis. La Sumativa 2 validó por remuestreo las
correlaciones y las conclusiones inferenciales de S1 (bootstrap, test de permutación, Monte Carlo).
La Sumativa 3 cierra el ciclo con un modelo de clasificación construido explícitamente sobre esos
resultados.

Los resultados principales son:

- **Manejo de datos faltantes:** sobre un dataset ya depurado en la fase previa, se demostró la
  imputación por regresión lineal múltiple y se compararon tres estrategias (eliminación, imputación
  simple e imputación por regresión). La imputación por regresión preservó mejor la distribución y la
  correlación estructural entre capacidad y dormitorios.
- **Clasificación:** se construyeron tres modelos de regresión logística (informado por S1/S2,
  selección por descarte con prueba de Wald y selección por BIC). El modelo final es el modelo C, con
  cuatro términos (`log(precio)`, capacidad, número de comodidades y condición de superanfitrión).
- **Desempeño:** el modelo final alcanza un AUC de 0,7595 en el conjunto de prueba.
- **Estabilidad:** por bootstrap (10.000 remuestras), los cuatro coeficientes son estables y no hay
  multicolinealidad relevante (VIF máximo 1,62).
- **Impacto de la imputación:** para el modelo final, la estrategia de imputación no altera las
  conclusiones; la única diferencia proviene de conservar frente a eliminar observaciones.

La recomendación de negocio es usar el modelo C para identificar anuncios con potencial de alta
ocupación, interpretando sus odds ratios como señales de asociación y no de causalidad.

<!-- Trazabilidad seccion 1: cifras citadas de ACT-024 (T1), ACT-025 (T2), ACT-026 (T3a),
ACT-027 (T3b) y ACT-028 (T4); detalle en las secciones correspondientes. -->

## 2. Introducción

El mercado de alojamiento de corta estadía en Santiago se caracteriza por una alta heterogeneidad
entre anuncios: conviven departamentos céntricos de alta rotación con propiedades de ocupación
esporádica. Para un anfitrión o un operador, anticipar qué anuncios tienen potencial de alta
ocupación es una decisión con valor directo, porque orienta dónde concentrar inversión, mejoras y
esfuerzo de gestión.

Este proyecto aborda esa pregunta como un problema de **clasificación binaria**: distinguir los
anuncios de **alta ocupación** del resto. La ocupación no se observa directamente; Inside Airbnb la
estima a partir de las reseñas, con un tope de 255 noches anuales. Para evitar que ese tope distorsione
el análisis, el objetivo se definió en la Sumativa 1 como una variable binaria con umbral en 174
noches anuales, por debajo del tope, lo que deja a todos los anuncios censurados inequívocamente en la
clase de alta ocupación.

El trabajo no es independiente de las fases previas. Todas las decisiones metodológicas —qué variables
usar como predictores, cómo tratar los datos faltantes, qué modelo seleccionar y cómo evaluar su
estabilidad— se fundamentan en los resultados de la Sumativa 1 (análisis exploratorio e inferencial) y
la Sumativa 2 (validación por remuestreo y simulación). Esta continuidad es un requisito explícito de
la evaluación y el eje que articula el informe.

Una restricción metodológica central, heredada de la Sumativa 1, es la **prevención de fuga de
información** (regla P-03): las variables que construyen el objetivo de ocupación —conteos de reseñas,
reseñas por mes, ingreso estimado, estadía mínima— no pueden usarse como predictores, porque
introducirían el resultado dentro del modelo y producirían un desempeño engañosamente alto sin
capacidad real de generalización.

El objetivo específico del informe es presentar, de forma trazable y reproducible, el cierre del
proyecto: el tratamiento de datos faltantes, la construcción y selección del modelo de clasificación,
el análisis de su estabilidad y supuestos, y el efecto de la estrategia de imputación sobre las
conclusiones.

<!-- Trazabilidad seccion 2: contexto.md (caso Airbnb, umbral 174, P-03); sumativa3_instrucciones.md
(no independencia S1->S2->S3); reporte de calidad S1 (censura a 255, estimacion por resenas). -->

## 3. Datos y contexto

### 3.1 Conjunto de datos

El proyecto usa la base de anuncios de Airbnb en Santiago proveniente de Inside Airbnb (captura de
septiembre de 2026), ya validada en MCDI500 y reutilizada a lo largo del curso. La versión publicable
en el repositorio (`data/processed/listings_procesado_publicable.csv`) contiene **3.313 anuncios
activos** —anuncios con reseñas en los últimos doce meses y disponibilidad positiva— descritos por
**64 variables**. Su integridad se verifica por hash SHA-256 en cada notebook, de modo que todas las
fases trabajan exactamente sobre los mismos bytes.

Para proteger la privacidad y respetar la licencia de la fuente (CC BY 4.0), el identificador del
anuncio se reemplazó por un seudónimo estable y las coordenadas se redondearon; el identificador de
anfitrión ya venía seudonimizado desde MCDI500.

### 3.2 Variable objetivo

El objetivo de clasificación es `alta_ocupacion`, una variable binaria derivada de la ocupación
estimada anual: toma el valor 1 cuando la ocupación estimada es mayor o igual a 174 noches y 0 en caso
contrario. La distribución es **858 anuncios de alta ocupación (25,9 %) frente a 2.455 del resto
(74,1 %)**, un desbalance moderado que se tiene en cuenta en el modelamiento. El objetivo se almacena
por separado (`data/derived/target-high-occupancy/target_high_occupancy.csv`) y se une a los
predictores por el identificador del anuncio.

### 3.3 Variables predictoras y prevención de fuga

Siguiendo la regla antifuga P-03 definida en la Sumativa 1, se excluyen como predictores todas las
variables que construyen la ocupación estimada (conteos de reseñas, reseñas por mes, estadía mínima e
ingreso estimado). Los predictores permitidos describen el alojamiento y su gestión: precio, comuna,
capacidad, dormitorios, baños, tipo de propiedad, número de comodidades, puntajes de reseñas,
antigüedad y número de anuncios del anfitrión.

### 3.4 Procedencia y trazabilidad entre fases

La base no se reimputa ni se re-limpia en la Sumativa 3: se parte de la versión validada en S1, cuyas
estimaciones puntuales e intervalos de confianza (S1) y su validación por remuestreo (S2) son el
insumo directo de las decisiones de modelamiento de esta fase. En particular, la matriz de
correlaciones de S1 y su confirmación de estabilidad en S2 orientan la selección de variables, como se
detalla en las secciones 5 y 6.

**Tabla 1.** Resumen del conjunto de datos.

| Elemento | Valor | Fuente |
|---|---|---|
| Anuncios activos | 3.313 | notebook S3-T2 (`procesado (3313, 64)`) |
| Variables | 64 | notebook S3-T2 |
| Objetivo = 1 (alta ocupación, ≥174) | 858 (25,9 %) | notebook S3-T2 (`{0: 2455, 1: 858}`) |
| Objetivo = 0 | 2.455 (74,1 %) | notebook S3-T2 |
| Verificación de integridad | hash SHA-256 | notebooks S1–S3 |

<!-- Trazabilidad seccion 3: shape 3313x64 y distribucion objetivo de la salida ejecutada de
s3_t2_modelos_logisticos.ipynb; procedencia/ofuscacion y umbral 174 del reporte de calidad S1
(sumativa1_calidad_datos.ipynb) y contexto.md. -->

## 4. Metodología integrada (S1 → S2 → S3)

El proyecto sigue un proceso analítico acumulativo: cada fase produce resultados que la siguiente
reutiliza de forma explícita, en lugar de repetir el análisis.

### 4.1 Sumativa 1 — Exploración e inferencia

La primera fase estableció la base empírica: carga y verificación de calidad de los datos,
construcción del objetivo binario de alta ocupación (umbral 174), análisis exploratorio con la matriz
de correlaciones de Spearman, estimaciones puntuales con intervalos de confianza al 95 % y pruebas de
hipótesis. De aquí provienen las asociaciones candidatas a predictores, en particular la relación
estructural entre capacidad (`accommodates`) y dormitorios (`bedrooms`), con una correlación de
Spearman cercana a 0,75.

### 4.2 Sumativa 2 — Validación por remuestreo y simulación

La segunda fase no descubrió relaciones nuevas: midió cuánta confianza merecen las de S1. Mediante
bootstrap (intervalos de confianza percentil con 10.000 remuestras), test de permutación y simulación
de Monte Carlo, se validó la estabilidad de las correlaciones y de las conclusiones inferenciales.
El resultado relevante para esta fase es que la correlación `accommodates × bedrooms` quedó confirmada
como **fuerte y estable**, lo que la habilita como criterio de selección de variables en S3.

### 4.3 Sumativa 3 — Modelamiento y cierre

La tercera fase construye el modelo de decisión sobre esos cimientos, en cuatro bloques encadenados:

1. **Manejo de datos faltantes** (sección 5): imputación por regresión usando predictores informados
   por S1/S2, y comparación de tres estrategias de tratamiento.
2. **Clasificación** (sección 6): tres modelos de regresión logística con selección de variables
   informada por S1 y S2, y elección de un modelo final.
3. **Estabilidad y diagnóstico** (sección 7): bootstrap de los coeficientes del modelo final, análogo
   al de S2, y verificación de supuestos.
4. **Impacto de la imputación** (sección 8): efecto de la estrategia de tratamiento de faltantes sobre
   las conclusiones del modelo final.

### 4.4 Reproducibilidad

Todo el análisis es reproducible: cada notebook fija la semilla aleatoria en 42, verifica el hash del
dataset de entrada y se ejecuta de principio a fin sin errores en el entorno declarado del repositorio
(`requirements.txt`). La partición de entrenamiento y prueba (70 %/30 %, estratificada) se genera una
sola vez en la fase de modelamiento y se reutiliza por identificador en las fases siguientes, de modo
que los resultados son comparables entre tareas.

<!-- Trazabilidad seccion 4: correlacion accommodates x bedrooms ~0,75 de S1 (matriz EDA) y su
estabilidad en S2 (sumativa2_estabilidad_correlaciones.ipynb, REV-003); particion 70/30 seed 42 y
reuso por id de s3_t2 (s3_t2_particion.csv). Narrativa de fases segun contexto.md e instrucciones S3. -->

## 5. Manejo de datos faltantes

### 5.1 Punto de partida: faltantes de la Sumativa 1

El reporte de calidad de la Sumativa 1 dejó documentado que las variables numéricas predictoras
(`price_clp`, `beds`, `bedrooms`) **no presentan faltantes**: fueron imputadas en la preparación de
MCDI500 —32 camas y 1 dormitorio, con la mediana por tramo de capacidad— y quedaron registradas con
banderas `*_imputado`. Los únicos faltantes que persisten están en las variables de reseñas
(`review_scores_*`, alrededor de 14,7 %), que son insumo del objetivo de ocupación y, por la regla
antifuga P-03, no se usan como predictores ni se imputan.

### 5.2 Imputación por regresión sobre faltantes inducidos

Como el dataset no tiene faltantes en las variables predictoras, para demostrar la técnica de
imputación por regresión exigida por la evaluación sin vulnerar la regla P-03 se **indujo un patrón de
faltantes controlado y reproducible** sobre la variable `bedrooms`. El patrón es de tipo MAR (falta al
azar condicionado): la probabilidad de que un valor falte crece con la capacidad del anuncio
(`accommodates`), no con el propio número de dormitorios. Con semilla fija se marcaron como faltantes
**497 valores (15,0 % de los 3.313 anuncios)**, conservando el valor real para poder medir después el
error de imputación. El carácter MAR se verificó: la capacidad media de los anuncios con faltante
inducido es 6,32, frente a 2,89 en los anuncios observados.

La imputación se ajustó con un modelo de regresión lineal múltiple sobre los casos completos, con tres
predictores informados por S1 y S2: `accommodates` (correlación fuerte y estable con `bedrooms`,
ρ ≈ 0,75), `beds` (variable estructural de capacidad) y `log(1 + price_clp)` (en escala logarítmica
por la fuerte asimetría del precio). El modelo explica una parte razonable de la variabilidad
(R² = 0,471) y predice `bedrooms` con un error de ajuste de 0,367 dormitorios.

### 5.3 Comparación de tres estrategias

Sobre el conjunto con faltantes inducidos se construyeron tres datasets, uno por estrategia, y se
compararon en tamaño de muestra, distribución de `bedrooms` y preservación de la correlación con
`accommodates` respecto del valor real (ρ = 0,751). El error de imputación se midió contra el valor
verdadero conservado, algo que solo es posible por tratarse de faltantes inducidos.

**Tabla 2.** Comparación de estrategias de tratamiento de faltantes en `bedrooms`.

| Estrategia | n filas | Media `bedrooms` | Desv. est. | ρ(acc., bedrooms) | Error vs. real (RMSE) |
|---|---|---|---|---|---|
| Dato real (referencia) | 3.313 | 1,418 | 0,771 | 0,751 | — |
| Eliminación | 2.816 | 1,218 | 0,505 | 0,618 | — |
| Imputación simple (mediana) | 3.313 | 1,185 | 0,472 | 0,371 | 1,848 |
| Imputación por regresión | 3.313 | 1,404 | 0,717 | **0,762** | **0,815** |

La imputación por regresión es la que mejor preserva la muestra y la estructura de los datos:
mantiene las 3.313 observaciones, conserva la distribución de `bedrooms` (desviación 0,717 frente a
0,771 real) y reproduce la correlación con la capacidad (0,762 frente a 0,751 real), con el menor
error de imputación (0,815 frente a 1,848 de la mediana). La imputación simple colapsa los valores
imputados a una constante, lo que reduce la variabilidad y atenúa la correlación; la eliminación pierde
497 observaciones y sesga la muestra, al descartar sistemáticamente los anuncios de mayor capacidad.

Se recomienda, por tanto, la **imputación por regresión** como estrategia general del proyecto. Esta
decisión se retoma en la sección 8, donde se evalúa su impacto concreto sobre el modelo final.

<!-- Trazabilidad seccion 5: salidas de s3_t1_imputacion_faltantes.ipynb (ACT-024): 497 faltantes
(15,0%); MAR acc 6,32 vs 2,89; coef imputacion y R2=0,471, RMSE ajuste 0,367; tabla comparativa
(n, media, sd, spearman) y error RMSE regresion 0,815 vs mediana 1,848. Faltantes S1 citados del
reporte de calidad S1. -->

## 6. Clasificación: tres modelos de regresión logística y selección del modelo final

### 6.1 Preparación de datos

Sobre el dataset resultante del tratamiento de faltantes se preparó la matriz de modelamiento: se
transformó el precio a escala logarítmica (`log(1 + price_clp)`), se estandarizaron las variables
numéricas con la media y la desviación del conjunto de entrenamiento, y se codificaron las variables
categóricas. Las comunas con frecuencia menor al 1 % en entrenamiento se agruparon en una categoría
"otras" para evitar coeficientes inestables, tomando Santiago como categoría de referencia. El
conjunto se dividió en entrenamiento y prueba (70 %/30 %, estratificado, semilla 42), con 2.319
anuncios de entrenamiento y 994 de prueba, manteniendo la prevalencia del objetivo (25,9 %). Por el
desbalance de clases, el ajuste pondera cada clase por su frecuencia.

### 6.2 Tres modelos

Se construyeron tres modelos de regresión logística con criterios de selección distintos, todos
informados por S1 y S2:

- **Modelo A — evidencia S1/S2 + dominio** (8 términos): incluye las variables con asociación empírica
  al objetivo en S1/S2 más variables de dominio del alojamiento. Se excluye `bedrooms` por su
  colinealidad con `accommodates` (la correlación ρ ≈ 0,75 validada en S2), siguiendo el criterio de
  parsimonia.
- **Modelo B — selección por descarte (Wald, α = 0,10)** (7 términos): parte del conjunto ampliado y
  elimina términos por significancia individual.
- **Modelo C — selección por criterio de información (BIC)** (4 términos): el más parsimonioso,
  obtenido por descarte minimizando el BIC.

**Tabla 3.** Modelos de clasificación y criterios de selección.

| Modelo | Criterio | N.º de términos | BIC |
|---|---|---|---|
| A | Evidencia S1/S2 + dominio | 8 | 2.905,03 |
| B | Descarte por Wald (α = 0,10) | 7 | 2.890,29 |
| C | Descarte por BIC | 4 | **2.878,29** |

### 6.3 Desempeño y selección del modelo final

Los tres modelos se evaluaron en el conjunto de prueba con umbral de clasificación 0,5. Los resultados
son muy parecidos entre sí, lo que indica que las variables adicionales de A y B aportan poco por
encima del núcleo de cuatro variables de C.

**Tabla 4.** Desempeño en el conjunto de prueba (umbral 0,5).

| Modelo | Exactitud | Precisión | Sensibilidad | F1 | AUC (prueba) |
|---|---|---|---|---|---|
| A | 0,6781 | 0,4282 | 0,7315 | 0,5402 | 0,7549 |
| B | 0,6791 | 0,4286 | 0,7237 | 0,5384 | 0,7579 |
| C | 0,6781 | 0,4292 | 0,7432 | 0,5442 | **0,7595** |

Los tres modelos quedan dentro de una banda de 0,01 de AUC, es decir, empatados en la práctica. Ante
ese empate, se seleccionó el **modelo C** como modelo final por el criterio de desempate acordado
—mayor F1 y sensibilidad, con la menor cantidad de variables—, privilegiando la parsimonia. El modelo
final es:

> `alta_ocupacion ~ log(precio) + accommodates + amenities_count + superhost`

### 6.4 Interpretación de los coeficientes

Para el modelo C ajustado sin ponderación (base de inferencia de la sección 7), los odds ratios son:

**Tabla 5.** Odds ratios del modelo final C (logit no ponderado, entrenamiento).

| Término | Coeficiente | OR | IC 95 % del OR |
|---|---|---|---|
| Intercepto | −1,9318 | — | — |
| `log(precio)` | −0,8850 | 0,413 | [0,346 ; 0,484] |
| `accommodates` | 0,2848 | 1,329 | [1,164 ; 1,527] |
| `amenities_count` | 0,3066 | 1,359 | [1,223 ; 1,520] |
| `superhost` | 1,1651 | 3,206 | [2,562 ; 4,070] |

La lectura es coherente con el conocimiento del dominio: a mayor precio, menor probabilidad de alta
ocupación (OR menor que 1); mayor capacidad y más comodidades aumentan esa probabilidad; y la
condición de superanfitrión es el predictor de mayor efecto, multiplicando por 3,2 las chances de alta
ocupación. Estos valores son asociaciones, no relaciones causales.

<!-- Trazabilidad seccion 6: s3_t2_modelos_logisticos.ipynb (A/B/C, n_terminos, bic_llf 2905,03 /
2890,29 / 2878,29; particion train=2319/test=994; prevalencia 0,2592/0,2586); s3_t3a (confusion y
metricas A/B/C, AUC test 0,7549/0,7579/0,7595, seleccion C por desempate); coeficientes/OR de C del
ajuste no ponderado de s3_t3b (const -1,9318 ... superhost 1,1651; OR 0,413/1,329/1,359/3,206). -->

## 7. Estabilidad y diagnóstico del modelo final

### 7.1 Marco de análisis

La estabilidad y el diagnóstico se realizan sobre el modelo C ajustado **sin ponderación de clases**,
que es el marco estándar para inferencia y verificación de supuestos. La versión ponderada usada para
el desempeño en la sección 6 solo reescala el intercepto por el desbalance de clases, sin cambiar
materialmente las pendientes ni los odds ratios, de modo que las conclusiones de estabilidad son
válidas para el modelo final.

### 7.2 Estabilidad de los coeficientes por bootstrap

Siguiendo el enfoque de remuestreo de la Sumativa 2, se evaluó la estabilidad de los coeficientes del
modelo C mediante bootstrap: **10.000 remuestras con reemplazo** de las filas de entrenamiento,
reajustando el logit en cada una. Las 10.000 remuestras convergieron (cero fallos). Para cada
coeficiente se construyó un intervalo de confianza bootstrap percentil al 95 % y se comparó con el
intervalo asintótico tradicional.

**Tabla 6.** Intervalos de confianza bootstrap de los coeficientes del modelo C (10.000 remuestras).

| Término | Coeficiente | IC 95 % bootstrap del coef. | OR | IC 95 % bootstrap del OR |
|---|---|---|---|---|
| Intercepto | −1,9318 | [−2,1444 ; −1,7458] | 0,145 | [0,117 ; 0,174] |
| `log(precio)` | −0,8850 | [−1,0614 ; −0,7253] | 0,413 | [0,346 ; 0,484] |
| `accommodates` | 0,2848 | [0,1518 ; 0,4235] | 1,329 | [1,164 ; 1,527] |
| `amenities_count` | 0,3066 | [0,2011 ; 0,4186] | 1,359 | [1,223 ; 1,520] |
| `superhost` | 1,1651 | [0,9406 ; 1,4035] | 3,206 | [2,562 ; 4,070] |

Ningún intervalo bootstrap cruza cero en el coeficiente (equivalente a que el intervalo del OR no
cruza 1), y la razón entre el ancho del intervalo bootstrap y el tradicional está entre 0,99 y 1,04 en
los cuatro términos. En consecuencia, **no se identifica ningún parámetro inestable**: los
coeficientes del modelo final son estables y el bootstrap confirma los intervalos asintóticos.

### 7.3 Diagnóstico de supuestos

- **Multicolinealidad (VIF):** los factores de inflación de varianza son 1,61 (`log precio`), 1,62
  (`accommodates`), 1,10 (`amenities_count`) y 1,09 (`superhost`). El máximo es 1,62, muy por debajo
  del umbral de preocupación (5), por lo que no hay multicolinealidad relevante.
- **Linealidad en el logit (Box-Tidwell):** el término `x·ln(x)` resulta no significativo para
  `log precio` (p = 0,356) y `amenities_count` (p = 0,877). Para `accommodates` el valor es limítrofe
  (p = 0,049); con cerca de 2.300 observaciones, la prueba detecta desviaciones muy pequeñas, por lo
  que se interpreta como una no-linealidad leve, no como una violación que invalide el modelo.
- **Observaciones influyentes (distancia de Cook):** 124 de 2.319 observaciones (5,3 %) superan el
  umbral de referencia 4/n, con un valor máximo de 0,0269. Ningún punto domina el ajuste (los valores
  están muy por debajo de 1).
- **Residuos:** los residuos de deviance se distribuyen sin patrón sistemático frente a la probabilidad
  ajustada (media −0,127), compatible con un modelo bien especificado.

### 7.4 Limitaciones del análisis

El bootstrap por filas no corrige la dependencia entre anuncios de un mismo anfitrión (`host_id`); un
bootstrap por conglomerados por anfitrión y los intervalos BCa quedan fuera del alcance de esta fase y
se dejan como posible extensión.

<!-- Trazabilidad seccion 7: s3_t3b_bootstrap_diagnostico.ipynb (ACT-027): bootstrap 10.000/10.000,
IC percentil de coef y OR (tabla), razon boot/trad 0,99-1,04, 0 inestables; VIF 1,61/1,62/1,10/1,09;
Box-Tidwell p=0,356/0,049/0,877; Cook 124/2319 (5,3%) max 0,0269; residuos deviance media -0,127;
nota no ponderado y no corrige host_id. -->

## 8. Impacto de la estrategia de imputación

### 8.1 Pregunta y diseño

Para cerrar la decisión sobre el tratamiento de faltantes, se evaluó si la estrategia de imputación
—eliminación, imputación simple o imputación por regresión (sección 5)— cambia las conclusiones del
modelo final C. Se ajustó el mismo modelo C sobre los tres datasets, reutilizando la partición de
entrenamiento y prueba de la sección 6 por identificador, y se compararon los coeficientes, los odds
ratios, el AUC y la exactitud. Para que las métricas reflejen el modelo y no la composición de la
muestra evaluada, se calcularon sobre el **conjunto común de anuncios de prueba** presente en los tres
datasets: **846 anuncios** (de los 994 del conjunto de prueba original; la eliminación retira 148, el
14,9 %).

### 8.2 Observación metodológica central

El modelo final C **no incluye `bedrooms`**, que es la única variable tratada de forma distinta por las
tres estrategias. Por construcción, entonces, la imputación simple y la imputación por regresión deben
producir resultados idénticos para C, y solo la eliminación puede diferir, por la pérdida y el cambio
de composición de la muestra. Esto se verificó numéricamente: los predictores, los parámetros
estimados, las probabilidades predichas y las métricas de la imputación simple y la imputación por
regresión coinciden dentro de la tolerancia numérica.

**Tabla 7.** Desempeño del modelo C según estrategia de imputación (conjunto común de prueba, 846
anuncios).

| Estrategia | n entrenamiento | AUC (prueba) | Exactitud (prueba) |
|---|---|---|---|
| Eliminación | 1.970 | 0,7570 | 0,6879 |
| Imputación simple | 2.319 | 0,7573 | 0,6667 |
| Imputación por regresión | 2.319 | 0,7573 | 0,6667 |

### 8.3 Interpretación y recomendación

Las diferencias observadas son mínimas y deben atribuirse correctamente: provienen de **conservar
frente a eliminar observaciones** (tamaño y composición de la muestra de entrenamiento), **no del valor
imputado** de `bedrooms`, que el modelo C no utiliza. Afirmar que una imputación "predice mejor" para
este modelo sería incorrecto.

La recomendación es **conservar la muestra completa imputando** en lugar de eliminar observaciones. Para
el modelo final C, elegir entre imputación simple y por regresión es indiferente en resultados; no
obstante, la imputación por regresión sigue siendo preferible como política general del proyecto
(sección 5), por si un modelo futuro llegara a incorporar `bedrooms`.

Debe señalarse, además, una limitación de alcance heredada de la sección 6: el modelo C fue
seleccionado usando el conjunto de prueba, de modo que las métricas de esta sección sobre esos mismos
anuncios son comparaciones de robustez entre estrategias, no una estimación independiente del desempeño
en producción.

<!-- Trazabilidad seccion 8: s3_t4_impacto_imputacion.ipynb (ACT-028): test comun 846 ids (de 994,
eliminacion pierde 148 = 14,9%); simple == regresion verificado con np.allclose; AUC eliminacion
0,7570 vs imputados 0,7573; exactitud 0,6879 vs 0,6667; n_train 1970 vs 2319; atribucion a muestra y
nota de sesgo de seleccion heredado de T3a. -->

## 9. Discusión y conclusiones

### 9.1 Síntesis del proyecto

El proyecto recorrió un proceso analítico completo sobre un mismo caso. La Sumativa 1 caracterizó los
datos y estableció las asociaciones candidatas; la Sumativa 2 las validó por remuestreo; y la Sumativa
3 construyó sobre ellas un modelo de clasificación para predecir alta ocupación. El resultado es un
modelo de regresión logística de cuatro variables —precio (en logaritmo), capacidad, número de
comodidades y condición de superanfitrión— con un AUC de 0,7595 en el conjunto de prueba, coeficientes
estables por bootstrap y supuestos razonablemente cumplidos.

### 9.2 Lectura para la toma de decisiones

El modelo ofrece una regla interpretable para priorizar anuncios con potencial de alta ocupación. La
condición de superanfitrión es la señal más fuerte (multiplica por 3,2 las chances de alta ocupación),
seguida por la capacidad y el equipamiento, mientras que un precio más alto se asocia a menor
probabilidad de alta ocupación. Estas relaciones son asociaciones observadas en los datos, útiles para
segmentar y priorizar, pero no deben interpretarse como relaciones causales ni usarse para fijar
precios sin un análisis adicional.

### 9.3 Decisiones metodológicas y su fundamento

Tres decisiones ordenan el trabajo y conviene explicitarlas:

- **Prevención de fuga (P-03):** excluir los insumos del objetivo como predictores es lo que da
  credibilidad al desempeño; un modelo que los incluyera mostraría métricas altas sin capacidad real
  de generalización.
- **Parsimonia en la selección:** entre tres modelos de desempeño equivalente se eligió el más simple
  (modelo C), lo que facilita la interpretación y reduce el riesgo de sobreajuste.
- **Atribución honesta del efecto de la imputación:** se mostró que, para el modelo final, la
  estrategia de imputación no cambia las conclusiones y que la decisión relevante es conservar la
  muestra frente a eliminar observaciones.

### 9.4 Limitaciones

- La ocupación es **estimada** a partir de reseñas, no observada; el objetivo hereda esa aproximación.
- El bootstrap por filas **no corrige la dependencia por anfitrión** (`host_id`); los intervalos
  podrían ser algo optimistas.
- El modelo final se seleccionó usando el conjunto de prueba, por lo que su AUC no es una estimación
  independiente libre de sesgo de selección.
- La demostración de imputación se realizó sobre **faltantes inducidos**, porque la base del proyecto ya
  venía depurada; las conclusiones sobre estrategias de imputación deben leerse en ese marco.

### 9.5 Trabajo futuro

Como extensiones naturales: validar el modelo con una partición independiente o validación cruzada,
aplicar un bootstrap por conglomerados por anfitrión, calibrar las probabilidades predichas y optimizar
el umbral de clasificación según el costo de los errores en el caso de uso concreto.

## 10. Bibliografía

- Inside Airbnb. *Santiago listings dataset* (captura de septiembre de 2026). Licencia CC BY 4.0.
- Maidana, J. P. *Material del curso MCDI501 — Estadística Computacional para la Toma de Decisiones*
  (202683). Repositorio: https://github.com/jpmaidana/MCDI501-202683.
- Equipo Grupo 4. *Sumativa 1 — Análisis exploratorio e inferencial (MCDI501)*. Repositorio del
  proyecto, carpeta `03-evaluaciones/sumativa-1-analisis-exploratorio-inferencial/`.
- Equipo Grupo 4. *Sumativa 2 — Simulación y remuestreo (MCDI501)*. Repositorio del proyecto, carpeta
  `03-evaluaciones/sumativa-2/`.

## 11. Control de cambios

| Fecha | Cambio | Fuente |
|---|---|---|
| 2026-12-15 | Versión inicial del informe integrado de S3, ensamblada por secciones a partir de los notebooks S3-T1 a S3-T4 ya mergeados en `main`. | ACT-029 (skill `informe`) |

> Sin discrepancias informe ↔ notebook: todas las cifras provienen de las salidas ejecutadas de los
> notebooks de S3 (S3-T1 a S3-T4) y se verificaron contra ellas durante el ensamblado.
