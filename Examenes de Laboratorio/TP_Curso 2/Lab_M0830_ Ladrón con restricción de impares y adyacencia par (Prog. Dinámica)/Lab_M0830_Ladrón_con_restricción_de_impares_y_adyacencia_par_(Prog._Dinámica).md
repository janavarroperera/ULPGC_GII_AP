# Lab_M0830: Ladrón con restricción de impares y adyacencia par (Prog. Dinámica)

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") utils.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=343113))  
 **Número máximo de ficheros**: 4  
 **Tipo de trabajo**:  Individual  

## 

## Contexto

Un ladrón quiere robar en una urbanización formado por una fila de casas donde cada casa contiene una cierta cantidad de dinero que puede robar. El ladrón quiere maximizar el beneficio total robado, pero debe respetar dos restricciones de seguridad impuestas por el sistema de alarmas de la urbanización: Si se roba en **una casa con número impar** o si se roban **dos casas demasiado cercanas dentro del conjunto de casas pares** vigiladas, salta la alarma.

Por tanto, el ladrón solo puede robar en casas de índice **par** (2, 4, 6, … en numeración **1-based**) y, además, entre las casas pares que robe debe dejar siempre **al menos una casa par de separación**. Por ejemplo, podría robar en las casas 2 y 6, o 4 y 8, pero **no** en 2 y 4 ni en 4 y 6.

## Objetivo

Dado un conjunto de casas y el valor que puede robar en cada una, se pide calcular el **beneficio máximo** que puede obtener el ladrón respetando las restricciones de seguridad impuestas por el sistema de alarmas de la urbanización y determinar el conjunto de casas (sus **índices 1-based**) en las que debe robar para conseguir dicho beneficio máximo.

> **Nota:** Para implementar la solución que se pide debe usarse **[Programación Dinámica](https://aep27.ulpgc.es/mod/resource/view.php?id=167953 "Programación Dinámica") (DP) con Tabulación**.

## Formato de entrada

La entrada tendrá este formato:

```
N
v1
v2
...
vN
```

donde:

* `N` es el número de casas (entero positivo).
* `vi` es el valor (beneficio) de la casa `i`, para `i = 1..N`.

## Formato de salida

El formato de la salida contendrá exactamente **dos líneas**:

```
B_Max
[ij, ik]
```

donde:

* En la primera línea, un entero con el **beneficio máximo** alcanzable respetando las restricciones.
* En la segunda línea, una lista con los **índices** de las casas elegidas (en numeración **1-based**), en **orden creciente**.

## Ejemplo de caso de prueba

```
 
```

**![c03_ej](img/2_c03_ej.png)**

**Explicación:**

* Casa 1: `3`
* Casa 2: `10`
* Casa 3: `3`
* Casa 4: `1`
* Casa 5: `2`

Solo se puede robar en casas de índice par: 2 y 4. Además, si se roba en una casa par, la siguiente casa par que se robe debe dejar **una par de separación**:

* Robar la casa 2 → beneficio `10`.
* No se pueden robar 2 y 4 a la vez porque **no hay una casa par de separación** entre ellas.

Por tanto, la solución óptima respetando las restricciones es robar solo la casa 2.

## Tarea del alumno

Implementar en `solve.py` la siguiente función:

```
def solve_tabulation(items):
    """
    Recibe una lista de valores de las casas y devuelve (max_benefit, taken).

    Parámetros:
    items (list): Lista de enteros `v0, v1, ..., v_{N-1}`,
    donde `v_i` es el valor de la casa `i+1` (índice 1-based).

    Retorna:
    max_benefit (int): Beneficio máximo alcanzable respetando las restricciones.
    taken (list): Lista de índices 1-based de las casas elegidas en orden creciente.
    """
```

## Ficheros requeridos

#### python main.py

```
# -----------------------------------------------------------------
# Para redireccionar la entrada en Wing 101 crea un fichero con
# los datos de entrada en la misma carpeta donde tienes el fichero
# main.py de este ejercicio y añade aquí una string con el nombre
# del fichero.
#    Ejemplo:
#    test_file = "test1.txt"

from utils import *

test_file    = None
input_source = open_test_file (test_file)

# ----------------------------------------------------------------
from solve  import *

first_line = get_line(input_source).split()
item_count = int(first_line[0])

items = []
for i in range(1, item_count+1):
    parts = get_line(input_source).split()
    items.append(int(parts[0]))

value, taken = solve_tabulation(items)

print(value)
print(taken)

# ----------------------------------------------------------------
# Cerramos fichero (si se utiliza para redireccionar entrada)

close_test_file(test_file, input_source)
```

#### Cargando

#### python solve.py

```
# solve_vpl.py
# Esqueleto de la función de tabulación para implementar por los alumnos.

def solve_tabulation(items):
    """
    Calcula el beneficio máximo y las casas robadas.

    Parámetros
    ----------
    items : list[int]
        Lista de valores de las casas en orden, donde items[i] es el valor
        de la casa i+1 (índice 1-based).

    Devuelve
    --------
    (max_benefit, taken) : (int, list[int])
        max_benefit es el beneficio máximo alcanzable respetando las
        restricciones del enunciado.
        taken es la lista de índices 1-based de las casas robadas,
        en orden creciente.
    """

    # Implementar la solución por Programación Dinámica con tabulación.
    # Debe respetar las restricciones de impares y adyacencia entre pares.
    return 0, []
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