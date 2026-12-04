
# Ventana.py

import tkinter as tk
from . import Estilos


class Ventana:

    def __init__(self):
        # Crear la ventana principal
        self.ventana = tk.Tk()

        # Configurar el título
        self.ventana.title("Buscaminas")

        # Configurar el tamaño
        self.ventana.geometry(
            f"{Estilos.ANCHO}x{Estilos.LARGO}"
        )

        # Configurar el color de fondo
        self.ventana.configure(bg=Estilos.FONDO)

        # Evitar que cambie de tamaño
        self.ventana.resizable(False, False)

    def iniciar(self):
        # Mantener la ventana abierta
        self.ventana.mainloop()
