# Lab_X0830: Mochila 01 voraz con densidad frente al mejor objeto

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") simple\_queue.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") simple\_stack.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") utils.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=343108))  
 **Número máximo de ficheros**: 6  
 **Tipo de trabajo**:  Individual  

**Contexto**

Se dispone de una **mochila con capacidad limitada** y de una **colección de objetos**, cada uno con un **valor** y un **peso**. Cada objeto se puede seleccionar **una sola vez** (no se permiten fracciones ni repeticiones).

La **estrategia voraz por densidad** (valor/peso) es rápida, pero en la **mochila 0/1** puede fallar: si hay muchos objetos pequeños con buena densidad, los toma primero y luego no deja sitio por ejemplo para un objeto grande que, él solo, vale más que todos ellos.

Como ejemplo de ello, con capacidad 10, un objeto de valor 2 y peso 1 y otro de valor 10 y peso 10, la voraz por densidad toma el primero (densidad 2) y ya no le cabe el segundo: obtiene 2, cuando el segundo objeto solo daría 10.

En este ejercicio se pide implementar una estrategia que corrige ese defecto calculando **dos soluciones candidatas** y quedándose con **la mejor de las dos**.

**Objetivo**

Calcular y devolver:

1. **Densidad:** la **selección voraz** por densidad (valor/peso).
2. **Objeto suelto:** el objeto de mayor valor **que cabe por sí solo** en la mochila.
3. **Mejor:** la candidata con **mayor valor total** de las dos anteriores (selección voraz vs. objeto suelto).

**NOTA:** Los objetos se numeran desde 1, según su orden en la entrada.

**Formato de entrada**

N C

valor\_1 peso\_1

valor\_2 peso\_2

...

valor\_N peso\_N

donde:

* N >= 1 es el **número de objetos** y C >= 1 es la **capacidad** de la mochila.
* Cada una de las siguientes N líneas contiene dos enteros positivos: **valor** y **peso**, en ese orden.

**Formato de salida**

Se imprimen exactamente tres líneas:

Densidad: [i1, i2, ..., ik] valor\_total

Objeto: [j] valor

Mejor: [m1, m2, ..., mr] valor\_total

donde cada lista contiene los **índices elegidos en orden ascendente** con el formato de lista de Python. Si en una selección no cabe ningún objeto, se muestra como "[] 0".

**Criterios de selección y desempate:**

* **Densidad:** se recorren los objetos por **densidad decreciente** y se toma cada objeto si su peso no supera la capacidad restante, **sin volver atrás**. En igualdad de densidad se atiende primero el de **menor índice**.
* **Objeto suelto:** de los objetos cuyo **peso** no supera C, el de **mayor valor**; en caso de empate, el de **menor índice**. Si todos los objetos tienen un peso superior a C entonces ninguno cabe en la mochila y las tres selecciones serán vacías, correspondiendo esta selección a [] 0.
* **Mejor:** el objeto suelto solo sustituye a la selección por densidad si su valor es **estrictamente mayor** mientras que, en caso de empate, se conserva la selección por densidad.

**Ejemplo de caso de prueba**

**Entrada:**

3 10

2 1

10 10

3 3

**Salida esperada:**

Densidad: [1, 3] 5

Objeto: [2] 10

Mejor: [2] 10

 

En este ejemplo, las densidades son 2, 1 y 1. La selección por densidad toma el objeto 1 (quedan 9), no le cabe el 2 (peso 10) y toma el 3 (quedan 6): valor 5. El objeto de mayor valor que cabe solo es el 2 (valor 10), que supera a la selección por densidad y es, por tanto, la mejor.

![c01_ej](img/2_c01_ej.png)

**Tarea del alumno**

Implementar en solve.py la siguiente función:

def solve(capacity, input\_list):

    ...

donde:

* capacity es la capacidad de la mochila.
* input\_list contiene N cadenas de texto con formato "valor peso" cuya conversión a enteros se debe realizar dentro de solve().

La función debe devolver una tupla con las siguientes **tres selecciones**, cada una como (indices, valor) con los índices numerados desde 1:

(densidad, objeto, mejor)

*# por ejemplo: (([1, 3], 5), ([2], 10), ([2], 10))*

**NOTA:** La función no debe leer ni imprimir ya que main.py se encarga de la entrada y la salida.

**Recomendación:** Usar Fraction de la *biblioteca estándar* para comparar exactamente valor/peso. La división habitual "/" produce números de coma flotante y, con enteros grandes, puede redondear cocientes distintos como si fueran iguales y alterar el orden o los desempates.

![](TP1.9%20-%20Mochila%2001%20voraz%20con%20densidad%20frente%20al%20mejor%20suelto.fld/image001.png)

**Pistas y consideraciones**

* El **objeto suelto** debe caber solo: el objeto con mayor valor de la entrada puede no ser candidato si pesa más que C.
* La **selección por densidad** puede contener ya el mejor objeto suelto por lo que, en ese caso, ese objeto nunca podrá superarla y la mejor opción será la selección por densidad.
* Esta combinación garantiza obtener **al menos la mitad del valor óptimo**, pero sigue sin garantizar el óptimo ya que estamos usando una **heurística voraz** mejorada, no una búsqueda exhaustiva.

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
    # Siguientes N lineas: "valor peso" sin convertir (lo hace solve()).
    input_list = get_n_lines(input_source, num_items)

    greedy, single, best = solve(capacity, input_list)

    # Salida VPL: tres lineas con indices ordenados y valor total.
    for label, (indexes, value) in (("Densidad", greedy),
                                    ("Objeto", single),
                                    ("Mejor", best)):
        print(f"{label}: {sorted(indexes)} {value}")
finally:
    close_test_file(test_file, input_source)
```

#### Cargando

#### python solve.py

```
# Esqueleto del alumno: completa solve() sin cambiar su firma.
#
# capacity: capacidad entera de la mochila (C >= 1).
# input_list: lista con N cadenas "valor peso" (una por objeto, en orden de
#             entrada). La conversion a enteros se hace dentro de solve().
#
# Debe devolver una tupla con TRES selecciones, cada una (indices, valor):
#   (densidad, objeto_suelto, mejor)
# - densidad: seleccion voraz por valor/peso descrita en el enunciado.
# - objeto:   el objeto de mayor valor que cabe solo en la mochila.
# - mejor:    la de mayor valor de las dos anteriores (empate: densidad).
# Los indices empiezan en 1 y van en orden ascendente; sin objetos: ([], 0).
#
# No leas ni imprimas: main.py gestiona la entrada y la salida.

from fractions import Fraction

def solve(capacity, input_list):
    greedy = ([], 0)
    single = ([], 0)
    best = ([], 0)

    # Resuelve aqui tu ejercicio
    # ...

    return greedy, single, best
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