
import unittest

from src.modelo.Tablero import Tablero
from src.modelo.Minas import MinasFijas


class TestTablero(unittest.TestCase):

    def test_obtener(self):
        tablero = Tablero(4, 4, 0)

        self.assertEqual(tablero.obtener(0, 0).fila, 0)
        self.assertIsNone(tablero.obtener(-1, 0))
        self.assertIsNone(tablero.obtener(0, 4))

    def test_dimensiones(self):
        tablero = Tablero(4, 5, 0)

        self.assertEqual(tablero.filas, 4)
        self.assertEqual(tablero.columnas, 5)
        self.assertEqual(tablero.total, 20)

    def test_dimensiones_invalidas(self):
        with self.assertRaises(ValueError):
            Tablero(0, 5, 0)

        with self.assertRaises(ValueError):
            Tablero(5, 0, 0)

    def test_cantidad_minas_invalida(self):
        with self.assertRaises(ValueError):
            Tablero(3, 3, -1)

        with self.assertRaises(ValueError):
            Tablero(3, 3, 9)

    def test_colocar_minas_fijas(self):
        estrategia = MinasFijas([(0, 0), (2, 2)])
        tablero = Tablero(3, 3, 2, estrategia)

        self.assertEqual(len(tablero.casillas_con_mina()), 2)
        self.assertTrue(tablero.obtener(0, 0).es_mina)
        self.assertTrue(tablero.obtener(2, 2).es_mina)

    def test_vecinas(self):
        tablero = Tablero(3, 3, 0)

        self.assertEqual(len(tablero.vecinas(0, 0)), 3)
        self.assertEqual(len(tablero.vecinas(0, 1)), 5)
        self.assertEqual(len(tablero.vecinas(1, 1)), 8)

    def test_contar_minas_vecinas(self):
        estrategia = MinasFijas([(0, 0), (0, 2), (2, 2)])
        tablero = Tablero(3, 3, 3, estrategia)

        self.assertEqual(
            tablero.contar_minas_vecinas(1, 1), 3
        )

        self.assertEqual(
            tablero.obtener(1, 1).minas_vecinas, 3
        )

    def test_expansion_desde_casilla_vacia(self):
        estrategia = MinasFijas([(2, 2)])
        tablero = Tablero(3, 3, 1, estrategia)

        descubiertas = tablero.descubrir_en_bloque(0, 0)

        self.assertEqual(len(descubiertas), 8)
        self.assertEqual(tablero.seguras_sin_descubrir(), 0)

        for casilla in descubiertas:
            self.assertFalse(casilla.es_mina)
            self.assertTrue(casilla.descubierta)

    def test_casilla_con_numero_no_expande(self):
        estrategia = MinasFijas([(0, 0)])
        tablero = Tablero(3, 3, 1, estrategia)

        descubiertas = tablero.descubrir_en_bloque(1, 1)

        self.assertEqual(len(descubiertas), 1)
        self.assertTrue(tablero.obtener(1, 1).descubierta)
        self.assertEqual(tablero.seguras_sin_descubrir(), 7)

    def test_expansion_respeta_banderas(self):
        estrategia = MinasFijas([(2, 2)])
        tablero = Tablero(3, 3, 1, estrategia)

        marcada = tablero.obtener(0, 1)
        marcada.alternar_bandera()

        descubiertas = tablero.descubrir_en_bloque(0, 0)

        self.assertTrue(marcada.con_bandera)
        self.assertFalse(marcada.descubierta)
        self.assertNotIn(marcada, descubiertas)

    def test_descubrir_mina_no_la_expande(self):
        estrategia = MinasFijas([(0, 0)])
        tablero = Tablero(3, 3, 1, estrategia)

        descubiertas = tablero.descubrir_en_bloque(0, 0)

        self.assertEqual(descubiertas, [])
        self.assertEqual(tablero.seguras_sin_descubrir(), 8)


if __name__ == "__main__":
    unittest.main()
