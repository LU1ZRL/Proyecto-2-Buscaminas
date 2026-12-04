import tkinter as tk
from . import Estilos


class Interfaz:

    def __init__(self, ventana):

        # Ventana principal
        self.ventana = ventana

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
            relief="flat",
            bd=0
        )

        facil.pack(side="left", padx=5)

        medio = tk.Button(
            self.marco_botones,
            text="Medio",
            bg=Estilos.BOTON,
            fg="white",
            font=Estilos.NORMAL
            relief="flat",
            bd=0
        )

        medio.pack(side="left", padx=5)

        dificil = tk.Button(
            self.marco_botones,
            text="Difícil",
            bg=Estilos.BOTON,
            fg="white",
            font=Estilos.NORMAL
        )

        dificil.pack(side="left", padx=5)

    def crear_tablero(self):

        self.marco_tablero = tk.Frame(
            self.marco,
            bg=Estilos.TABLERO
        )

        self.marco_tablero.pack(pady=15)

        # Cuadrícula de 9 x 9
        for fila in range(9):

            for columna in range(9):

                casilla = tk.Button(
                    self.marco_tablero,
                    text="",
                    width=3,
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

    def actualizar_info(self, minas, tiempo):
        self.info.config(
            text=f"Minas: {minas}     Tiempo: {tiempo}"
        )
