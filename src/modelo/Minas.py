
"""Estrategias para colocar las minas en el tablero (Strategy).

Contiene el contrato EstrategiaMinas y dos implementaciones:
MinasAleatorias (para jugar) y MinasFijas (para las pruebas).
"""

import random
from abc import ABC, abstractmethod


class EstrategiaMinas(ABC):
    """Contrato que deben cumplir ambas estrategias."""

    @abstractmethod
    def colocar(self, casillas, cantidad):
        """Marca 'cantidad' casillas como mina.

        Args:
            casillas: Todas las casillas del tablero.
            cantidad: Número de minas a colocar.
        """
        pass


class MinasAleatorias(EstrategiaMinas):
    """Coloca las minas al azar, sin repetir casillas."""

    def colocar(self, casillas, cantidad):
        """Elige al azar 'cantidad' casillas distintas.

        Raises:
            ValueError: Si la cantidad no es válida.
        """
        casillas = list(casillas)

        if cantidad < 0 or cantidad > len(casillas):
            raise ValueError("La cantidad de minas no es válida")

        for casilla in random.sample(casillas, cantidad):
            casilla.poner_mina()


class MinasFijas(EstrategiaMinas):
    """Coloca las minas en posiciones conocidas."""

    def __init__(self, posiciones):
        """Guarda las posiciones donde habrá minas.

        Args:
            posiciones: Coordenadas (fila, columna).
        """
        self.posiciones = set(posiciones)

    def colocar(self, casillas, cantidad):
        """Coloca minas en las posiciones indicadas.

        Raises:
            ValueError: Si las posiciones no existen o la cantidad
                        no coincide con las posiciones solicitadas.
        """
        casillas = list(casillas)

        if cantidad != len(self.posiciones):
            raise ValueError(
                "La cantidad de minas no coincide con las posiciones fijas"
            )

        disponibles = {
            (casilla.fila, casilla.columna): casilla
            for casilla in casillas
        }

        faltantes = self.posiciones - disponibles.keys()

        if faltantes:
            raise ValueError(
                f"Hay posiciones fuera del tablero: {faltantes}"
            )

        for posicion in self.posiciones:
            disponibles[posicion].poner_mina()
