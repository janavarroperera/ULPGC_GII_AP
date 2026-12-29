# ORD-2022: Python: Partition

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") my\_tests.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") test\_utils.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=168950))  
 **Tipo de trabajo**:  Individual  

**Algoritmo Partition**

Dada una lista no vacía de números enteros (**items**) programa el algoritmo de partición para QuickSort utilizando como pivote el elemento más a la izquierda de la sublista de items que hay entre las posiciones **left\_pos** y **right\_pos** (ámbas incluidas):

              partition(**items**, **left\_pos**, **right\_pos**)

**items** es una lista no vacía que sólo contiene números enteros

**left\_pos** es la posición del primer elemento de la sublista de items  
    **right\_pos** es la posición del ultimo elemento de la sublista de items  
     
Retorna la posición definitiva del pivote en la lista de items.

Ejemplo:  
  
              Entrada                                  Salida  
      ----------------------           -------------  
          items = [20,30,10]               [10,20,30]  
       left\_pos = 0                             return 1 # Posición final del pivote  
      right\_pos = 2  
  
En este ejemplo la sublista es la lista completa (left\_pos = 0, right\_pos = 2), el pivote es el valor 20 y la función retorna la lista de items modificada tras la partición y el valor 1 que es la posición final del pivote 20 en la lista de salida.

## Ficheros requeridos

#### python main.py

```
from solve    import *
from my_tests import *

# Check my tests
tests = My_Tests()
tests.test_from_data_to_item()
tests.test_1()
# ..             # Add more tests as you consider convenient

first_line = input().split()
numValues  = int(first_line[0])
left       = int(first_line[1])
right      = int(first_line[2])

items = []
for j in range(1, numValues+1):
    parts = input().split()
    items.append(int(parts[0]))
assert right <= len(items)-1

# Solve the exercise

pos_pivote = partition(items, left, right)
print(pos_pivote, items)
```

#### Cargando

#### python solve.py

```
def partition(items, left_pos, right_pos):
   """
       items: lista no vacía que sólo contiene números enteros
    left_pos: posición del primer elemento de la sublista de items
   right_pos: posición del ultimo elemento de la sublista de items
   
   Dada una lista no vacía de números enteros (items) programa el
   algoritmo de partición para QuickSort utilizando como pivote el
   elemento más a la izquierda de la sublista de items que hay entre
   las posiciones left_pos y right_pos (ámbas incluidas).

   Retorna la posición definitiva del pivote en la lista de items.

   Ejemplo:
              Entrada               Salida
      ----------------------     -------------
          items = [20,30,10]      [10,20,30]
       left_pos = 0               return 1 # Posición final del pivote
      right_pos = 2

    En este ejemplo la sublista es la lista completa (left_pos = 0,
    right_pos = 2), el pivote es el valor 20 y la función retorna
    la lista de items modificada tras la partición y el valor 1
    que es la posición final del pivote 20 en la lista de salida.
   """

   return 0
```

#### Cargando

#### python my\_tests.py

```
import unittest

from test_utils  import *
from solve       import *

class My_Tests(unittest.TestCase):
    def test_from_data_to_item(self):
        content = """3 0 2
                     20
                     30
                     10
                  """
        items, left, right = from_data_to_items(content)
        self.assertEqual(0, left)
        self.assertEqual(2, right)
        self.assertEqual([20,30,10], items)
        return

    # Ejemplo:
    #           Entrada              Salida
    #           -------              ------
    #       items = [20,30,10]     [10,20,30]
    #    left_pos = 0              return 1
    #   right_pos = 2              # Posición final del pivote

    def test_1(self):
        content = """3 0 2
                     20
                     30                  
                     10
                  """
        items, left, right = from_data_to_items(content)
        pos_pivote = partition(items, left, right)

        self.assertEqual([10,20,30], items)
        self.assertEqual(pos_pivote, 1)
        return
```

#### Cargando

#### python test\_utils.py

```
# Routine used in my_tests.py to read input-data from a string!

def from_data_to_items(input_data):
    lines = input_data.split('\n')

    first_line = lines[0].split()
    numValues  = int(first_line[0])
    left       = int(first_line[1])
    right      = int(first_line[2])

    items = []
    for i in range(1, numValues+1):
        line  = lines[i]
        parts = line.split()
        items.append(int(parts[0]))
    assert right <= len(items)-1

    return items, left, right
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)