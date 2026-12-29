# Lab_L1230: Clasificación de hoteles en web de reservas (QuickSort)

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") utils.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=343112))  
 **Número máximo de ficheros**: 4  
 **Tipo de trabajo**:  Individual  

## 

## Objetivo

Una web de reservas (tipo Booking o Expedia) gestiona miles de hoteles con distintas puntuaciones de usuarios (`1-10`).

Ya que necesitamos ordenar rápidamente para mostrar rankings actualizados en tiempo real, se pide hacerlo usando **QuickSort** y ordenar por: 1) **`rating` descendente**, 2) **`reviews` descendente** (en caso de empate), 3) **`name` ascendente** (desempate final).

## Formato de entrada

El formato de entrada es el siguiente:

```
N
<name_1> <rating_1> <reviews_1>
...
<name_N> <rating_N> <reviews_N>
```

donde:

* Primera línea: `N` es el número de hoteles.
* Siguientes `N` líneas: Una línea por hotel que contiene `nombre` (sin espacios), `rating` (entero), `reviews` (entero).

## Formato de salida

El formato de salida es una única línea con lista entre corchetes de nombres separados por coma y espacio, en el orden resultante del criterio comentado anteriormente:

```
[NameA, NameB, NameC]
```

## Ejemplo de caso de prueba c04_ej

```
 
```

## Tarea del alumno

Implementar la siguiente función en `solve.py`:

```
def sort_hotels_by_rating(hotels: List[Tuple[str, int, int]]) -> List[Tuple[str, int, int]]:
    """
    Devuelve una nueva lista con los hoteles ordenados con QuickSort usando:
    - rating descendente
    - reviews descendente (en empates de rating)
    - name ascendente (desempate final)

    Nota: Cada hotel se representa como (name: str, rating: int, reviews: int).
    """
```

## Ficheros requeridos

#### python main.py

```
from utils import open_test_file, close_test_file, get_line
from solve import sort_hotels_by_rating 

TEST_FILE = None  # e.g., "test1.txt" para debug local

def parse_input(source):
    line = get_line(source)
    n = int(line.strip())
    hotels = []
    
    for _ in range(n):
        line = get_line(source)
        name, rating, reviews = line.strip().split()
        rating_val = int(rating)
        reviews_val = int(reviews)
        hotels.append((name, rating_val, reviews_val))

    return hotels

inp = open_test_file(TEST_FILE)
hotels = parse_input(inp)

sorted_hotels = sort_hotels_by_rating(hotels)

names = [name for name, _, _ in sorted_hotels]
print("[" + ", ".join(names) + "]")

close_test_file(TEST_FILE, inp)
```

#### Cargando

#### python solve.py

```
# solve.py — Lógica a implementar por el alumno

from typing import List, Tuple

def sort_hotels_by_rating(hotels: List[Tuple[str, int, int]]) -> List[Tuple[str, int, int]]:
    """
    Devuelve una nueva lista con los hoteles ordenados con QuickSort usando:
    - rating descendente
    - reviews descendente (en empates de rating)
    - name ascendente (desempate final)

    Nota: Cada hotel se representa como (name: str, rating: int, reviews: int).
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