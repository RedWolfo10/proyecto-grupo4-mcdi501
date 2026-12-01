"""Objetivo binario de alta ocupación (Sumativa 1, MCDI501).

Genera el artefacto derivado `target-high-occupancy` a partir del procesado publicable:
`alta_ocupacion = (estimated_occupancy_l365d >= 174)` (regla P-02).

Diseño: DIS-MCDI501-003. Funciones puras + escritura atómica + CLI.
- La ocupación estimada se conserva SOLO para trazabilidad (no es predictor, P-03).
- El umbral 174 está bajo el tope de censura 255, así que el objetivo binario no se ve
  afectado por la censura (P-11).

Uso:
    python -m mcdi501.data.objetivo_s1 [ENTRADA.csv SALIDA.csv]
"""

from __future__ import annotations

import hashlib
import os
import sys
import tempfile
from pathlib import Path

import pandas as pd

from mcdi501.data.calidad_s1 import verificar_hash

UMBRAL_ALTA_OCUPACION = 174
COLUMNAS_DERIVADO = ["id", "alta_ocupacion", "estimated_occupancy_l365d"]

# Cifra de control invariable (P-02).
N_ESPERADO = 3313
POSITIVOS_ESPERADOS = 858

# Rutas por defecto, relativas a la raíz del repo de entregables.
_RAIZ = Path(__file__).resolve().parents[3]
RUTA_ENTRADA_DEF = _RAIZ / "data/processed/listings_procesado_publicable.csv"
RUTA_SALIDA_DEF = _RAIZ / "data/derived/target-high-occupancy/target_high_occupancy.csv"
HASH_ENTRADA_DEF = "4748308320625a2f7c61214b5488f3433b9b35183d85ebf34522781e136c1c1d"


def construir_objetivo(df: pd.DataFrame) -> pd.DataFrame:
    """Devuelve el derivado con `id, alta_ocupacion, estimated_occupancy_l365d`.

    No muta la entrada. Orden estable por `id`, sin índice. `alta_ocupacion` es 0/1.
    """
    faltantes = [c for c in ("id", "estimated_occupancy_l365d") if c not in df.columns]
    if faltantes:
        raise KeyError(f"Faltan columnas en la entrada: {faltantes}")
    occ = df["estimated_occupancy_l365d"]
    salida = pd.DataFrame({
        "id": df["id"].values,
        "alta_ocupacion": (occ >= UMBRAL_ALTA_OCUPACION).astype(int).values,
        "estimated_occupancy_l365d": occ.values,
    })
    return salida.sort_values("id", kind="mergesort").reset_index(drop=True)


def resumen_objetivo(derivado: pd.DataFrame) -> dict:
    """Cifra de control: n, positivos, porcentaje."""
    n = len(derivado)
    positivos = int(derivado["alta_ocupacion"].sum())
    pct = round(positivos / n * 100, 1) if n else 0.0
    return {"n": n, "positivos": positivos, "pct": pct}


def _sha256(ruta: Path) -> str:
    sha = hashlib.sha256()
    with Path(ruta).open("rb") as f:
        for bloque in iter(lambda: f.read(1 << 20), b""):
            sha.update(bloque)
    return sha.hexdigest()


def generar_artefacto(ruta_entrada, hash_esperado, ruta_salida) -> dict:
    """Genera el artefacto con escritura atómica y validación previa (D-01, D-03).

    1) verifica el hash de la entrada antes de leer; si no coincide, lanza sin tocar la salida.
    2) construye el derivado.
    3) escribe a un temporal en el directorio destino (LF, sin índice).
    4) valida n y positivos sobre el temporal; si falla, borra el temporal y conserva la
       salida anterior.
    5) reemplaza atómicamente el destino.
    Devuelve el resumen + el SHA-256 del archivo de salida.
    """
    ruta_entrada, ruta_salida = Path(ruta_entrada), Path(ruta_salida)

    verif = verificar_hash(ruta_entrada, hash_esperado)
    if not verif["coincide"]:
        raise ValueError(
            f"Hash de entrada no coincide.\n  esperado: {hash_esperado}\n  actual:   {verif['hash']}\n"
            "La salida existente NO se modificó."
        )

    df = pd.read_csv(ruta_entrada)
    derivado = construir_objetivo(df)

    ruta_salida.parent.mkdir(parents=True, exist_ok=True)
    tmp = tempfile.NamedTemporaryFile(
        mode="w", dir=ruta_salida.parent, prefix=".tmp_target_", suffix=".csv",
        delete=False, newline="", encoding="utf-8",
    )
    tmp_path = Path(tmp.name)
    try:
        derivado.to_csv(tmp, index=False, lineterminator="\n")
        tmp.close()
        # Validación sobre el temporal (relee para validar lo realmente escrito).
        comprob = pd.read_csv(tmp_path)
        resumen = resumen_objetivo(comprob)
        if resumen["n"] != N_ESPERADO or resumen["positivos"] != POSITIVOS_ESPERADOS:
            raise ValueError(
                f"Cifra de control invalida: {resumen}. Esperado n={N_ESPERADO}, "
                f"positivos={POSITIVOS_ESPERADOS}. Salida anterior conservada."
            )
        os.replace(tmp_path, ruta_salida)
    except Exception:
        if tmp_path.exists():
            tmp_path.unlink()
        raise

    resumen["sha256"] = _sha256(ruta_salida)
    return resumen


def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    entrada = Path(argv[0]) if len(argv) >= 1 else RUTA_ENTRADA_DEF
    salida = Path(argv[1]) if len(argv) >= 2 else RUTA_SALIDA_DEF
    try:
        r = generar_artefacto(entrada, HASH_ENTRADA_DEF, salida)
    except Exception as e:
        print(f"ERROR: {type(e).__name__}: {e}", file=sys.stderr)
        return 1
    print(f"Artefacto: {salida}")
    print(f"Filas: {r['n']} | Positivos (alta ocupacion >=174): {r['positivos']} ({r['pct']}%)")
    print(f"SHA-256 salida: {r['sha256']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
