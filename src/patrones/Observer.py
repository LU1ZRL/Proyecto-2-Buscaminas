
"""Observer:

El controlador avisa cuando ocurre algun cambio y la vista
se suscribe con una funcion para enterarse asi el controlador
no necesita conocer directamente a la vista.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class PartidaNueva:
    """Se inicio una partida, la vista prepara el tablero."""
    filas: int
    columnas: int
    minas: int


@dataclass(frozen=True)
class CasillaCambiada:
    """Una casilla se descubrio o se le cambio la bandera."""
    casilla: object


@dataclass(frozen=True)
class InfoActualizada:
    """Se actualizo el contador de minas o el tiempo."""
    minas_restantes: int  # minas menos banderas
    segundos: int


@dataclass(frozen=True)
class PartidaGanada:
    """Se encontraron todas las casillas sin mina."""


@dataclass(frozen=True)
class PartidaPerdida:
    """Se descubrio una mina."""
    minas: tuple


class Observable:

    def __init__(self):
        # lista de observadores que estan suscritos
        self._observadores = []

    def suscribir(self, observador):
        """Agrega un observador a la lista"""

        if observador not in self._observadores:
            self._observadores.append(observador)

    def desuscribir(self, observador):
        """Quita al observador de la lista"""

        if observador in self._observadores:
            self._observadores.remove(observador)

    def notificar(self, evento):
        """Envia el evento a los observadores"""

        for observador in list(self._observadores):
            observador(evento)
