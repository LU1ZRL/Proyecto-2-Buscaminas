
"""Mide el tiempo de la partida."""

import time


class Cronometro:
    def __init__(self, reloj=None):
        """Inicializa el cronómetro.

        Args:
            reloj: Función que proporciona el tiempo actual.
                   Permite simular el paso del tiempo en las pruebas.
        """
        self.reloj = reloj if reloj is not None else time.monotonic
        self.inicio = None
        self.fin = None

    def iniciar(self):
        """Inicia el cronómetro si todavía no ha comenzado."""
        if self.inicio is None:
            self.inicio = self.reloj()

    def detener(self):
        """Detiene el cronómetro si está en funcionamiento."""
        if self.inicio is not None and self.fin is None:
            self.fin = self.reloj()

    def reiniciar(self):
        """Restablece el cronómetro."""
        self.inicio = None
        self.fin = None

    @property
    def tiempo_transcurrido(self):
        """Devuelve el tiempo transcurrido en segundos."""
        if self.inicio is None:
            return 0

        final = self.fin if self.fin is not None else self.reloj()
        return final - self.inicio
