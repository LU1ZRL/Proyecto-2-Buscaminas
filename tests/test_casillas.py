
import unittest
from src.modelo.Casilla import Casilla, EstadoCasilla


class TestCasilla(unittest.TestCase):

    def test_estado_inicial(self):
        casilla = Casilla(0, 0)

        self.assertEqual(casilla.estado, EstadoCasilla.CUBIERTA)
        self.assertFalse(casilla.es_mina)
        self.assertEqual(casilla.minas_vecinas, 0)

    def test_poner_mina(self):
        casilla = Casilla(0, 0)

        casilla.poner_mina()

        self.assertTrue(casilla.es_mina)

    def test_quitar_mina(self):
        casilla = Casilla(0, 0)
        casilla.poner_mina()

        casilla.quitar_mina()

        self.assertFalse(casilla.es_mina)

    def test_descubrir(self):
        casilla = Casilla(1, 2)

        resultado = casilla.descubrir()

        self.assertTrue(resultado)
        self.assertTrue(casilla.descubierta)
        self.assertEqual(casilla.estado, EstadoCasilla.DESCUBIERTA)

    def test_no_descubrir_dos_veces(self):
        casilla = Casilla(0, 0)
        casilla.descubrir()

        resultado = casilla.descubrir()

        self.assertFalse(resultado)

    def test_poner_bandera(self):
        casilla = Casilla(0, 0)

        resultado = casilla.alternar_bandera()

        self.assertTrue(resultado)
        self.assertTrue(casilla.con_bandera)
        self.assertEqual(casilla.estado, EstadoCasilla.BANDERA)

    def test_quitar_bandera(self):
        casilla = Casilla(0, 0)
        casilla.alternar_bandera()

        resultado = casilla.alternar_bandera()

        self.assertTrue(resultado)
        self.assertFalse(casilla.con_bandera)
        self.assertEqual(casilla.estado, EstadoCasilla.CUBIERTA)

    def test_no_descubrir_casilla_con_bandera(self):
        casilla = Casilla(0, 0)
        casilla.alternar_bandera()

        resultado = casilla.descubrir()

        self.assertFalse(resultado)
        self.assertTrue(casilla.con_bandera)

    def test_no_poner_bandera_en_casilla_descubierta(self):
        casilla = Casilla(0, 0)
        casilla.descubrir()

        resultado = casilla.alternar_bandera()

        self.assertFalse(resultado)
        self.assertTrue(casilla.descubierta)

    def test_representacion(self):
        casilla = Casilla(2, 3)

        self.assertEqual(repr(casilla), "Casilla(2, 3)")


if __name__ == "__main__":
    unittest.main()
