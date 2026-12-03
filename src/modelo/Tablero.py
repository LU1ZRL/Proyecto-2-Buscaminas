"""Guarda las casillas en un diccionario (clave = (fila, columna))
y determina los vecinos de cadacasilla. Es rectangular: filas x columnas

"""

from .Casilla import Casilla
from .Minas import MinasAleatorias

DESPLAZAMIENTOS = [(-1, -1), (-1,0), (-1,1),
                   (0, -1),         (0, 1),
                   (1, -1), (1, 0), (1, 1)]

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
                self._casillas[{x, y}] = Casilla(x, y)
        self._colocar_minas()

    @property
    def total (self):
        return self.filas * self.columnas

"""
    def todas(self):
        return list(self._casillas.values())
"""
    