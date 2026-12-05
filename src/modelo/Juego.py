
"""Lógica principal de una partida de Buscaminas."""

from enum import Enum

from .Tablero import Tablero
from .Cronometro import Cronometro
from .Casilla import EstadoCasilla
from .Nivel import FACIL
from .Minas import MinasAleatorias


class EstadoJuego(Enum):
    """Estados posibles de una partida."""

    EN_CURSO = "en_curso"
    GANADA = "ganada"
    PERDIDA = "perdida"


class Juego:
    """Coordina el tablero, los movimientos y el cronómetro."""

    def __init__(self, nivel=FACIL, estrategia=None, cronometro=None):
        """Prepara una partida nueva.

        Args:
            nivel: Configuración de dificultad.
            estrategia: Estrategia para colocar las minas.
            cronometro: Cronómetro de la partida.
        """
        self.nivel = nivel
        self.estrategia = (
            estrategia if estrategia is not None else MinasAleatorias()
        )
        self.cronometro = (
            cronometro if cronometro is not None else Cronometro()
        )

        self.estado = EstadoJuego.EN_CURSO
        self.tablero = Tablero(
            nivel.filas,
            nivel.columnas,
            nivel.minas,
            self.estrategia
        )

    @property
    def terminado(self):
        """Indica si la partida ya terminó."""
        return self.estado != EstadoJuego.EN_CURSO

    @property
    def tiempo_transcurrido(self):
        """Devuelve el tiempo transcurrido de la partida."""
        return self.cronometro.tiempo_transcurrido

    def descubrir(self, fila, columna):
        """Intenta descubrir una casilla.

        Si contiene una mina, termina la partida.
        Si está vacía, expande el descubrimiento a sus vecinas.

        Returns:
            list: Casillas que fueron descubiertas.
                  Una lista vacía si el movimiento no fue válido.
        """
        if self.terminado:
            return []

        casilla = self.tablero.obtener(fila, columna)

        if casilla is None:
            return []

        if casilla.estado != EstadoCasilla.CUBIERTA:
            return []

        # El cronómetro comienza con el primer movimiento válido.
        self.cronometro.iniciar()

        # Si contiene una mina, el jugador pierde.
        if casilla.es_mina:
            casilla.descubrir()
            self.finalizar(EstadoJuego.PERDIDA)
            return [casilla]

        # Si es segura, se descubre y se expande si está vacía.
        descubiertas = self.tablero.descubrir_en_bloque(
            fila, columna
        )

        self.verificar_victoria()

        return descubiertas

    def alternar_bandera(self, fila, columna):
        """Pone o quita una bandera de una casilla.

        Returns:
            bool: True si cambió el estado; False en caso contrario.
        """
        if self.terminado:
            return False

        casilla = self.tablero.obtener(fila, columna)

        if casilla is None:
            return False

        return casilla.alternar_bandera()

    def verificar_victoria(self):
        """Comprueba si todas las casillas seguras fueron descubiertas.

        Returns:
            bool: True si el jugador ganó; False en caso contrario.
        """
        if self.terminado:
            return self.estado == EstadoJuego.GANADA

        if self.tablero.seguras_sin_descubrir() == 0:
            self.finalizar(EstadoJuego.GANADA)
            return True

        return False

    def finalizar(self, estado):
        """Finaliza la partida y detiene el cronómetro.

        Args:
            estado: Estado final de la partida.
        """
        if self.terminado:
            return

        if estado not in (EstadoJuego.GANADA, EstadoJuego.PERDIDA):
            raise ValueError("Estado final no válido")

        self.estado = estado
        self.cronometro.detener()

    def reiniciar(self, nivel=None):
        """Prepara una partida nueva.

        Args:
            nivel: Nuevo nivel. Si no se indica, conserva el actual.
        """
        if nivel is not None:
            self.nivel = nivel

        self.cronometro.reiniciar()
        self.estado = EstadoJuego.EN_CURSO

        self.tablero = Tablero(
            self.nivel.filas,
            self.nivel.columnas,
            self.nivel.minas,
            self.estrategia
        )
