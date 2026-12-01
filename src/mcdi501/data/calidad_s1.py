"""Utilidades de calidad de datos para la Sumativa 1 (MCDI501).

Cubren el punto 1 de la rúbrica ("Preparación y carga de datos") y las reglas
del profesor que aplican a calidad de datos (P-03, P-06, P-11). Reutilizan el
perfilado existente en ``validar_dataset`` y agregan solo lo específico de la
Sumativa 1: verificación de hash de procedencia, reportes de faltantes y
duplicados, chequeo de inconsistencias y etiquetado de uso de variables.

Funciones puras: no modifican el DataFrame de entrada ni escriben en disco.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

import pandas as pd

from mcdi501.data import validar_dataset

# Variables que NO pueden usarse como predictores porque construyen el objetivo
# de ocupación estimada (regla P-03). Se etiquetan, no se eliminan.
INSUMOS_OBJETIVO = {
    "number_of_reviews",
    "number_of_reviews_ltm",
    "number_of_reviews_l30d",
    "number_of_reviews_ly",
    "reviews_per_month",
    "minimum_nights",
    "estimated_revenue_l365d",
}
# Columnas que son el objetivo (o derivadas directas de él).
OBJETIVO = {"estimated_occupancy_l365d", "ocupacion_tope"}
# Identificadores.
IDENTIFICADORES = {"id", "host_id"}

# Censura de la ocupación estimada por Inside Airbnb (P-01/P-11).
TOPE_OCUPACION = 255


def verificar_hash(ruta: Path | str, hash_esperado: str) -> dict:
    """Calcula el SHA-256 del archivo y lo compara con el esperado.

    Sostiene la trazabilidad de procedencia (CA-01): confirma que el CSV
    cargado es exactamente el documentado en ``docs/data-lineage.md``.
    """
    ruta = Path(ruta)
    sha = hashlib.sha256()
    with ruta.open("rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            sha.update(bloque)
    calculado = sha.hexdigest()
    return {"hash": calculado, "coincide": calculado == hash_esperado}


def reporte_faltantes(df: pd.DataFrame) -> pd.DataFrame:
    """Conteo y porcentaje de valores faltantes por columna (CA-04).

    Devuelve todas las columnas ordenadas de mayor a menor porcentaje de nulos.
    """
    n_nulos = df.isna().sum()
    pct = (n_nulos / len(df) * 100).round(1)
    tabla = pd.DataFrame({
        "variable": df.columns,
        "n_nulos": n_nulos.values,
        "pct_nulos": pct.values,
    })
    return tabla.sort_values("pct_nulos", ascending=False).reset_index(drop=True)


def reporte_duplicados(df: pd.DataFrame, clave: str = "id") -> dict:
    """Cuenta duplicados por clave y filas duplicadas exactas (CA-05)."""
    dup_clave = int(df[clave].duplicated().sum()) if clave in df.columns else None
    return {"clave": clave, "dup_clave": dup_clave, "dup_fila": int(df.duplicated().sum())}


def chequear_inconsistencias(df: pd.DataFrame) -> pd.DataFrame:
    """Reglas de rango y validez declaradas para la base (CA-06).

    Cada regla reporta cuántas filas la violan. Si una columna no está, la
    regla se marca como no evaluada.
    """
    reglas = []

    def agregar(nombre, columna, mascara_violacion, detalle_ok):
        if columna not in df.columns:
            reglas.append({"regla": nombre, "n_violaciones": None,
                           "detalle": f"columna '{columna}' ausente — no evaluada"})
            return
        n = int(mascara_violacion.sum())
        reglas.append({"regla": nombre, "n_violaciones": n,
                       "detalle": detalle_ok if n == 0 else f"{n} filas fuera de rango"})

    col_precio = "price_clp" if "price_clp" in df.columns else "price"
    if col_precio in df.columns:
        agregar("precio > 0", col_precio, df[col_precio] <= 0, "todos los precios > 0")
    else:
        agregar("precio > 0", col_precio, pd.Series(dtype=bool), "")

    if "estimated_occupancy_l365d" in df.columns:
        occ = df["estimated_occupancy_l365d"]
        agregar("ocupación en [0, 255]", "estimated_occupancy_l365d",
                (occ < 0) | (occ > TOPE_OCUPACION), "ocupación dentro de [0, 255]")

    agregar("capacidad (accommodates) >= 1", "accommodates",
            df.get("accommodates", pd.Series(dtype=float)) < 1, "capacidad >= 1")
    agregar("dormitorios (bedrooms) >= 0", "bedrooms",
            df.get("bedrooms", pd.Series(dtype=float)) < 0, "dormitorios >= 0")

    return pd.DataFrame(reglas)


def _uso_variable(nombre: str) -> str:
    if nombre in IDENTIFICADORES:
        return "identificador"
    if nombre in OBJETIVO:
        return "objetivo"
    if nombre in INSUMOS_OBJETIVO:
        return "insumo_objetivo (P-03)"
    return "predictor_permitido (P-04)"


def clasificar_variables(df: pd.DataFrame, columnas=None) -> pd.DataFrame:
    """Perfil de variables con su uso según las reglas del profesor (CA-03, CA-10).

    Reutiliza ``validar_dataset.perfilar`` para dtype/rol/únicos/%nulos y agrega
    la columna ``uso`` que distingue objetivo, insumos del objetivo (no usables
    como predictores, P-03), identificadores y predictores permitidos (P-04).
    """
    sub = df if columnas is None else df[list(columnas)]
    perfil = validar_dataset.perfilar(sub)
    perfil["uso"] = perfil["variable"].map(_uso_variable)
    return perfil
