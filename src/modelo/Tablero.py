"""Guarda las casillas en un diccionario (clave = (fila, columna))
y determina los vecinos de cada casilla. Es rectangular: filas x columnas

"""

from .Casilla import Casilla
from .Minas import MinasAleatorias

VECINAS = [
    (-1, -1), (-1,0), (-1,1),
    (0, -1),         (0, 1),
    (1, -1), (1, 0), (1, 1)
]

class Tablero:
    def __init__(self, filas, columnas, minas, estrategia=None):
        if filas < 1 or columnas < 1:
            raise ValueError("Se necesitan al menos 1 fila y una columna")
        if minas < 0 or minas >= filas*columnas:
            raise ValueError("Cantidad de minas no válida")
        self.filas = filas
        self.columnas = columnas
        self.cantidad_minas = minas
        self.estrategia = estrategia or MinasAleatorias()
        self.casillas = {}
        for x in range(filas):
            for y in range(columnas):
                self.casillas[(x, y)] = Casilla(x, y)
        
        self._colocar_minas()

    @property
    def total (self):
        return self.filas * self.columnas

    def todas(self):
        return list(self.casillas.values())

    def obtener (self, fila, columna):
        """Devuelve la casilla en cierta posición, o none si no existe.
        """
        return (self.casillas.get((fila, columna)))

    def vecinas (self, fila, columna):
        """Devuelve las casillas que rodean a la posición
        """
        rodeadoras = []
        for dx, dy in VECINAS:
            casilla = self.obtener(fila + dx, columna + dy)
            if casilla is not None:
                rodeadoras.append(casilla)
        return rodeadoras

    def contar_minas_vecinas(self, fila, columna):
        total = 0
        for c in self.vecinas(fila, columna):
            if c.es_mina:
                total += 1
        return total

    def _colocar_minas(self):
        """Pide a la estrategia que coloque las minas y, después, 
        calcula el número de cada casilla.
        """
        self.estrategia.colocar(self.todas(), self.cantidad_minas)
        for c in self.todas():
            c.minas_vecinas = self.contar_minas_vecinas(c.fila, c.columna)

    def descubrir_en_bloque (self, fila, columna):
        descubiertas = []
        pendientes = [self.obtener(fila, columna)]
        while pendientes:
            c = pendientes.pop()
            if c is None or c.es_mina:
                continue
            if not c.descubrir():
                continue
            descubiertas.append(c)
            if c.minas_vecinas == 0:
                pendientes.extend(self.vecinas(c.fila, c.columna))
        return descubiertas

    def casillas_con_mina (self):
        return [c for c in self.todas() if c.es_mina]

    def seguras_sin_descubrir(self):
        total = 0
        for c in self.todas():
            if not c.es_mina and not c.descubierta:
                total += 1

        return total
    


    

    