import tkinter as tk
from . import Estilos


class Ventana:

    def __init__(self):
        # Ventana principal
        self.ventana = tk.Tk()

        # Título
        self.ventana.title("Buscaminas")

        # Tamaño
        self.ventana.geometry(
            f"{Estilos.ANCHO}x{Estilos.LARGO}"
        )

        # Color de fondo
        self.ventana.configure(bg=Estilos.FONDO)

        # Evita cambiO de tamaño
        self.ventana.resizable(False, False)

    def iniciar(self):
        # Mantiene la ventana abierta
        self.ventana.mainloop()
