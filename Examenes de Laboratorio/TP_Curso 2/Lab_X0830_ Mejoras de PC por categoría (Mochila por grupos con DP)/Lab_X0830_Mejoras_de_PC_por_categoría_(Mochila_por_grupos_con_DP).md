# Lab_X0830: Mejoras de PC por categoría (Mochila por grupos con DP)

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") utils.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=343117))  
 **Tipo de trabajo**:  Individual  

## Contexto

Un estudiante quiere ampliar su ordenador con un **presupuesto** de `B` euros pero la tienda le ofrece mejoras organizadas en `G` **categorías** (procesador, tarjeta gráfica, memoria, disco…), y en cada categoría hay varias opciones con un **coste** y una **mejora de rendimiento** estimada (categorizadas por puntos).

Como no tiene sentido instalar dos procesadores o dos tarjetas gráficas, **de cada categoría puede comprar como mucho una opción**, o ninguna si prefiere dedicar el dinero a otras categorías.

## Objetivo

Elegir, como mucho, **una opción por categoría** de forma que el coste total no supere `B` y la **mejora de rendimiento total sea máxima**.

Para resolverlo se debe aplicar **[Programación Dinámica](https://aep27.ulpgc.es/mod/resource/view.php?id=167953 "Programación Dinámica")** usando **Memoization** (*top-down* con caché).

Considerando que `dp[g][c]` es la **mayor mejora de rendimiento** obtenible usando las `g` primeras categorías sin gastar más de `c` euros y en cada categoría se compra **una opción o ninguna**, la ecuación de recurrencia vendría expresada de la siguiente manera:

```
dp[0][c] = 0
dp[g][c] = max(dp[g-1][c],                                  # ninguna
               max_j { dp[g-1][c - coste_j] + mejora_j })   # opción j (con coste_j ≤ c)
```

La respuesta del problema sería `dp[G][B]` y entonces, a partir de las decisiones tomadas, se debería reconstruir las elecciones.

> **NOTA:** Solo se permite el uso de estructuras básicas de Python por lo que la caché de **Memoization** debe implementarse **con un diccionario o una tabla propia**, sin `functools.lru_cache` ni bibliotecas externas.

## Formato de entrada

```
G B
M1
r11 c11
...
r1M1 c1M1
M2
r21 c21
...
```

donde:

* `G` es el número de categorías (`G ≥ 1`) y `B` el presupuesto en euros (`B ≥ 1`).
* Para cada categoría, una línea con el **número de opciones** `Mg ≥ 1`, seguida de `Mg` líneas con la **mejora de rendimiento** `r ≥ 1` y el **coste** `c ≥ 1` de cada opción, en ese orden.

> **NOTA:** Las categorías se numeran desde `1` en su **orden de aparición**, y las opciones de cada categoría también desde `1`.

## Formato de salida

```
rendimiento=X
eleccion=[e1, e2, ..., eG]
```

donde `X` es la mejora total máxima y `eg` el número (desde `1`) de la opción comprada en la categoría `g`, o `0` si no se compra nada en esa categoría.

> **NOTA:** Si hay varias elecciones con la misma mejora máxima, **cualquiera de ellas es válida**.

## Ejemplo de caso de prueba

**Entrada:**

```
3 500
3
30 200
45 320
20 120
2
60 300
35 180
2
15 80
25 150
```

**Salida esperada:**

```
![c03_ej](img/2_c03_ej.png)
```

En este ejemplo se compra la opción 3 del procesador (120 €), la opción 1 de la gráfica (300 €) y la opción 1 de la memoria (80 €): 500 € con `20 + 60 + 15 = 95` puntos.

## Tarea del alumno

Implementar la siguiente función en `solve.py`:

```
def solve(budget, groups):
    """Elige como mucho una mejora por categoría sin superar el presupuesto."""
```

donde:

* `budget`: presupuesto `B`.
* `groups`: lista con **una entrada por categoría**; cada entrada es una **lista de tuplas** `(mejora, coste)`.

La función debe retornar una **tupla** `(rendimiento, eleccion)`, con `eleccion` como una lista de `G` enteros (donde `0` = ninguna opción).

> **NOTA:** `main.py` lee la entrada, construye la lista de categorías e imprime el resultado.

## Ficheros requeridos

#### python main.py

```
from utils import open_test_file, close_test_file, get_line, get_n_lines
from solve import solve

test_file = None  # Usar "test1.txt" unicamente para depuracion local.
input_source = open_test_file(test_file)
try:
    # Primera linea: numero de categorias y presupuesto.
    num_groups, budget = map(int, get_line(input_source).split())
    # Cada categoria: una linea con M seguida de M lineas "mejora coste".
    groups = []
    for _ in range(num_groups):
        num_options = int(get_line(input_source))
        groups.append([tuple(map(int, line.split()))
                       for line in get_n_lines(input_source, num_options)])

    gain, selection = solve(budget, groups)

    print(f"rendimiento={gain}")
    print(f"eleccion={selection}")
finally:
    close_test_file(test_file, input_source)
```

#### Cargando

#### python solve.py

```
def solve(budget, groups):
    """
    Elige como mucho una mejora por categoría sin superar el presupuesto.

    Parámetros:
        budget: presupuesto máximo en euros.
        groups: lista con una entrada por categoría; cada entrada es una
            lista de tuplas (mejora, coste) con sus opciones.

    Retorna:
        Tupla (rendimiento, eleccion), donde eleccion es una lista con el
        número (1-based) de la opción comprada en cada categoría, o 0 si
        no se compra ninguna.

    Debe resolverse con Programación Dinámica (usando Memoization).
    La caché de Memoization debe ser propia (sin functools.lru_cache).
    La lectura y presentación de resultados se realizan desde main.py.
    """

    pass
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