# Lab_J0830: Ladron de casas con beneficio objetivo (Prog. Dinámica)

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") utils.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=343118))  
 **Tipo de trabajo**:  Individual  

## Enunciado

Un ladrón planea robar en una calle con `n` casas numeradas de `1` a `n` donde la casa `i` contiene un beneficio (cantidad de dinero) determinado por `v[i]`.

Sin embargo, el ladrón tiene dos restricciones:

1. **No puede robar dos casas adyacentes:** Si roba la casa `i`, no puede robar ni `i-1` ni `i+1`.
2. **Tiene un beneficio objetivo máximo `B`:** Un botín mayor levantaría sospechas y complicaría la huida, así que no desea superar `B`. Si no puede llegar, se acerca lo máximo posible sin superarlo.

En este ejercicio se pide calcular el **beneficio máximo** `best <= B` que puede conseguir el ladrón cumpliendo las restricciones y determinar la **lista de casas (índices)** que debe robar para conseguir dicho beneficio.

La solución debe implementarse mediante **[Programación Dinámica](https://aep27.ulpgc.es/mod/resource/view.php?id=167953 "Programación Dinámica") con Tabulation** usando el enfoque ***bottom-up*, iterativo**, rellenando la tabla correspondiente.

## Formato de entrada

La entrada tiene el siguiente formato:

```
n B
v1 v2 v3 ... vn
```

donde:

* `n` es el número de casas.
* `B` es el beneficio objetivo máximo.
* `v1..vn` son los beneficios de las casas (enteros positivos).

## Formato de salida

El formato de salida es el siguiente:

* En la primera línea: un entero con el **beneficio máximo** (`best`) que se puede obtener, cumpliendo las restricciones y sin superar `B`.
* En la segunda línea: la lista de **índices** de las casas robadas en **orden creciente**. Si no se roba ninguna casa, esta línea estará vacía.

> **NOTA:** Tener en cuenta que **puede haber varias selecciones distintas con el mismo beneficio óptimo**; en ese caso, cualquiera de ellas es una respuesta válida.

## Ejemplo de caso de prueba

El ladrón roba las casas 2 y 4 (beneficios 10 y 1, respectivamente), obteniendo exactamente `B = 11`. Sin el límite `B` podría obtener 12 robando las casas 2 y 5, pero esa combinación supera el objetivo y no es válida.

![C03_ej_new](img/2_C03_ej_new.png)

## Tareas del alumno

Implementar la siguiente función en `solve.py`:

```
def solve_knapsack(values: List[int], B: int) -> Tuple[int, List[int]]:
    """Devuelve (best_value, houses): beneficio máximo <= B y la lista
    de índices 1..n de las casas robadas, en orden creciente."""
```

La función debe devolver la tupla `(best_value, houses)`.

> **NOTA:** Los índices de la salida son `1..n`: la casa 1 corresponde a `values[0]`.

## Consideraciones y pistas

* La solución del **ladrón clásico** maximiza el beneficio sin ningún tope y le basta una tabla unidimensional. Aquí no basta con quedarse con el máximo de cada subproblema: ese máximo puede superar `B` y habría que descartarlo en favor de selecciones menores. La estructura de datos a manejar en este ejercicio es **bidimensional (2D)**: una tabla donde las filas corresponden a las casas consideradas y las columnas a los topes de beneficio posibles hasta `B`.
* Define `dp[i][b]` como el **mejor beneficio `<= b`** que se puede conseguir usando solo las casas `1..i` **sin robar adyacentes** y entonces, con `dp[0][b] = 0` para todo `b`, cada celda se rellena eligiendo la mejor de estas dos opciones:

  + **No robar la casa `i`:** el mejor beneficio ya alcanzable sin ella, `dp[i-1][b]`.
  + **Robar la casa `i`:** si `v[i] <= b`, se suma `v[i]` al mejor beneficio obtenible con las casas `1..i-2` sin superar `b - v[i]` (donde la casa `i-1` queda bloqueada por la adyacencia).
* Además del valor, hay que devolver la lista de casas robadas. Para reconstruirla no hace falta una tabla auxiliar: basta retroceder desde `dp[n][B]` comprobando en cada celda **si la opción de robar fue la que produjo el valor** que contiene.

## Ficheros requeridos

#### python main.py

```
from utils import open_test_file, close_test_file, get_line
from solve import *

# Para depuración local, p.ej. "test1.txt"
TEST_FILE = None

inp = open_test_file(TEST_FILE)

first = get_line(inp)
parts = first.strip().split()

n = int(parts[0])
B = int(parts[1])

# Leemos los beneficios v1..vn (pueden venir en una o varias líneas)
values = []
while len(values) < n:
    line = get_line(inp)
    values.extend(map(int, line.strip().split()))

best, houses = solve_knapsack(values, B)

# Línea 1: beneficio máximo (<= B)
print(best)

# Línea 2: lista de índices de casas robadas (1..n) en orden creciente
if houses:
    print(" ".join(str(h) for h in houses))
else:
    print()

close_test_file(TEST_FILE, inp)
```

#### Cargando

#### python solve.py

```
# solve_vpl.py — Plantilla para el estudiante
#
# Implementa la función solve_knapsack(values, B) usando Programación Dinámica.
#
# RECUERDA:
#   - No se pueden robar casas adyacentes.
#   - Se busca un beneficio máximo que NO supere B.
#   - Debes devolver también la lista de casas robadas.

from typing import List, Tuple

def solve_knapsack(values: List[int], B: int) -> Tuple[int, List[int]]:
    """
    Resuelve el problema del ladrón de casas con objetivo máximo B.

    Parámetros:
        values: lista de beneficios de cada casa (v[i]).
        B: beneficio objetivo máximo.

    Devuelve:
        (best_value, houses) donde:
          - best_value es el beneficio máximo <= B que se puede conseguir
            sin robar casas adyacentes.
          - houses es la lista (ordenada) de índices de las casas robadas.
    """

    return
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