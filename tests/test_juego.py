
import unittest

from src.modelo.Juego import Juego, EstadoJuego
from src.modelo.Nivel import Nivel
from src.modelo.Minas import MinasFijas
from src.modelo.Cronometro import Cronometro

class TestJuego(unittest.TestCase):

    def crear_juego(self, posiciones):
        """Crea un tablero pequeño con minas en posiciones conocidas."""
        nivel = Nivel("Prueba", 3, 3, len(posiciones))
        estrategia = MinasFijas(posiciones)

        return Juego(nivel, estrategia)

    def test_estado_inicial(self):
        juego = self.crear_juego([(2, 2)])

        self.assertEqual(juego.estado, EstadoJuego.EN_CURSO)
        self.assertFalse(juego.terminado)
        self.assertEqual(juego.tiempo_transcurrido, 0)

    def test_descubrir_casilla_segura(self):
        juego = self.crear_juego([(0, 1)])

        descubiertas = juego.descubrir(0, 0)

        self.assertTrue(juego.tablero.obtener(0, 0).descubierta)
        self.assertNotEqual(descubiertas, [])
        self.assertEqual(juego.estado, EstadoJuego.EN_CURSO)

    def test_descubrir_mina_produce_derrota(self):
        juego = self.crear_juego([(0, 0)])

        descubiertas = juego.descubrir(0, 0)

        self.assertEqual(juego.estado, EstadoJuego.PERDIDA)
        self.assertTrue(juego.terminado)
        self.assertTrue(juego.tablero.obtener(0, 0).descubierta)
        self.assertEqual(len(descubiertas), 1)

    def test_descubrir_casilla_vacia_expande(self):
        juego = self.crear_juego([(2, 2)])

        descubiertas = juego.descubrir(0, 0)

        self.assertEqual(len(descubiertas), 8)
        self.assertEqual(juego.tablero.seguras_sin_descubrir(), 0)
        self.assertEqual(juego.estado, EstadoJuego.GANADA)

    def test_colocar_bandera(self):
        juego = self.crear_juego([(2, 2)])

        resultado = juego.alternar_bandera(0, 0)

        self.assertTrue(resultado)
        self.assertTrue(juego.tablero.obtener(0, 0).con_bandera)

    def test_quitar_bandera(self):
        juego = self.crear_juego([(2, 2)])
        juego.alternar_bandera(0, 0)

        resultado = juego.alternar_bandera(0, 0)

        self.assertTrue(resultado)
        self.assertFalse(juego.tablero.obtener(0, 0).con_bandera)

    def test_no_descubrir_casilla_con_bandera(self):
        juego = self.crear_juego([(2, 2)])
        juego.alternar_bandera(0, 0)

        descubiertas = juego.descubrir(0, 0)

        self.assertEqual(descubiertas, [])
        self.assertTrue(juego.tablero.obtener(0, 0).con_bandera)

    def test_no_mover_fuera_del_tablero(self):
        juego = self.crear_juego([(2, 2)])

        self.assertEqual(juego.descubrir(-1, 0), [])
        self.assertEqual(juego.descubrir(0, 3), [])
        self.assertFalse(juego.alternar_bandera(-1, 0))
        self.assertFalse(juego.alternar_bandera(0, 3))

    def test_no_hay_movimientos_despues_de_perder(self):
        juego = self.crear_juego([(0, 0)])
        juego.descubrir(0, 0)

        resultado = juego.descubrir(1, 1)
        bandera = juego.alternar_bandera(1, 1)

        self.assertEqual(resultado, [])
        self.assertFalse(bandera)
        self.assertFalse(juego.tablero.obtener(1, 1).descubierta)

    def test_no_hay_movimientos_despues_de_ganar(self):
        juego = self.crear_juego([(2, 2)])
        juego.descubrir(0, 0)

        resultado = juego.descubrir(2, 2)
        bandera = juego.alternar_bandera(2, 2)

        self.assertEqual(resultado, [])
        self.assertFalse(bandera)
        self.assertEqual(juego.estado, EstadoJuego.GANADA)

    def test_reiniciar_partida(self):
        juego = self.crear_juego([(0, 0)])
        juego.descubrir(0, 0)

        juego.reiniciar()

        self.assertEqual(juego.estado, EstadoJuego.EN_CURSO)
        self.assertFalse(juego.terminado)
        self.assertEqual(juego.tiempo_transcurrido, 0)
        self.assertFalse(juego.tablero.obtener(0, 0).descubierta)

    def test_reiniciar_con_otro_nivel(self):
        juego = self.crear_juego([(0, 0)])
        nuevo_nivel = Nivel("Nuevo", 4, 4, 2)
        nueva_estrategia = MinasFijas([(0, 0), (3, 3)])
        juego.estrategia = nueva_estrategia

        juego.reiniciar(nuevo_nivel)

        self.assertEqual(juego.nivel, nuevo_nivel)
        self.assertEqual(juego.tablero.filas, 4)
        self.assertEqual(juego.tablero.columnas, 4)
        self.assertEqual(len(juego.tablero.casillas_con_mina()), 2)


    def test_bandera_no_inicia_cronometro(self):
        tiempo = [100]
        cronometro = Cronometro(reloj=lambda: tiempo[0])

        nivel = Nivel("Prueba", 3, 3, 1)
        estrategia = MinasFijas([(0, 1)])
        juego = Juego(nivel, estrategia, cronometro)

        juego.alternar_bandera(0, 0)

        self.assertIsNone(cronometro.inicio)
        self.assertEqual(juego.tiempo_transcurrido, 0)

    def test_cronometro_inicia_al_descubrir(self):
        tiempo = [100]
        cronometro = Cronometro(reloj=lambda: tiempo[0])

        nivel = Nivel("Prueba", 3, 3, 1)
        estrategia = MinasFijas([(0, 1)])
        juego = Juego(nivel, estrategia, cronometro)

        juego.descubrir(0, 0)

        self.assertEqual(cronometro.inicio, 100)

        tiempo[0] = 105
        self.assertEqual(juego.tiempo_transcurrido, 5)

    def test_cronometro_se_detiene_al_perder(self):
        tiempo = [100]
        cronometro = Cronometro(reloj=lambda: tiempo[0])

        nivel = Nivel("Prueba", 3, 3, 1)
        estrategia = MinasFijas([(0, 1)])
        juego = Juego(nivel, estrategia, cronometro)

        juego.descubrir(0, 0)

        tiempo[0] = 105
        juego.descubrir(0, 1)

        self.assertEqual(juego.estado, EstadoJuego.PERDIDA)
        self.assertEqual(juego.tiempo_transcurrido, 5)

        tiempo[0] = 110
        self.assertEqual(juego.tiempo_transcurrido, 5)


    def test_cronometro_se_detiene_al_ganar(self):
        tiempo = [100]
        cronometro = Cronometro(reloj=lambda: tiempo[0])

        nivel = Nivel("Prueba", 3, 3, 1)
        estrategia = MinasFijas([(2, 2)])
        juego = Juego(nivel, estrategia, cronometro)

        # Primera jugada: descubre un número, pero no gana.
        juego.descubrir(1, 1)

        tiempo[0] = 105

        # Segunda jugada: descubre una zona vacía y gana.
        juego.descubrir(0, 0)

        self.assertEqual(juego.estado, EstadoJuego.GANADA)
        self.assertEqual(juego.tiempo_transcurrido, 5)

        tiempo[0] = 110
        self.assertEqual(juego.tiempo_transcurrido, 5)



if __name__ == "__main__":
    unittest.main()
