
"""Controlador: conecta la vista con el Juego y se encarga del reloj

Recibe los clics de la vista y se los pasa al Juego, despues
manda los eventos para que la vista se actualice que es observer

El reloj empieza con la primera jugada y se detiene cuando
se gana, se pierde o se inicia otra partida
"""

from src.modelo.Juego import EstadoJuego
from src.patrones.Observer import (
    Observable,
    PartidaNueva,
    CasillaCambiada,
    InfoActualizada,
    PartidaGanada,
    PartidaPerdida,
)

INTERVALO_RELOJ_MS = 1000


class Controlador(Observable):
    """Conecta vista con juego"""

    def __init__(self, juego, programar, cancelar):
    
        super().__init__()
        self.juego = juego
        self._programar = programar
        self._cancelar = cancelar
        self._reloj_id = None



    def iniciar(self):
        """Avisa que hay una partida para que se dibuje el tablero"""
        self._anunciar_partida()

    def nueva_partida(self, nivel=None):
        """Inicia otra partida, si no se indica nivel usa el mismo"""
        self._detener_reloj()
        self.juego.reiniciar(nivel)
        self._anunciar_partida()

    def clic_izquierdo(self, fila, columna):
        """Descubre una casilla, si no se puede hacer el movimiento no pasa nada"""

        descubiertas = self.juego.descubrir(fila, columna)
        if not descubiertas:
            return

        for casilla in descubiertas:
            self.notificar(CasillaCambiada(casilla))

        if self.juego.terminado:
            self._terminar_partida()
        else:
            self._arrancar_reloj()

    def clic_derecho(self, fila, columna):
        """Coloca o quita una bandera de la casill"""

        if not self.juego.alternar_bandera(fila, columna):
            return

        casilla = self.juego.tablero.obtener(fila, columna)
        self.notificar(CasillaCambiada(casilla))
        self.notificar(self._info())



    def _anunciar_partida(self):
        """Avisa que empezo una partida y manda los datos del tablero"""
        tablero = self.juego.tablero
        self.notificar(
            PartidaNueva(tablero.filas, tablero.columnas, tablero.cantidad_minas)
        )
        self.notificar(self._info())

    def _info(self):
        """Obtiene las minas que quedan y el tiempo transcurrido"""

        tablero = self.juego.tablero
        banderas = sum(1 for c in tablero.todas() if c.con_bandera)
        return InfoActualizada(
            tablero.cantidad_minas - banderas,
            int(self.juego.tiempo_transcurrido),
        )

    def _terminar_partida(self):
        """Para el reloj y manda el evento correspondiente al resultado"""

        self._detener_reloj()
        self.notificar(self._info())
        if self.juego.estado == EstadoJuego.GANADA:
            self.notificar(PartidaGanada())
        else:
            minas = tuple(self.juego.tablero.casillas_con_mina())
            self.notificar(PartidaPerdida(minas))

    def _arrancar_reloj(self):
        """Programa el primer tic, siempre que el reloj no este funcionando"""
        if self._reloj_id is None:
            self._reloj_id = self._programar(INTERVALO_RELOJ_MS, self._tic)

    def _detener_reloj(self):
        """cancela el siguiente tic si hay uno pendiente"""
        if self._reloj_id is not None:
            self._cancelar(self._reloj_id)
            self._reloj_id = None

    def _tic(self):
        """Se ejecuta cada segundo actualiza el tiempo y programa el siguiente"""

        self._reloj_id = None
        if self.juego.terminado:
            return
        self.notificar(self._info())
        self._reloj_id = self._programar(INTERVALO_RELOJ_MS, self._tic)
