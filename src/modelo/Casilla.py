"""Casilla y sus estados.

Este módulo contiene el enum EstadoCasilla y la clase Casilla.
"""

from enum import Enum

class EstadoCasilla(Enum):
    """Estados posibles de una casilla.

    Miembros:
        CUBIERTA: todavía no se ha descubierto.
        DESCUBIERTA: ya se descubrió (muestra un número o está vacía).
        BANDERA: se marcó como posible mina.
    """
    CUBIERTA = "cubierta"
    DESCUBIERTA = "descubierta"
    BANDERA = "bandera"

class Casilla:
    """Una casilla del tablero.

    Guarda su posición, si tiene mina, su estado y cuántas minas tiene 
    alrededor.

    Atributos:
        fila (int): número de fila (comienza en 0).
        columna (int): número de columna (comienza en 0).
        es_mina (bool): True si la casilla esconde una mina.
        estado (EstadoCasilla): cubierta, descubierta o con bandera.
        minas_vecinas (int): cuántas de sus casillas vecinas tienen mina (0 a 8).
    """
    def __init__(self, fila, columna):
        """Crea una casilla cubierta, sin mina y con 0 minas vecinas.
        
        Argumentos:
            fila (int): número de fila de la casilla.
            columna (int): número de columna de la casilla.

        Returns:
            None
        """
        self.fila = fila
        self.columna = columna
        self.es_mina = False
        self.estado = EstadoCasilla.CUBIERTA
        self.minas_vecinas = 0

    @property
    def descubierta(self):
        """Indica si la casilla ya fue descubierta.

        Returns:
            bool:True si el estado es DESCUBIERTA.
        """
        return self.estado == EstadoCasilla.DESCUBIERTA

    @property
    def con_bandera(self):
        """Indica si la casilla tiene una bandera puesta.

        Returns:
            bool: True si el estado es BANDERA.
        """
        return self.estado == EstadoCasilla.BANDERA

    def poner_mina(self):
        """Marca esta casilla como  mina.

        Returns:
            None
        """
        self.es_mina = True

    def quitar_mina(self):
        """Quita la mina de esta casilla.

        Returns:
            None
        """
        self.es_mina = False

    def descubrir(self):
        """Revela la casilla, sólo si está cubierta.

        Returns:
            bool: True si la casilla cambió de estado; 
                False: si no pudo descubrirse (ya sea porque ya estaba abierta o tiene bandera)
        """
        if self.estado != EstadoCasilla.CUBIERTA:
            return False
        self.estado = EstadoCasilla.DESCUBIERTA
        return True

    def alternar_bandera(self):
        """Si no hay bandera la pone, y viceversa.

        Una casilla descubierta no admite bandera.

        Returns:
            True/False
        """
        if self.estado == EstadoCasilla.CUBIERTA:
            self.estado = EstadoCasilla.BANDERA
            return True

        if self.estado == EstadoCasilla.BANDERA:
            self.estado = EstadoCasilla.CUBIERTA
            return True

        return False

    def __repr__(self):
        """Define cómo se "imprime" una casilla.

        Returns:
            str: la posición de la casilla, p.e. "Casilla(0,1)".
        """
        return f"Casilla({self.fila}, {self.columna})"
        
