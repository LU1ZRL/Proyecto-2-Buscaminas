"""Módulo que inicializa y da atributos a cada casilla.

Da funciones para poner una mina, abrir una casilla, 
poner una bandera y contar cuántas minas hay a su alrededor.
"""
class Casilla:
    def __init__(self, x: int, y: int):
        """Deja la ficha en su estado inicial. Solo se ejecuta al crear una casilla.
        
        Argumentos:
            x (int): Casilla en la columna x.
            y (int): Casilla en la fila y.

        Returns:
            None
        """
        self.x = x
        self.y = y
        self.es_mina = False
        self.abierta = False
        self.bandera = False
        self.minas_vecinas = 0

    def poner_mina(self):
        """Esconde una mina en esa casilla.
        
        Argumentos: 
            self

        Returns:
            None
        """
        self.es_mina = True

    def abrir(self):
        """Revela la casilla.

        Argumentos:
            self

        Returns:
            True: Si realmente se abrió.
            False: Si no pudo (ya sea porque ya estaba abierta o tiene bandera)
        """
        if self.abierta or self.bandera:
            return False
        self.abierta=True
        return True

    def alternar_bandera(self):
        """Si no hay bandera la pone, y viceversa.

        Argumentos:
            self

        Returns:
            True/False
        """
        if self.abierta:
            return self.bandera
        self.bandera = not self.bandera
        return self.bandera

    def __repr__(self):
        """Define cómo se "imprime" una casilla.

        Argumentos:
            self

        Returns:
            str
        """
        return f"Casilla({self.x}, {self.y})"
        
