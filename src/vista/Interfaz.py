import tkinter as tk
from . import Estilos
from src.modelo.Nivel import FACIL, MEDIO, DIFICIL
from src.patrones.Observer import (
    PartidaNueva,
    CasillaCambiada,
    InfoActualizada,
    PartidaGanada,
    PartidaPerdida,
)


class Interfaz:

    def __init__(self, ventana):

        # Ventana principal
        self.ventana = ventana

        # Se asigna con conectar()
        self.controlador = None

        # Espacio principal
        self.marco = tk.Frame(
            self.ventana,
            bg=Estilos.FONDO
        )

        self.marco.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        # Título Buscaminas
        self.titulo = tk.Label(
            self.marco,
            text="BUSCAMINAS",
            font=Estilos.TITULO,
            bg=Estilos.FONDO,
            fg=Estilos.TEXTO
        )

        self.titulo.pack(pady=15)

        # Información del juego
        self.info = tk.Label(
            self.marco,
            text="Minas: 10     Tiempo: 00:00",
            font=Estilos.NORMAL,
            bg=Estilos.FONDO,
            fg=Estilos.TEXTO
        )

        self.info.pack(pady=10)

        # Mensaje de victoria o derrota
        self.mensaje = tk.Label(
            self.marco,
            text="",
            font=Estilos.NORMAL,
            bg=Estilos.FONDO,
            fg=Estilos.TEXTO
        )

        self.mensaje.pack(pady=5)

        # Botones de dificultad
        self.crear_botones()

        # Tablero de prueba
        self.crear_tablero()

    def crear_botones(self):

        self.marco_botones = tk.Frame(
            self.marco,
            bg=Estilos.FONDO
        )

        self.marco_botones.pack(pady=10)

        facil = tk.Button(
            self.marco_botones,
            text="Fácil",
            bg=Estilos.BOTON,
            fg="white",
            font=Estilos.NORMAL
        )

        facil.pack(side="left", padx=5)
        facil.config(command=lambda: self.nueva_partida(FACIL))

        medio = tk.Button(
            self.marco_botones,
            text="Medio",
            bg=Estilos.BOTON,
            fg="white",
            font=Estilos.NORMAL
        )

        medio.pack(side="left", padx=5)
        medio.config(command=lambda: self.nueva_partida(MEDIO))

        dificil = tk.Button(
            self.marco_botones,
            text="Difícil",
            bg=Estilos.BOTON,
            fg="white",
            font=Estilos.NORMAL
        )

        dificil.pack(side="left", padx=5)
        dificil.config(command=lambda: self.nueva_partida(DIFICIL))

        # Reinicia con el mismo nivel
        reiniciar = tk.Button(
            self.marco_botones,
            text="Reiniciar",
            bg=Estilos.BOTON,
            fg="white",
            font=Estilos.NORMAL,
            command=self.nueva_partida
        )

        reiniciar.pack(side="left", padx=5)

    def crear_tablero(self, filas=9, columnas=9):

        # Quita el tablero anterior
        if hasattr(self, "marco_tablero"):
            self.marco_tablero.destroy()

        self.casillas = {}

        self.marco_tablero = tk.Frame(
            self.marco,
            bg=Estilos.TABLERO
        )

        self.marco_tablero.pack(pady=15)

        # Cuadricula de filas x columnas
        for fila in range(filas):

            for columna in range(columnas):

                casilla = tk.Button(
                    self.marco_tablero,
                    text="",
                    width=3 if columnas <= 16 else 2,  # más angosto en Difícil
                    height=1,
                    bg=Estilos.COLOR_CASILLA,
                    activebackground=Estilos.BOTON_HOVER,
                    relief="raised"
                )

                casilla.grid(
                    row=fila,
                    column=columna,
                    padx=2,
                    pady=2
                )

                # Clic izquierdo abre y clic derecho pone o quita bandera
                casilla.bind(
                    "<Button-1>",
                    lambda e, f=fila, c=columna: self.clic_izquierdo(f, c)
                )
                casilla.bind(
                    "<Button-3>",
                    lambda e, f=fila, c=columna: self.clic_derecho(f, c)
                )

                self.casillas[(fila, columna)] = casilla

        # La ventana se ajusta al tamaño del tablero
        self.ventana.geometry("")

    def actualizar_info(self, minas, tiempo):
        self.info.config(
            text=f"Minas: {minas}     Tiempo: {tiempo}"
        )

    def conectar(self, controlador):
        """Guarda el controlador al que se le mandan los clics."""
        self.controlador = controlador

    def al_evento(self, evento):
        """Recibe los eventos del controlador y actualiza la pantalla."""
        if isinstance(evento, PartidaNueva):
            self.mensaje.config(text="")
            self.crear_tablero(evento.filas, evento.columnas)

        elif isinstance(evento, CasillaCambiada):
            self.pintar_casilla(evento.casilla)

        elif isinstance(evento, InfoActualizada):
            self.actualizar_info(evento.minas_restantes, evento.segundos)

        elif isinstance(evento, PartidaGanada):
            self.mensaje.config(text="¡Ganaste!")

        elif isinstance(evento, PartidaPerdida):
            self.mostrar_minas(evento.minas)
            self.mensaje.config(text="¡Perdiste! Intenta de nuevo")

    def nueva_partida(self, nivel=None):
        """Pide una partida nueva (del mismo nivel si no se indica otro)."""
        if self.controlador is not None:
            self.controlador.nueva_partida(nivel)

    def clic_izquierdo(self, fila, columna):
        if self.controlador is not None:
            self.controlador.clic_izquierdo(fila, columna)

    def clic_derecho(self, fila, columna):
        if self.controlador is not None:
            self.controlador.clic_derecho(fila, columna)

    def pintar_casilla(self, casilla):
        """Cambia el botón según el estado de la casilla."""
        boton = self.casillas[(casilla.fila, casilla.columna)]

        if casilla.descubierta:
            if casilla.es_mina:
                boton.config(
                    text="*",
                    bg=Estilos.MINA,
                    fg=Estilos.TEXTO_OSCURO,
                    relief="sunken"
                )
            else:
                numero = casilla.minas_vecinas
                boton.config(
                    text=str(numero) if numero > 0 else "",
                    bg=Estilos.CASILLA_REVELADA,
                    fg=Estilos.COLORES_NUMEROS.get(numero, Estilos.TEXTO_OSCURO),
                    relief="sunken"
                )

        elif casilla.con_bandera:
            boton.config(
                text="F",
                bg=Estilos.COLOR_CASILLA,
                fg=Estilos.BANDERA,
                relief="raised"
            )

        else:
            boton.config(
                text="",
                bg=Estilos.COLOR_CASILLA,
                relief="raised"
            )

    def mostrar_minas(self, minas):
        """Al perder: muestra todas las minas (las de bandera se quedan)."""
        for casilla in minas:
            if casilla.descubierta or casilla.con_bandera:
                continue

            boton = self.casillas[(casilla.fila, casilla.columna)]
            boton.config(text="*", fg=Estilos.TEXTO_OSCURO)