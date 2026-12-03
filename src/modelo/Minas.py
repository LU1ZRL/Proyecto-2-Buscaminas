"""Pone las minas.
"""

import random
from abc import ABC, abstractmethod

class EstrategiaMinas(ABC):
    @abstractmethod
    def colocar(self, casillas, cantidad):
        """Marca 'cantidad' casillas como mina.
            """

class MinasAleatorias(EstrategiaMinas):
    """Elige al azar 'cantidad' casillas distintas 
    y las vuelve mina.
    """
    def colocar(self, casillas, cantidad):
        if cantidad > len(casillas):
            raise ValueError("Hay más minas que casillas")
        for c in random.sample(casillas, cantidad):
            c.poner_mina()

class MinasFijas(EstrategiaMinas):
    def __init__(self, posiciones):
        self.posiciones = set(posiciones)

    def colocar(self, casillas, cantidad):
        colocadas = 0
        for c in casillas:
            if (c.fila, c.columna) in self.posiciones:
                c.poner_mina()
                colocadas += 1
            if colocadas != len(self.posiciones):
                raise ValueError("Alguna posición está fuera del tablero")
