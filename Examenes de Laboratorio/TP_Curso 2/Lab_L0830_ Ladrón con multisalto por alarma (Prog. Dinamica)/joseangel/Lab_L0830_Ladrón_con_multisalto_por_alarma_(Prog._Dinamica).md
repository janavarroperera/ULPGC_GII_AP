# Lab_L0830: Ladrón con multisalto por alarma (Prog. Dinamica)

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") utils.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=343110))  
 **Número máximo de ficheros**: 4  
 **Tipo de trabajo**:  Individual  

## Enunciado

Un ladrón va recorriendo una calle con casas donde cada casa tiene un valor (**beneficio**) si la roba. Sin embargo, las casas tienen alarma y, si roba una casa, **debe saltarse las dos siguientes** para no activar la alarma de la zona.

Este ejercicio a resolver mediante **[Programación Dinámica](https://aep27.ulpgc.es/mod/resource/view.php?id=167953 "Programación Dinámica") (DP) por Tabulación** es una variante del clásico problema del **ladrón de casas (house robber)** pero con una **restricción de salto** diferente lo que cambia la **ecuación de recurrencia**.

## Formato de entrada

La entrada consiste en las siguientes dos líneas:

```
n
v1 v2 ... vn
```

donde:

* Primera línea: un entero `n` con el número de casas.
* Segunda línea: `n` enteros con los valores (beneficios del robo) de cada casa `vi` donde `i=1..n` y `vi >= 0`.

## Formato de salida

La salida contiene en las siguientes dos líneas:

```
max_benefit=X
houses=[i1,i2,...]
```

donde:

* Primera línea: `max_benefit=X` donde `X` es el **beneficio máximo** posible.
* Segunda línea: `houses=[i1,i2,...]` con la lista de los **índices** de las casas **(1-based)** que se han robado para conseguir ese beneficio.

> **NOTA:** Si hubiera **varias soluciones óptimas**, basta con devolver una de ellas.

## Ejemplo de caso de prueba

```
![c02_ej_new](img/2_c02_ej_new_(1).png)
```

## Tarea del alumno

Implementar en `solve.py` la siguiente función:

```
def solve_house_robber(values: List[int]) -> Tuple[int, List[int]]:
    """
    Variante del ladrón de casas con salto por alarma:
    Si robas la casa i, debes saltarte las dos siguientes (i-1 e i-2),
    es decir, solo puedes sumar lo mejor de i-3.

    Recibe la lista `values` con los valores de las casas.
    Devuelve: (max_benefit, houses_1_based)
    """
```

## Ficheros requeridos

#### python main.py

```
from utils import open_test_file, close_test_file, get_line
from solve import *

# cambiar a "test1.txt" para depurar localmente
TEST_FILE = None  

inp = open_test_file(TEST_FILE)
line = get_line(inp)
n = int(line.strip())
values_line = get_line(inp).strip()
values = list(map(int, values_line.split()))

max_benefit, houses = solve_house_robber(values)

print(f"max_benefit={max_benefit}")
print("houses=[" + ",".join(map(str, houses)) + "]")

close_test_file(TEST_FILE, inp)
```

#### Cargando

#### python solve.py

```
from typing import List, Tuple

def solve_house_robber(values: List[int]) -> Tuple[int, List[int]]:
    """
    Variante del ladrón de casas con salto por alarma:
    Si robas la casa i, debes saltarte las dos siguientes (i-1 e i-2), 
    es decir, solo puedes sumar lo mejor de i-3.

    Recibe la lista `values` con los valores de las casas.
    Devuelve: (max_benefit, houses_1_based)
    """

    max_benefit = 0 # mejor beneficio
    houses = [] # lista de casas robadas 

    return max_benefit, houses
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