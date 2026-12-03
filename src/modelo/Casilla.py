"""Módulo que inicializa y da atributos a cada casilla.

Da funciones para poner una mina, abrir una casilla, 
poner una bandera y contar cuántas minas hay a su alrededor.
"""

from enum import Enum

class EstadoCasilla(Enum):
    CUBIERTA = "cubierta"
    DESCUBIERTA = "descubierta"
    BANDERA = "bandera"

class Casilla:
    def __init__(self, fila, columna):
        """Deja la ficha en su estado inicial. Solo se ejecuta al crear una casilla.
        
        Argumentos:
            fila (int): Casilla en la columna x.
            columna (int): Casilla en la fila y.
            self

        Returns:
            None
        """
        self.fila = fila
        self.columna = columna
        self.es_mina = False
        self.estado = EstadoCasilla.CUBIERTA
        self.minas_vecinas = 0

    def poner_mina(self):
        """Esconde una mina en esa casilla.
        
        Argumentos: 
            self

        Returns:
            None
        """
        self.es_mina = True

    def descubrir(self):
        """Revela la casilla.

        Argumentos:
            self

        Returns:
            True: Si realmente se abrió.
            False: Si no pudo (ya sea porque ya estaba abierta o tiene bandera)
        """
        if self.estado != EstadoCasilla.CUBIERTA:
            return False
        self.estado = EstadoCasilla.DESCUBIERTA
        return True

    def alternar_bandera(self):
        """Si no hay bandera la pone, y viceversa.

        Argumentos:
            self

        Returns:
            True/False
        """
        if self.estado == EstadoCasilla.CUBIERTA:
            self.estado = EstadoCasilla.BANDERA
            return True
        if self.estado == EstadoCasilla.BANDERA:
            self.estado = EstadoCasilla.CUBIERTA
        return False

    def __repr__(self):
        """Define cómo se "imprime" una casilla.

        Argumentos:
            self

        Returns:
            str
        """
        return f"Casilla({self.fila}, {self.columna})"
        
