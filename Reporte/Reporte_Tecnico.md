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

El lenguaje que se utilizó para este proyecto fue Python 3, porque permite organizar el juego en clases con responsabilidades específicas, facilita el uso de decoradores para evitar modificaciones accidentales y permite consultar estados derivados mediante propiedades sin romper el encapsulamiento ni duplicar atributos. Además, al trabajar únicamente con su biblioteca estándar, el proyecto no requiere instalar dependencias externas para ejecutarse. 

Las bibliotecas que se utilizaron fueron:

tkinter: porque viene integrada en Python y permite crear interfaces gráficas con cuadrículas y temporizadores (after), evitando instalar frameworks más pesados como Pygame. 

abc (ABC, abstractmethod): porque permite implementar el patrón Strategy, obligando a que cualquier algoritmo de colocación de minas cumpla con el contrato del método .

dataclasses (dataclass):  porque reduce el código repetitivo y con frozen=True evita modificaciones accidentales en los niveles y en los eventos del sistema.

enum (Enum): porque sustituye cadenas mágicas o enteros arbitrarios por constantes semánticas estrictas eliminando errores tipográficos en las transiciones de estado de las casillas y de la partida.

random (random.sample): porque selecciona casillas sin reemplazo, garantizando que nunca se coloquen dos minas en la misma posición ni se requieran bucles de reintento.

time (time.monotonic): porque utiliza un reloj monotónico que nunca retrocede ni se ve afectado por ajustes manuales o cambios de horario de verano.

unittest: porque permite validar toda la lógica del modelo de forma aislada respecto a la interfaz gráfica.


