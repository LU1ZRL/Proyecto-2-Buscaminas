"""Niveles de dificultad del Buscaminas

Constantes:
    FACIL (Nivel): 9 x 9 casillas y 10 minas.
    MEDIO (Nivel): 16 x 16 casillas y 40 minas.
    DIFICIL (Nivel): 16 x 30 casillas y 99 minas.
    NIVELES (list[Nivel]): lista de los tres niveles (para el menú).
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Nivel:
    """Un nivel de dificultad: cantidad de filas, columnas y minas.
    
    Es inmutable (frozen=True): una vez creado ya no se puede modificar.

    Atributos:
        nombre (str): texto para mostrar en el menú.
        filas (int): número de filas del tablero.
        columnas (int):  número de columnas del tablero.
        minas(int): cantidad de minas enterradas.
    """
    nombre: str
    filas: int
    columnas: int
    minas: int


# Los tres niveles establecidos
FACIL = Nivel("Fácil", 9, 9, 10)
MEDIO = Nivel("Medio", 16, 16, 40)
DIFICIL = Nivel("Difícil", 16, 30, 99)

# Lista que se usará para mostrar los niveles en el menú
NIVELES = [FACIL, MEDIO, DIFICIL]
