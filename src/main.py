
"""Clase main:

Inicia el programa
"""

from src.modelo.Juego import Juego
from src.modelo.Nivel import FACIL
from src.controlador.Controlador import Controlador
from src.vista.Ventana import Ventana
from src.vista.Interfaz import Interfaz


def main():
    """Crea los objetos principales y los conecta entre si."""

    ventana = Ventana()
    raiz = ventana.ventana

    interfaz = Interfaz(raiz)
    juego = Juego(FACIL)
    controlador = Controlador(juego, raiz.after, raiz.after_cancel)

    controlador.suscribir(interfaz.al_evento)  # la vista recibe los eventos
    interfaz.conectar(controlador)             # y manda los cliPunto de entrada del Buscaminas.cs al controlador

    controlador.iniciar()
    ventana.iniciar()


if __name__ == "__main__":
    main()
