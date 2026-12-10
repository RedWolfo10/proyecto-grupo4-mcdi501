# Resultados validados — insumo para la Sumativa 3

**MCDI501 — Estadística Computacional para la Toma de Decisiones**
**Proyecto:** Airbnb Santiago · **Fase 2 (Sumativa 2):** Simulación y Remuestreo
**Base:** `data/processed/listings_procesado_publicable.csv` (3.313 × 64), hash SHA-256 `4748…c1c1d`
**Reproducibilidad:** semilla 42; ≥ 10.000 remuestras/iteraciones en todos los procedimientos.

Este documento consolida los resultados de la Fase 2 que la Fase 3 puede dar por validados, con su
veredicto de robustez y su notebook de origen. Es la entrada directa para el modelamiento de S3.

## 1. Parámetros robustamente estimados

Validados por bootstrap (percentil + BCa) y por jackknife (sin cambio material al quitar las
observaciones más influyentes; umbral de cambio material 5 %).

| Parámetro | Estimación | IC 95 % validado | Cambio al perturbar | Veredicto | Fuente |
|---|---|---|---|---|---|
| Capacidad (accommodates), media | 3,40 | [3,35; 3,46] | −0,51 % | robusto | `sumativa2_bootstrap_ic.ipynb`, `sumativa2_robustez.ipynb` |
| Puntaje de reseñas, media | 4,81 | [4,80; 4,82] | +0,12 % | robusto | ídem |
| Nº de comodidades, media | 34,56 | [34,08; 35,05] | −0,20 % | robusto | ídem |
| Precio por noche (CLP), mediana | 59.950 | [58.402; 60.798] | −0,10 % | robusto | ídem |
| Ocupación estimada (noches), mediana | 84 | [78; 90] | 0,00 % | robusto | ídem |
| Proporción de alta ocupación | 0,259 | [0,2442; 0,2741] (bootstrap por filas ≈ Wilson) | — | robusto | `sumativa2_ic_proporcion.ipynb` |

Ajuste por dependencia: con bootstrap por conglomerados de anfitrión, el IC de la proporción se
ensancha a [0,2384; 0,2800] (≈ 39 % más ancho). La estimación puntual no cambia; la incertidumbre sí.
Fuente: `sumativa2_independencia_anfitrion.ipynb`.

## 2. Correlaciones estables

IC bootstrap al 95 % (Spearman, remuestreo de pares de filas). Las cuatro excluyen el cero
(estables en dirección); solo una tiene magnitud fuerte.

| Pareja | ρ | IC 95 % | Excluye 0 | Relevancia práctica | Fuente |
|---|---|---|---|---|---|
| accommodates × bedrooms | 0,751 | [0,735; 0,767] | sí | fuerte | `sumativa2_estabilidad_correlaciones.ipynb` |
| precio × ocupación estimada | −0,170 | [−0,204; −0,137] | sí | débil | ídem |
| precio × puntaje de reseñas | 0,069 | [0,034; 0,103] | sí | trivial | ídem |
| puntaje de reseñas × ocupación | −0,049 | [−0,086; −0,012] | sí | trivial | ídem |

## 3. Observaciones influyentes

Top observaciones por efecto *leave-one-out* (jackknife). Las medianas (precio, ocupación) son
insensibles a outliers puntuales, por lo que su influencia individual es casi nula; se listan igual
por trazabilidad. Fuente: `sumativa2_robustez.ipynb`.

| Estimador | ID anuncio | Valor | Influencia (leave-one-out) |
|---|---|---|---|
| accommodates | `7d71d82cac9d` | 16,0 | 12,60 |
| accommodates | `4326fe03ecc4` | 16,0 | 12,60 |
| amenities_count | `04a9585ab6a2` | 86,0 | 51,44 |
| amenities_count | `f5ee7146e222` | 84,0 | 49,44 |
| price_clp | `5ffda28d5bed` | 109.149,50 | 46.368 (todas las extremas comparten magnitud) |
| review_scores_rating | `4a09d1d9a265` | 1,0 | −3,81 |

Ningún estimador cambia materialmente al quitar sus cinco observaciones más influyentes (máximo
−0,51 % en la media de capacidad).

## 4. Recomendaciones metodológicas para la Sumativa 3

Del feedback del docente para S3 (REV-MCDI501-001):

- **Documentar la imputación heredada de MCDI500.** Dejar explícito qué variables se imputaron en la
  fase previa y con qué método, antes de usarlas como predictores.
- **Aplicar la regla MCAR del curso al precio.** Evaluar el mecanismo de pérdida del precio y
  justificar el tratamiento (los 30 anuncios activos sin precio ya se excluyeron en S1).
- **Revisar el VIF de capacidad, dormitorios y baños.** La correlación capacidad–dormitorios es
  fuerte y estable (0,751), lo que anticipa multicolinealidad; cuantificarla antes de modelar.

Derivadas de esta fase:

- **Incorporar la estructura por anfitrión** al medir incertidumbre: los anuncios del mismo anfitrión
  no son independientes y los IC por filas subestiman la varianza (≈ 39 % más angostos que por
  conglomerados).
- **Mantener la mediana** para precio y ocupación y los métodos no paramétricos, confirmados por la
  normalidad rechazada (precio con asimetría ≈ 55) y por la concordancia de las pruebas de permutación.
- **Limitar las conclusiones a la muestra** de anuncios activos: el diseño estratificado por comuna y
  el sesgo de supervivencia no se corrigen con remuestreo.

## 5. Trazabilidad

Cada cifra proviene de un notebook en `main` del repositorio de entregables (hasta el commit
`dbfb5f9`), validado por revisión de pares (memorias ACT-MCDI501-012, 013, 016, 017, 018, 019, 020 y
REV-MCDI501-003 a 007 del repositorio metodológico).
