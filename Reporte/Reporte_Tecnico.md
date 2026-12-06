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

**3. ANALISIS DEL PROBLEMA**

El Buscaminas parece simple, pero exige convertir sus reglas en un modelo determinista, sin estados inconsistentes y separado de lo visual.

-Supuestos de diseño

El tablero usa coordenadas desde (0,0) en la esquina superior izquierda. Las casillas se guardan en un diccionario en vez de una matriz, lo que permite búsquedas rápidas y devolver None sin errores cuando una coordenada queda fuera de rango. La configuración no cambia durante la partida: debe haber al menos una casilla y menos minas que casillas, para que siempre se pueda ganar. El cronómetro arranca con el primer descubrimiento válido, no al abrir la ventana ni al poner banderas. Se gana solo al descubrir todas las casillas seguras, las banderas no bastan y el contador puede quedar negativo. Al terminar la partida, las acciones se ignoran hasta reiniciar.

-Casos límite

En bordes y esquinas, la expansión solo considera vecinos existentes y usa una pila en lugar de recursión para evitar desbordamientos en tableros grandes. La expansión respeta las banderas y no revela casillas marcadas. Las minas se ignoran durante la expansión;, la derrota se maneja aparte, al descubrir una mina directamente. La clase Casilla controla las transiciones válidas y rechaza las inválidas. Las dimensiones y cantidades de minas se validan con ValueError. Si se pierde en el primer "clic", el cronómetro se detiene de inmediato y queda fijo.

-Requisitos funcionales

El sistema debe ofrecer tres niveles fijos (Fácil 9×9 con 10 minas, Medio 16×16 con 40, Difícil 16×30 con 99) y permitir niveles personalizados. Las minas se colocan con una estrategia intercambiable, aleatoria o fija. Cada casilla calcula cuántas minas tiene alrededor. Al descubrir: si hay mina se pierde y se revelan las demás; si el número es mayor que 0 se muestra solo esa casilla; si es 0 se expande a las vecinas seguras. El clic derecho alterna banderas sin permitir descubrimientos accidentales. La victoria se detecta sola al no quedar casillas seguras sin descubrir. El cronómetro mide desde el primer descubrimiento hasta ganar, perder o reiniciar. Se puede reiniciar o cambiar de dificultad en cualquier momento, y la interfaz recibe eventos tipados ante cada cambio.

-Requisitos no funcionales

El dominio no debe depender de tkinter y se comunica con la vista mediante Observer. La creación de tableros y minas usa Factory y Strategy para facilitar la extensión. El núcleo debe ser totalmente testeable y determinista con inyección de dependencias. La expansión es iterativa y el reloj se actualiza de forma asíncrona sin bloquear la interfaz. Todo el código público debe tener docstrings y seguir las convenciones de Python. Los estilos se centralizan en Estilos.py y la ventana mantiene dimensiones fijas.

**4. PATRONES DE DISEÑO**

Se usaron tres patrones (además de MVC) para resolver acoplamiento, extensibilidad y testabilidad sin complicar el código:

Strategy: El juego coloca minas al azar, pero en pruebas eso impide predecir resultados. Con condicionales o subclases se violaría el principio Abierto/Cerrado y se mezclaría código de pruebas con el modelo. Strategy inyecta el algoritmo desde fuera: en Minas.py está la interfaz EstrategiaMinas con colocar(), y las implementaciones MinasAleatorias (con random.sample) y MinasFijas (coordenadas exactas para pruebas). Tablero y Juego reciben la estrategia y delegan en ella; las pruebas usan MinasFijas para ser deterministas.

Observer: Un clic puede abrir casillas en cadena, actualizar el contador, mover el reloj o terminar la partida. El controlador debía notificar todo esto sin acoplarse a tkinter. Llamar directo a la interfaz ataría el controlador a una sola vista, y el polling gastaría recursos. Observer da comunicación reactiva con eventos inmutables: en Observer.py se define Observable y los eventos con @dataclass(frozen=True) (PartidaNueva, CasillaCambiada, InfoActualizada, PartidaGanada, PartidaPerdida). Controlador hereda de Observable y notifica; main.py conecta con controlador.suscribir(interfaz.al_evento).

Factory: Crear un tablero exige coordinar filas, columnas, minas y estrategia desde Nivel. En vez de repetir Tablero(...) o montar un Abstract Factory innecesario, en TableroFactory.py el método TableroFactory.crear(nivel, estrategia=None) centraliza la creación y deja listo el punto de extensión para futuras variantes.

