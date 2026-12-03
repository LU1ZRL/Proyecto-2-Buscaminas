"""Define cada nivel.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class Nivel:
    nombre: str
    filas: int
    columnas: int
    minas: int

FACIL = Nivel("Fácil", 9, 9, 10)
MEDIO = Nivel ("Medio", 16, 40)
DIFICIL = Nivel ("Dificil", 16, 30, 99)
NIVELES = [FACIL, MEDIO, DIFICIL]