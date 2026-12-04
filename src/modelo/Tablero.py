"""Tablero del Buscaminas: cuadrícula de casillas, vecinas y expansión.

Constantes:
    VECINAS (list[tuple[int, int]]): los 8 pasos (delta fila, delta columna)
    para recorrer las casillas vecinas.
"""

import random
from .Casilla import Casilla
from .Minas import MinasAleatorias

#Los 8 desplazamientos para llegar a los vecinos: (delta fila, delta columna)
VECINAS = [
    (-1, -1), (-1,0), (-1,1),
    (0, -1),         (0, 1),
    (1, -1), (1, 0), (1, 1)
]

class Tablero:
    """Cuadrícula rectangular de filas x columnas.

    Al crearse, reparte las minas usando una estrategia y calcula el número de minas vecinas de cada casilla.
    
    Atributos:
        filas (int): número de filas.
        columnas (int): número de columnas.
        minas (int): número de minas escondidas en el tablero.
        estrategia (EstrategiaMinas): estrategia usada para colocarlas.
    """
    def __init__(self, filas, columnas, minas, estrategia=None):
        """Construye el tablero y coloca las minas.

        Argumentos:
            filas (int): número de filas (al menos 1).
            columnas (int): número de columnas (al menos 1).
            minas (int): cantidad de minas (de 0 a 'casillas'-1).
            estrategia (EstrategiaMinas | None): estrategia a usar;
              si es None, se usa MinasAleatorias.
        
        Returns: 
            None
        
        Raises:
            ValueError: si las dimensiones o la cantidad de minas son inválidos.
        """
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
        """Número total de casillas del tablero.

        Returns:
            int: filas x columnas.
        """
        return self.filas * self.columnas

    def todas(self):
        """Todas las casillas del tablero.
        
        Return:
            list[Casilla]: una lista nueva con todas las casillas.
        """
        return list(self.casillas.values())

    def obtener (self, fila, columna):
        """Busca la casilla en una posición.

        Argumentos:
            fila (int): número de fila.
            columna (int): número de columna.

        Returns:
            Casilla | None: la casilla, o None si la posición está fuera del
              tablero.
        """
        return (self.casillas.get((fila, columna)))

    def vecinas (self, fila, columna):
        """Devuelve las casillas que rodean a la posición.

        Argumentos:
            fila (int): número de fila.
            columna (int): número de columna.

        Returns:
            list[Casilla]: las casillas vecinas que existen en el tablero.
        """
        rodeadoras = []
        for dx, dy in VECINAS:
            casilla = self.obtener(fila + dx, columna + dy)
            if casilla is not None:
                rodeadoras.append(casilla)
        return rodeadoras

    def contar_minas_vecinas(self, fila, columna):
        """Cuenta cuántas minas vecinas tienen mina.
        
        Argumentos:
            fila (int): número de fila.
            columna (int): número de columna.

        Returns: 
            int: cantidad de vecinas con mina (de 0 a 8).
        """
        total = 0
        for c in self.vecinas(fila, columna):
            if c.es_mina:
                total += 1
        return total

    def _colocar_minas(self):
        """Pide a la estrategia que coloque las minas y, después, 
        calcula el número de cada casilla.

        Returns:
            None: sólo modifica las casillas.
        """
        self.estrategia.colocar(self.todas(), self.cantidad_minas)
        for c in self.todas():
            c.minas_vecinas = self.contar_minas_vecinas(c.fila, c.columna)

    def _calcular_numeros(self):
        """Guarda en cada casilla el número de minas que la rodean.

        Returns:
            None: sólo actualiza minas_vecinas de cada casilla.
        """
        for c in self.todas():
            c.minas_vecinas = self.contar_minas_vecinas(c.fila, c.columna)

    def proteger(self, fila, columna):
        """Si en esa casilla hay una mina, la mueve a otra casilla libre.

        Se usa en el primer clic por si el jugador elige una casilla con mina y
          no pierda de inmediato.

        Argumentos:
            fila (int): número de fila de la casilla a proteger.
            columna (int): número de la casilla a proteger.
        
        Returns:
            None
        """
        casilla = self.obtener(fila, columna)
        if casilla is None or not casilla.es.mina:
            return #no hay mina que mover
        libres = [c for c in self.todas() if not c.es_mina]
        destino = random.choice(libres)
        casilla.quitar_mina()
        destino.poner_mina()
        self._calcular_numeros()

    def descubrir_en_bloque (self, fila, columna):
        """Descubre una casilla y, si queda vacía, expande a sus vecinas.

        La expansión se repite con cada casilla vacía, se detiene en las
        casillas con número (que se descubren pero no se propagan) y nunca
        descubre casillas con bandera.

        Argumentos:
            fila (int): número de fila de la casilla inicial.
            columna (int): número de la casilla inicial.

        Returns:
            list[Casilla]: las casillas que se descubrieron.
        """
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
        """Devuelve todas las casillas que tienen mina (para mostrarlas al perder).
        
        Returns:
            list[Casilla]: las casillas con mina.
        """
        return [c for c in self.todas() if c.es_mina]

    def seguras_sin_descubrir(self):
        """Cuenta cuántas casillas sin minas quedan por descubrir.

        Cuando llega a 0, el jugador ganó. Las banderas no afectan el resultado.
        
        Returns:
            int: cantidad de casillas seguras aún por descubrir.
        """
        total = 0
        for c in self.todas():
            if not c.es_mina and not c.descubierta:
                total += 1

        return total
    


    

    