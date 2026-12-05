**1. DEFINICIÓN DEL PROBLEMA**

Desarrollar una versión del juego "Buscaminas" donde el jugador debe descubrir las casillas seguras y evitar las que contienen minas, 
distribuidas aleatoriamente en un tablero. Cada casilla puede estar cubierta, descubierta o marcada con bandera, al descubrir una 
casilla sin mina se muestra un número con las minas vecinas y si descubre una mina pierde la partida. La cantidad de filas, columnas 
y minas depende del nivel de dificultad (fácil, medio o difícil), y las reglas deben funcionar sin depender de los elementos visuales.
El programa recibe el nivel de dificultad y las acciones del jugador mediante la interfaz gráfica (descubrir casillas, colocar 
o retirar banderas). El motor del juego procesa las reglas y actualiza el tablero, mientras que la interfaz muestra el estado de la 
partida (casillas descubiertas, banderas, números y tiempo transcurrido), identifica si el jugador gana o pierde y evita nuevas 
interacciones al finalizar. Para esto la interfaz recibe las acciones y representa los resultados y el motor administra las reglas y 
el estado de la partida.
 
**2. ARSENAL**

