# Lab_M1230: Ladron de exactamente K casas (Prog. Dinámica)

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") utils.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=343115))  
 **Tipo de trabajo**:  Individual  

## 

## Enunciado

Un ladrón debe **elegir exactamente K casas para robar** de una calle lineal pero **no puede robar dos casas adyacentes** y cada casa puede elegirse una única vez.

Se busca maximizar el botín con exactamente **K casas no adyacentes**. Si las restricciones no permiten esa cantidad, indicar `IMPOSIBLE`. Si hay varias selecciones con el mismo beneficio máximo, cualquiera de ellas es válida.

Para resolver este problema se debe aplicar **[Programación Dinámica](https://aep27.ulpgc.es/mod/resource/view.php?id=167953 "Programación Dinámica")**, mediante **Tabulation** (*bottom-up* con reconstrucción) o **Memoization** (*top-down* con caché).

> **NOTA:** Se acepta cualquiera de las dos pero solo se permiten estructuras básicas de Python: la caché de **Memoization** debe implementarse con un diccionario o tabla propia, sin `functools.lru_cache` ni bibliotecas externas.

## Formato de entrada

El formato de entrada estará formado por dos líneas:

```
n K
v1 v2 ... vn
```

donde:

* `n` es el número total de casas
* `K` es el número exacto de casas que el ladrón debe robar
* `v1, v2, ..., vn` son los beneficios de cada casa

> **NOTA:** En este ejercicio los valores son enteros y se cumple que `n ≥ 1`, `K ≥ 1` y `valor_i ≥ 0`. Además, las casas se numeran desde `1`, en su orden de aparición.

## Formato de salida

Si existe solución, se mostrarán exactamente dos líneas:

```
beneficio=VALOR
seleccion=[i1, i2, ...]
```

> **NOTA:** La lista usa índices desde `1` en orden creciente. Si es imposible, la salida es una única línea con el texto: `IMPOSIBLE`.

## Ejemplo de caso de prueba

```
 
```

En este ejemplo se eligen exactamente las casas `2` y `5`, que no son adyacentes: `15 + 10 = 25`.

![c10_ej](img/2_c10_ej.png)

## Tarea del alumno

Implementar la siguiente función en `solve.py`:

```
def solve(values, count):
    """Maximizar el botín con exactamente K casas no adyacentes."""
```

donde `values` es la **lista de beneficios** de cada casa y `count` es el **número exacto de casas a robar** (`K`).

Retornar una **tupla** `(beneficio, seleccion)` con beneficio entero y lista de índices crecientes. La imposibilidad se indica retornando `(None, [])`, no con una cadena ni con "infinito" ya que `main.py` se encarga de formatear la salida y mostrar el mensaje "IMPOSIBLE".

#### Pistas y consideraciones

* A diferencia del ladrón de casas clásico, aquí no basta con saber en qué casa estás sino que el estado debe recordar también cuántas casas llevas robadas. Como consecuencia, habrá que pasar de una tabla 1D a una de 2D.
* A diferencia del ladrón de casas clásico, aquí no basta con el beneficio sino que hay que reconstruir qué casas se han robado. Para ello habrá que recorrer la tabla 2D una vez rellenada, teniendo en cuenta que al robar una casa se salta la adyacente.
* Tener en cuenta que la tabla se debe rellenar de la última casa a la primera y la reconstrucción debe hacerse de la primera a la última.
* No siempre es posible elegir tantas casas como se piden. Asegúrate de que la tabla o caché usada distingue "no se pueden elegir tantas casas" de un botín real, y de que ese estado imposible no acaba contando como beneficio.
* La mejor selección para `K` casas no tiene por qué parecerse a la mejor para `K-1`.

## Ficheros requeridos

#### python main.py

```
from utils import open_test_file, close_test_file, get_line
from solve import solve

test_file = None  # Para depuración local puede usarse "test1.txt".
source = open_test_file(test_file)
try:
    n, count = map(int, get_line(source).split())
    values = list(map(int, get_line(source).split()))
    result, chosen = solve(values, count)
    if result is None:
        print("IMPOSIBLE")
    else:
        print(f"beneficio={result}")
        print(f"seleccion={chosen}")
finally:
    close_test_file(test_file, source)
```

#### Cargando

#### python solve.py

```
def solve(values, count):
    """
    Maximizar el botín con exactamente K casas no adyacentes.
    Si las restricciones no permiten esa cantidad, indicar 'IMPOSIBLE'.

    Parámetros: values: lista de beneficios; count: número exacto K de casas.
    Retorna (beneficio, indices_1_based) con índices crecientes.
    Si no hay solución, retorna (None, []).

    Consideraciones:
    - Si hay varias selecciones con el mismo beneficio máximo, cualquiera es válida.
    - Implementa DP con tabulación o memoización.
    - No leas ni imprimas; main.py gestiona la entrada y el formato.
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