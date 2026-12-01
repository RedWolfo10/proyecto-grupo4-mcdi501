"""Pruebas de la generación del CSV publicable (ofuscación para repo público)."""

import unittest

import pandas as pd

from mcdi501.data import generar_publicable as gp


class TestGenerarPublicable(unittest.TestCase):
    def test_seudonimo_estable_y_no_reversible(self):
        s1 = gp.seudonimo_estable(1226526)
        s2 = gp.seudonimo_estable(1226526)
        self.assertEqual(s1, s2)                 # determinista
        self.assertNotEqual(s1, "1226526")       # no es el id original
        self.assertEqual(len(s1), 12)

    def test_ofusca_id_y_redondea_geo(self):
        df = pd.DataFrame({
            "id": [1226526, 1300359],
            "latitude": [-33.42681, -33.43005],
            "longitude": [-70.60961, -70.61772],
            "price_clp": [50000.0, 60000.0],
        })
        pub = gp.generar_publicable(df)
        # id ya no es el original ni numérico
        self.assertFalse(pd.api.types.is_numeric_dtype(pub["id"]))
        self.assertNotIn(1226526, pub["id"].tolist())
        # geo redondeada a 2 decimales
        self.assertEqual(pub["latitude"].tolist(), [-33.43, -33.43])
        self.assertEqual(pub["longitude"].tolist(), [-70.61, -70.62])
        # no muta la entrada
        self.assertEqual(df["id"].tolist(), [1226526, 1300359])


if __name__ == "__main__":
    unittest.main()
