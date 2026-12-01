"""Genera una versión publicable del procesado para la Sumativa 1.

Convierte `listings_procesado.csv` (heredado de MCDI500) en
`listings_procesado_publicable.csv`, apto para un repositorio PÚBLICO:

- `id` (identificador real del anuncio en Airbnb) → seudónimo determinista
  (SHA-256 truncado). Rompe el vínculo con el anuncio original pero es estable
  y reproducible (mismo id → mismo seudónimo).
- `host_id` ya viene seudonimizado desde MCDI500; se conserva.
- `latitude`/`longitude` se redondean a 2 decimales (~1 km) para no exponer la
  ubicación exacta del inmueble. El análisis usa `neighbourhood_cleansed`, no la
  coordenada exacta, así que no se pierde información relevante.

Uso:
    python -m mcdi501.data.generar_publicable ENTRADA.csv SALIDA.csv
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

import pandas as pd

GEO_DECIMALES = 2


def seudonimo_estable(valor, largo: int = 12) -> str:
    """SHA-256 truncado del valor. Determinista entre ejecuciones y máquinas."""
    return hashlib.sha256(str(valor).encode("utf-8")).hexdigest()[:largo]


def generar_publicable(df: pd.DataFrame) -> pd.DataFrame:
    """Devuelve una copia publicable (no modifica el DataFrame de entrada)."""
    pub = df.copy()
    if "id" in pub.columns:
        pub["id"] = pub["id"].map(seudonimo_estable)
    for col in ("latitude", "longitude"):
        if col in pub.columns:
            pub[col] = pub[col].round(GEO_DECIMALES)
    return pub


def main(argv=None):
    argv = argv if argv is not None else sys.argv[1:]
    if len(argv) != 2:
        sys.exit("Uso: python -m mcdi501.data.generar_publicable ENTRADA.csv SALIDA.csv")
    entrada, salida = Path(argv[0]), Path(argv[1])
    df = pd.read_csv(entrada)
    pub = generar_publicable(df)
    pub.to_csv(salida, index=False)
    sha = hashlib.sha256(salida.read_bytes()).hexdigest()
    print(f"Escrito: {salida} ({pub.shape[0]} filas x {pub.shape[1]} columnas)")
    print(f"SHA-256: {sha}")


if __name__ == "__main__":
    main()
