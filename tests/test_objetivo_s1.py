"""Pruebas del objetivo binario de alta ocupación (S1-T0, DIS-MCDI501-003)."""

import hashlib
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd

from mcdi501.data import objetivo_s1 as obj

CSV_REAL = (Path(__file__).resolve().parents[1]
            / "data/processed/listings_procesado_publicable.csv")
HASH_REAL = obj.HASH_ENTRADA_DEF


def _df_juguete():
    return pd.DataFrame({
        "id": ["c", "a", "b"],
        "estimated_occupancy_l365d": [173, 174, 175],
        "price_clp": [1.0, 2.0, 3.0],
        "reviews_per_month": [0.1, 0.2, 0.3],
    })


class TestConstruir(unittest.TestCase):
    def test_umbral_173_174_175(self):
        d = obj.construir_objetivo(_df_juguete())
        uso = dict(zip(d["id"], d["alta_ocupacion"]))
        self.assertEqual(uso["c"], 0)   # 173 -> 0
        self.assertEqual(uso["a"], 1)   # 174 -> 1
        self.assertEqual(uso["b"], 1)   # 175 -> 1

    def test_sin_nulos_y_columnas(self):
        entrada = _df_juguete()
        d = obj.construir_objetivo(entrada)
        self.assertEqual(list(d.columns), obj.COLUMNAS_DERIVADO)
        self.assertFalse(d.isna().any().any())
        self.assertIn("price_clp", entrada.columns)  # no muta la entrada

    def test_sin_columnas_adicionales(self):
        d = obj.construir_objetivo(_df_juguete())
        extra = set(d.columns) - set(obj.COLUMNAS_DERIVADO)
        self.assertEqual(extra, set())
        for fuga in ("reviews_per_month", "price_clp", "minimum_nights"):
            self.assertNotIn(fuga, d.columns)

    def test_orden_estable(self):
        d = obj.construir_objetivo(_df_juguete())
        self.assertEqual(d["id"].tolist(), ["a", "b", "c"])  # ordenado por id


class TestArtefactoReal(unittest.TestCase):
    @unittest.skipUnless(CSV_REAL.exists(), "CSV publicable no disponible")
    def test_cifra_control_real(self):
        df = pd.read_csv(CSV_REAL)
        r = obj.resumen_objetivo(obj.construir_objetivo(df))
        self.assertEqual(r["n"], 3313)
        self.assertEqual(r["positivos"], 858)

    @unittest.skipUnless(CSV_REAL.exists(), "CSV publicable no disponible")
    def test_idempotencia_sha256(self):
        with TemporaryDirectory() as d:
            s1 = Path(d) / "t1.csv"
            s2 = Path(d) / "t2.csv"
            obj.generar_artefacto(CSV_REAL, HASH_REAL, s1)
            obj.generar_artefacto(CSV_REAL, HASH_REAL, s2)
            h1 = hashlib.sha256(s1.read_bytes()).hexdigest()
            h2 = hashlib.sha256(s2.read_bytes()).hexdigest()
            self.assertEqual(h1, h2)

    @unittest.skipUnless(CSV_REAL.exists(), "CSV publicable no disponible")
    def test_hash_entrada_incorrecto(self):
        with TemporaryDirectory() as d:
            salida = Path(d) / "out.csv"
            with self.assertRaises(ValueError):
                obj.generar_artefacto(CSV_REAL, "0" * 64, salida)
            self.assertFalse(salida.exists())  # no se escribió nada

    @unittest.skipUnless(CSV_REAL.exists(), "CSV publicable no disponible")
    def test_conserva_salida_ante_error(self):
        # Genera un artefacto valido; luego fuerza fallo de cifra y verifica que queda intacto.
        with TemporaryDirectory() as d:
            salida = Path(d) / "out.csv"
            obj.generar_artefacto(CSV_REAL, HASH_REAL, salida)
            contenido_previo = salida.read_bytes()
            orig = obj.POSITIVOS_ESPERADOS
            try:
                obj.POSITIVOS_ESPERADOS = 999999  # fuerza fallo de validacion
                with self.assertRaises(ValueError):
                    obj.generar_artefacto(CSV_REAL, HASH_REAL, salida)
            finally:
                obj.POSITIVOS_ESPERADOS = orig
            self.assertEqual(salida.read_bytes(), contenido_previo)  # intacto


if __name__ == "__main__":
    unittest.main()
