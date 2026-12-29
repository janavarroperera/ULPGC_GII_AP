# Lab_L1030: Mochila 0/1 con Branch & Bound usando LDS

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") node.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") utils.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=343111))  
 **Tipo de trabajo**:  Individual  

# 

## Contexto

Queremos seleccionar qué ítems meter en la mochila para **maximizar el valor total sin superar la capacidad disponible**. Para resolverlo se debe utilizar una estrategia de **Branch & Bound** con un esquema de exploración tipo **DFS** y la variante de búsqueda **Limited Discrepancy Search (LDS)**.

En este ejercicio usaremos una variante del problema de la **Mochila 0/1** en la que cada ítem tiene **peso** (consumo de capacidad) y **valor** (beneficio).

## Objetivo

Se pide implementar un algoritmo que, dada la capacidad de la mochila y la lista de ítems, sea capaz de:

* **Explorar el espacio de soluciones** mediante un **árbol de decisión** (ítem "tomado" / "no tomado") usando **Branch & Bound**.
* Aplicar una **estrategia de poda** basada en una **estimación (*bound*) superior del valor máximo alcanzable desde un nodo**.
* Incorporar un esquema de **Limited Discrepancy Search (LDS)** alterando el orden de expansión de los nodos en la estructura de nodos vivos.
* Devolver el **valor óptimo** encontrado, el **conjunto de ítems seleccionados**, y el **orden de visita de los nodos**.

## Formato de entrada

La entrada sigue el siguiente formato:

```
N C
v1 w1
v2 w2
...
vN wN
```

donde:

* `N` es el número de ítems.
* `C` es la capacidad máxima de la mochila.
* Cada una de las siguientes líneas contiene dos enteros: primero `vi`, el valor del ítem `i`, y después `wi`, su peso.

## Formato de salida

La salida contiene tres líneas, con las listas en el formato de Python:

```
[n1, n2, ..., nm]
<valor_optimo>
[i1, i2, ..., ik]
```

donde:

* `[n1, n2, ..., nm]` es el **orden de visita**: el `index` de cada nodo en el orden en que se extrae de la **lista de nodos vivos**.
* `<valor_optimo>` es el **valor total de los ítems seleccionados**.
* `[i1, i2, ..., ik]` es la lista de **índices de los ítems seleccionados** (índices **1-based**, en orden creciente). Si no se selecciona ninguno, se mostrará a la salida `[]` (lista vacía).

> **NOTA:** El `index` de un nodo es su **nivel en el árbol** (número de ítems ya decididos), no un identificador único ya que varios nodos pueden tener el mismo `index`.

## Ejemplo de caso de prueba

```
 
```

En este ejemplo, seleccionar los ítems 2 y 3 tiene un peso total de `4 + 3 = 7` (no supera la capacidad) y un valor total de `8 + 6 = 14` (solución óptima).

![c01_ej](img/2_c01_ej.png)

## Tarea del alumno

Implementar en `solve.py` la siguiente función:

```
def solve_branch_and_bound_LDS(capacity, items, record_visiting_order=False):
    """ Mochila 0/1 resuelta con Branch & Bound y exploración tipo LDS
    (Limited Discrepancy Search). """
```

donde:

* `capacity`: entero con la capacidad de la mochila.
* `items`: lista de `Item(index, value, weight)` (namedtuple definida en `node.py`), en el orden de la entrada; `items[k].index` vale `k + 1`.
* `record_visiting_order`: si es `True`, se registra el orden de visita (`main.py` siempre lo llama con `True`).

La función debe retornar la siguiente **tupla** `(best_value, taken, visiting_order)` con el mejor valor, la lista de índices **1-based** de los ítems seleccionados y la lista con el `index` de cada nodo visitado.

**Nota:** El fichero `node.py` define la estructura `Node` que representa cada nodo en el árbol de búsqueda, con atributos como `index`, `taken`, `value`, `room`, y el método `estimate(items)`, que calcula el **bound**. `node.py` se proporciona completo y no debe modificarse: cambiar la estimación alteraría el orden de visita esperado.

## Ficheros requeridos

#### python main.py

```
from collections import namedtuple

from node import *
from solve import *
from utils import open_test_file, close_test_file, get_line

# set to a filename like "test1.txt" for local redirection
test_file = None
input_source = open_test_file(test_file)

first_line = get_line(input_source).split()
item_count = int(first_line[0])
capacity = int(first_line[1])
    
items = []
for i in range(1, item_count+1):
    line = get_line(input_source)
    parts = line.split()
    items.append(Item(i, int(parts[0]), int(parts[1])))

value, taken, visiting_order = \
    solve_branch_and_bound_LDS(capacity, items, True)

print(visiting_order)
print(value)
print(taken)

close_test_file(test_file, input_source)
```

#### Cargando

#### python solve.py

```
from node import *

def solve_branch_and_bound_LDS(capacity, items, record_visiting_order = False):
    """
    Mochila 0/1 con Branch & Bound y Limited Discrepancy Search (LDS).

    Completa esta función para que, dada la capacidad de la mochila y la
    lista de ítems, explore el árbol de decisiones (tomar / no tomar cada
    ítem) y devuelva la mejor selección, siguiendo las reglas de
    exploración indicadas en la sección "Tarea del alumno" del README.md.

    :param capacity: entero con la capacidad de la mochila.
    :param items: lista de Item(index, value, weight) (namedtuple definida en
        node.py), en el orden de la entrada; items[k].index vale k + 1.
    :param record_visiting_order: si es True, se debe registrar el 'index' de
        cada nodo extraído de la lista de nodos vivos (main.py siempre lo
        llama con True).
    :return: tupla (best_value, taken, visiting_order):
        - best_value: valor total de la mejor selección encontrada.
        - taken: lista de índices 1-based de los ítems seleccionados.
        - visiting_order: lista con el 'index' de cada nodo visitado, en
          orden de visita (lista vacía si no se registra).

    Restricciones:
        - Usa la clase Node de node.py y su método estimate(items) como
          bound; node.py se proporciona completo y no debe modificarse.
        - Usa una lista de Python ('alive') para los nodos vivos.
        - No uses networkx, itertools, yield from, collections.deque ni heapq.
        - No leas de la entrada ni imprimas: main.py lee los datos, construye
          la lista de ítems y muestra el resultado.
    """

    best_value = 0
    taken = []
    visiting_order = []

    # Completar aquí la implementación.

    return best_value, taken, visiting_order
```

#### Cargando

#### python node.py

```
from collections import namedtuple

Item = namedtuple("Item", ['index', 'value', 'weight'])

class Node:
    def __init__(self, index, taken, value, room):
        self.index = index
        self.taken = taken
        self.value = value
        self.room  = room

    def estimate(self, items):
        return self.value + sum(item.value for item in items[self.index:])
```

#### Cargando

#### python utils.py

```
import sys

def open_test_file(test_file):
    if test_file is not None:
        input_source = open(test_file, "r", newline="")
    else:
        input_source = sys.stdin
    return input_source

def close_test_file(test_file, input_source):
    if test_file is not None:
        input_source.close()
    return

def get_line(input_source):
    # Return a single line of text from the given input
    return input_source.readline().rstrip("\n")

def get_n_lines(input_source, n):
    # Return a list containing the next N lines of text from the given input
    input_list = []
    for j in range(n):
        input_list.append(get_line(input_source))
    return input_list
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)