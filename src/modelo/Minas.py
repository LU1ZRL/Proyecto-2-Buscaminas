"""Estrategias para colocar las minas en el tablero (Strategy).

Contiene el contrato EstrategiaMinas y dos implementaciones: MinasAleatorias
(para jugar) y MinasFijas(para las pruebas).
"""

import random
from abc import ABC, abstractmethod

class EstrategiaMinas(ABC):
    """Contrato que deben cumplir ambas estrategias.

    Es una clase abstracta: se hereda de ella. 
    """

    @abstractmethod
    def colocar(self, casillas, cantidad):
        """Marca 'cantidad' casillas como mina.

        Argumentos:
            casillas (iterable[Casilla]): todas las casillas del tablero.
            cantidad (int): número de minas a colocar.
        """

class MinasAleatorias(EstrategiaMinas):
    """Coloca las minas al azar, sin repetir casillas (se usa al jugar)."""

    def colocar(self, casillas, cantidad):
        """Elige al azar 'cantidad' casillas distintas y las vuelve mina.
        
        Argumentos:
            casillas (iterable[Casilla]): todas las casillas del tablero.
            cantidad (int): número de minas a colocar.

        Returns:
            None: sólo modifica las casillas elegidas.

        Raises:
            ValueError: si se piden más minas que casillas disponibles.    
        """
        if cantidad > len(casillas):
            raise ValueError("Hay más minas que casillas")
        for c in random.sample(casillas, cantidad):
            c.poner_mina()

class MinasFijas(EstrategiaMinas):
    """Coloca las minas en posiciones conocidas (se usa para las pruebas)."""
    def __init__(self, posiciones):
        """Guarda las posiciones donde habrá mina.
        
        Argumentos:
            posiciones (iterable[tuple[int, int]]): pare (fila, columna). P.e. [(0,1), (2, 2)].

        Returns:
            None
        """
        self.posiciones = set(posiciones)

    def colocar(self, casillas, cantidad):
        """Pone mina en las posiciones indicadas.
                
         Argumentos:
            casillas (iterable[Casilla]): todas las casillas del tablero.
            cantidad (int): se ignora; la define 'posiciones'.
        
        Returns:
            None: sólo modifica las casillas elegidas.

        Raises:
            ValueError: si alguna posición no está dentro del tablero.
        """
        colocadas = 0
        for c in casillas:
            if (c.fila, c.columna) in self.posiciones:
                c.poner_mina()
                colocadas += 1
            if colocadas != len(self.posiciones):
                raise ValueError("Alguna posición está fuera del tablero")
