# Proyecto 2: Buscaminas

Buscaminas con interfaz gráfica hecho en Python (tkinter). El motor del juego está separado de la interfaz (MVC) y usa tres patrones de diseño.

## Equipo
- Isauro Trinidad Cynthia
- Márquez Arias Ana Ixchel 
- Montiel Solorio Diego Gael 
- Rodríguez López Luis Fernando

## Descripción


- Tres niveles de dificultad, con nivel, tablero y minas respectivamente:
  - Fácil 9 × 9, 10
  - Medio 16 × 16, 40
  - Difícil 16 × 30, 99
 
- Clic izquierdo descubre una casilla automáticamente.
- Clic derecho pone o quita una bandera.
- El tiempo (segundos) empieza con la primera jugada y se detiene al ganar o perder.

## Requisitos

- Python 3
- tkinter

## Instalación
```
git clone https://github.com/LU1ZRL/Proyecto-2-Buscaminas.git
cd Proyecto-2-Buscaminas
```

## Uso

Desde la carpeta del proyecto:
```
python -m src.main
```
Los botones fácil, medio y difícil empiezan una
partida nueva en ese nivel y reiniciar empieza otra del mismo nivel.
 
## Pruebas
Desde la carpeta del proyecto:
```
python -m unittest discover -s tests -t . -v
```
