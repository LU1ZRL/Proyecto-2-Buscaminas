from src.modelo.Tablero import Tablero

class TableroFactory:
    @staticmethod
    def crear(nivel, estrategia=None):
        return Tablero(nivel.filas, nivel.columnas, nivel.minas, estrategia)