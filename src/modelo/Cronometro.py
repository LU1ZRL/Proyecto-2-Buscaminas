"""Mide el tiempo de la partida.
"""
import time

class Cronometro:
    def __init__(self, reloj=None):
        """Guarda el reloj e inicializa inicio y fin.
        """
        self.reloj = reloj or time.monotonic
        self.inicio = None
        self.fin = None

    def iniciar(self):
        if self.inicio is None:
            self.inicio = self.reloj()

    def detener(self):
        if self.inicio is not None and self._fin is None:
            self.fin = self._reloj()

    def reiniciar(self):
        self._inicio = None
        self._fin = None