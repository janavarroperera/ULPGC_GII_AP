# Lab_M0830: Mochila 01 voraz por densidad con objetos obligatorios

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") simple\_queue.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") simple\_stack.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") utils.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=343103))  
 **Número máximo de ficheros**: 6  
 **Tipo de trabajo**:  Individual  

**Contexto**

Se dispone de una **mochila con capacidad limitada** y de una **colección de objetos**, cada uno con un **valor** y un **peso**. Cada objeto se puede seleccionar **una sola vez** (no se permiten fracciones ni repeticiones).

Algunos objetos están marcados como **obligatorios**: deben ir en la mochila **sí o sí**, aunque su relación valor/peso sea mala. El resto son **opcionales** y se eligen con una **estrategia voraz por densidad** (valor/peso) usando la capacidad que dejen libre los obligatorios.

Si los objetos obligatorios **no caben todos juntos** en la mochila, no existe ninguna selección válida.

**Objetivo**

Devolver los **índices** de los objetos seleccionados (obligatorios y opcionales) y su **valor total**, o indicar que el problema es **imposible** si los obligatorios superan la capacidad.

**NOTA:** Los objetos se numeran desde 1, según su orden en la entrada.

**Formato de entrada**

N C

valor\_1 peso\_1 [\*]

valor\_2 peso\_2 [\*]

...

valor\_N peso\_N [\*]

donde:

* N >= 1 es el **número de objetos** y C >= 1 es la **capacidad** de la mochila.
* Cada una de las siguientes N líneas contiene dos enteros positivos, **valor** y **peso**, en ese orden.
* Opcionalmente, una línea puede terminar con un tercer campo "\*" (separado por un espacio) que indica que ese objeto es **obligatorio**. Las líneas sin "\*" corresponden a objetos **opcionales**.

**Formato de salida**

Si los objetos obligatorios caben juntos en la mochila, se imprime una sola línea:

[i1, i2, ..., ik] valor\_total

donde los **índices elegidos** (obligatorios y opcionales) se presentan en **orden ascendente** con el formato de lista de Python, y valor\_total es la suma de sus **valores**.

Si el peso total de los obligatorios supera la capacidad C, se imprime únicamente:

IMPOSIBLE

**Criterios de selección y desempate:**

* **Todos** los objetos obligatorios forman parte de la selección.
* Los objetos opcionales se recorren por **densidad (valor/peso) decreciente** y se toma cada uno si su peso no supera la capacidad restante, **sin volver atrás**. En igualdad de densidad se atiende primero el de **menor índice**.

**Ejemplo de caso de prueba**

**Entrada:**

4 10

8 4

10 5

3 3 \*

6 2

**Salida esperada:**

[1, 3, 4] 17

El objeto 3 es obligatorio: entra en la mochila y deja 10 - 3 = 7 de capacidad. Los opcionales tienen densidades 2 (objeto 1), 2 (objeto 2) y 3 (objeto 4). Se toma el 4 (quedan 5), después el 1 (quedan 1) y ya no cabe el 2. El valor total es 3 + 6 + 8 = 17.

![c01_ej](img/2_c01_ej.png)

**Tarea del alumno**

Implementar en solve.py la siguiente función:

def solve(capacity, input\_list):

    ...

donde:

* capacity es la capacidad de la mochila.
* input\_list contiene N cadenas de texto con formato "valor peso" o "valor peso \*", cuya conversión (incluida la detección del "\*") se debe realizar dentro de solve().

La función debe devolver la tupla (solution, total\_value) con los índices seleccionados numerados desde 1, o (None, None) si los obligatorios no caben.

**NOTA:** La función no debe leer ni imprimir ya que main.py se encarga de la entrada/salida (y de imprimir "IMPOSIBLE").

**Recomendación:** usar Fraction de la *biblioteca estándar* para comparar exactamente valor/peso. La división habitual "/" produce números de coma flotante y, con enteros grandes, puede redondear cocientes distintos como si fueran iguales y alterar el orden o los desempates.

![](TP1.12%20-%20Mochila%2001%20voraz%20por%20densidad%20con%20objetos%20obligatorios.fld/image001.png)

**Pistas y consideraciones**

* Los **obligatorios** "no se ordenan ni compiten" con los **opcionales**: entran primero, aunque su densidad sea la peor.
* Un **opcional** con buena densidad puede quedarse fuera porque los **obligatorios** han consumido la capacidad.
* Si todos los objetos son **obligatorios** y caben, la selección son todos ellos.
* Tener en cuenta que una **estrategia voraz** no garantiza el valor máximo posible entre las selecciones que incluyen a los obligatorios.

## Ficheros requeridos

#### python main.py

```
from utils import open_test_file, close_test_file, get_line, get_n_lines
from solve import solve

test_file = None  # Usar "test1.txt" unicamente para depuracion local.
input_source = open_test_file(test_file)
try:
    # Primera linea: numero de objetos y capacidad.
    num_items, capacity = map(int, get_line(input_source).split())
    # Siguientes N lineas: "valor peso" o "valor peso *" sin convertir.
    input_list = get_n_lines(input_source, num_items)

    solution, total_value = solve(capacity, input_list)

    # Salida VPL: IMPOSIBLE si no caben los obligatorios; si no, la seleccion.
    if solution is None:
        print("IMPOSIBLE")
    else:
        print(f"{sorted(solution)} {total_value}")
finally:
    close_test_file(test_file, input_source)
```

#### Cargando

#### python solve.py

```
# Esqueleto del alumno:
#
# capacity: capacidad entera de la mochila (C >= 1).
# input_list: lista con N cadenas, una por objeto y en orden de entrada, con
#             el formato "valor peso" o "valor peso *". El '*' indica que el
#             objeto es OBLIGATORIO. La conversion se hace dentro de solve().
#
# Debe devolver (solution, total_value):
# - solution: indices seleccionados (desde 1) en orden ascendente,
#   incluidos los obligatorios.
# - total_value: suma de los valores de los objetos seleccionados.
#
# Si los objetos obligatorios no caben juntos en la mochila, devuelve
# (None, None).
#
# Estrategia: voraz por densidad (valor/peso), segun el enunciado.
# No leas ni imprimas: main.py gestiona la entrada y la salida.

from fractions import Fraction

def solve(capacity, input_list):
    total_value = 0
    solution = []

    # Resuelve aqui tu ejercicio
    # ...

    return solution, total_value
```

#### Cargando

#### python simple\_queue.py

```
class Queue:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return self.items == []

    def enqueue(self, item):
        self.items.insert(0,item)

    def dequeue(self):
        return self.items.pop()

    def size(self):
        return len(self.items)
```

#### Cargando

#### python simple\_stack.py

```
class Stack:
   def __init__(self):
       self.items = []

   def isEmpty(self):
       return self.items == []

   def push(self, item):
       self.items.append(item)

   def pop(self):
       return self.items.pop()

   def peek(self):
       return self.items[len(self.items)-1]

   def size(self):
       return len(self.items)
```

#### Cargando

#### python utils.py

```
import sys

def open_test_file(test_file):
    if test_file is not None:
        input_source = open(test_file, 'r', newline='')
    else:
        input_source = sys.stdin
    return input_source

def close_test_file(test_file, input_source):
    if test_file is not None:
        input_source.close()
    return

def get_line (input_source):
    # Return a single line of text from the given input
    return input_source.readline().rstrip('\n')

def get_n_lines(input_source, n):
    # Return a list containing the next N lines of text from the given input
    input_list = []
    for j in range(n):
        input_list.append(get_line(input_source))
    return input_list
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)