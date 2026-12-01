"""Pruebas de las utilidades de calidad de la Sumativa 1 (S1-T1)."""

import hashlib
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd

from mcdi501.data import calidad_s1


class TestVerificarHash(unittest.TestCase):
    def test_coincide_y_no_coincide(self):
        with TemporaryDirectory() as d:
            ruta = Path(d) / "x.csv"
            contenido = b"a,b\n1,2\n"
            ruta.write_bytes(contenido)
            esperado = hashlib.sha256(contenido).hexdigest()
            self.assertTrue(calidad_s1.verificar_hash(ruta, esperado)["coincide"])
            self.assertFalse(calidad_s1.verificar_hash(ruta, "0" * 64)["coincide"])


class TestDuplicados(unittest.TestCase):
    def test_cuenta_id_y_fila(self):
        df = pd.DataFrame({"id": [1, 2, 2, 3], "v": [10, 20, 20, 30]})
        r = calidad_s1.reporte_duplicados(df, clave="id")
        self.assertEqual(r["dup_clave"], 1)   # el id 2 repetido
        self.assertEqual(r["dup_fila"], 1)    # la fila (2,20) repetida


class TestInconsistencias(unittest.TestCase):
    def test_detecta_precio_y_ocupacion(self):
        df = pd.DataFrame({
            "price_clp": [100.0, -5.0, 0.0],
            "estimated_occupancy_l365d": [10, 300, 255],
            "accommodates": [2, 1, 3],
            "bedrooms": [1.0, 0.0, 2.0],
        })
        tabla = calidad_s1.chequear_inconsistencias(df)
        por_regla = dict(zip(tabla["regla"], tabla["n_violaciones"]))
        self.assertEqual(por_regla["precio > 0"], 2)             # -5 y 0
        self.assertEqual(por_regla["ocupación en [0, 255]"], 1)  # 300


class TestClasificarVariables(unittest.TestCase):
    def test_etiqueta_fuga_y_permitido(self):
        df = pd.DataFrame({
            "id": [1, 2, 3, 4, 5],
            "reviews_per_month": [0.1, 0.2, 0.3, 0.4, 0.5],
            "price_clp": [10.0, 20.0, 30.0, 40.0, 50.0],
            "estimated_occupancy_l365d": [5, 10, 15, 20, 25],
        })
        perfil = calidad_s1.clasificar_variables(df)
        uso = dict(zip(perfil["variable"], perfil["uso"]))
        self.assertEqual(uso["reviews_per_month"], "insumo_objetivo (P-03)")
        self.assertEqual(uso["price_clp"], "predictor_permitido (P-04)")
        self.assertEqual(uso["estimated_occupancy_l365d"], "objetivo")
        self.assertEqual(uso["id"], "identificador")


if __name__ == "__main__":
    unittest.main()
