# Lab_L830: Iterador doble para matriculas de coche con yield

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") simple\_queue.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") simple\_stack.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") utils.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=343100))  
 **Número máximo de ficheros**: 7  
 **Tipo de trabajo**:  Individual  

**Contexto**

Una matricula de coche esta formada por **4 numeros** seguidos de **3 letras** (por ejemplo, 1234BCD). Si queremos enumerar todas las **combinaciones posibles** (matriculas) a partir de unos **dominios concretos** para cada posicion, podemos ver el problema como el producto cartesiano de dos partes independientes: la **parte numerica** (4 posiciones), y la **parte alfanumerica** (3 posiciones).

La idea de este ejercicio es combinar **dos iteradores** basados en yield: uno genera todas las **combinaciones de numeros** y otro todas las **combinaciones de letras**. Un **iterador combinado** recorre el primero y, para cada combinacion de numeros, agota el segundo (cada combinacion de letras), emitiendo la matricula completa.

**Objetivo**

Programar el algoritmo requerido usando yield:

1. Un **iterador generico** My\_Iterator que genere todas las combinaciones posibles de num\_positions posiciones, donde cada posicion toma valores de un **dominio concreto**.
2. Un **iterador combinado** Plate\_Iterator que use **dos** My\_Iterator (uno para los 4 numeros y otro para las 3 letras) y genere cada matricula como una cadena de texto con el formato "NNNNLLL".

**NOTA:** Cada combinacion se produce como una lista, en el mismo orden que las produciria cualquier bucle anidado: la parte numerica varia mas lento y, para cada combinacion numerica, la parte de letras varia mas rapido (la ultima letra es la que cambia primero).

**Formato de entrada**

num\_digits

d1\_1 d1\_2 ... d1\_k

d2\_1 d2\_2 ... d2\_m

d3\_1 d3\_2 ... d3\_p

d4\_1 d4\_2 ... d4\_q

num\_letters

l1\_1 l1\_2 ... l1\_r

l2\_1 l2\_2 ... l2\_s

l3\_1 l3\_2 ... l3\_t

donde:

* Linea 1: un entero num\_digits con el **numero de posiciones numericas** (en la matricula es 4).
* Siguientes num\_digits lineas: los **valores del dominio de cada digito**, separados por espacios (enteros).
* Siguiente linea: un entero num\_letters con el **numero de posiciones de letras** (en la matricula es 3).
* Siguientes num\_letters lineas: los **valores del dominio de cada letra**, separados por espacios (cadenas de un caracter).

**Formato de salida**

Cada matricula se imprime en una linea, como una cadena de texto formada por los 4 numeros seguidos de las 3 letras:

NNNNLLL

**Ejemplo de caso de prueba**

**Entrada:**

4

1 2

3 4

5 6

7 8

3

A B

C D

E F

**Salida esperada (primeras lineas):**

```
1357ACE
```

```
1357ACF
```

```
1357ADE
```

```
1357ADF
```

```
1357BCE
```

```
1357BCF
```

```
1357BDE
```

```
1357BDF
```

```
1358ACE
```

```
1358ACF
```

...

2468BDF

En total se generan 2\*2\*2\*2 \* 2\*2\*2 = 128 matriculas.

**Tarea del alumno**

Implementar las clases My\_Iterator y Plate\_Iterator en el archivo solve.py:

class My\_Iterator:

    def \_\_init\_\_(self, num\_positions, value\_lists):

        """Almacena la configuracion del iterador."""

 

    def next(self):

        """Generador que produce cada combinacion como lista usando yield."""

 

 

class Plate\_Iterator:

    def \_\_init\_\_(self, num\_digits, digit\_values, num\_letters, letter\_values):

        """Construye dos My\_Iterator: uno para numeros y otro para letras."""

 

    def next(self):

        """Combina ambos iteradores con yield y produce cada matricula

        como una cadena 'NNNNLLL'."""

Las clases a implementar deben:

* Usar yield para generar las combinaciones / matriculas.
* My\_Iterator debe producir las combinaciones en el orden de bucles anidados (ultima posicion varia mas rapido).
* Plate\_Iterator debe combinar los dos iteradores: para cada combinacion de numeros, recorrer todas las combinaciones de letras.
* No usar librerias externas (itertools) ni yield from.

**NOTA:** No está permitido usar yield from ni itertools.

**Archivos principales:**

* main.py: lee la entrada, construye el **iterador combinado** y lo usa para imprimir las matriculas.
* solve.py: contiene las **clases** My\_Iterator y Plate\_Iterator que el ejercicio pide implementar.

## Ficheros requeridos

#### python main.py

```
from utils import open_test_file, close_test_file, get_line
from solve import Plate_Iterator

TEST_FILE = None  # Cambiar a "test1.txt" para pruebas locales

inp = open_test_file(TEST_FILE)

# --- Parte numerica: 4 posiciones ---
num_digits = int(get_line(inp).split()[0])

digit_values = []
for _ in range(num_digits):
    line = get_line(inp).split()
    int_values = [int(value) for value in line]
    digit_values.append(int_values)

# --- Parte de letras: 3 posiciones ---
num_letters = int(get_line(inp).split()[0])

letter_values = []
for _ in range(num_letters):
    line = get_line(inp).split()
    letter_values.append(line)  # se mantienen como cadenas

# --- Iterador combinado de matricula ---
obj = Plate_Iterator(num_digits, digit_values, num_letters, letter_values)
for plate in obj.next():
    print(plate)

close_test_file(TEST_FILE, inp)
```

#### Cargando

#### python solve.py

```
# Utilizando yield programa un iterador para resolver problemas
# mediante la estrategia de fuerza bruta donde el dominio
# de cada posicion tiene solo unos valores concretos.
#
# En este ejercicio se generan matriculas de coche 
# (4 numeros seguidos de 3 letras) combinando DOS iteradores:
#   - My_Iterator genera las combinaciones de numeros
#   - otro My_Iterator genera las combinaciones de letras
# Plate_Iterator combina ambos con yield.

class My_Iterator:

    def __init__(self, num_positions, value_lists):
        # Store configuration
        self.num_positions = num_positions
        self.value_lists = value_lists

    def next(self):

        # Implementar usando yield

        # Debe producir cada combinacion como una lista
        # en el orden de bucles anidados (la ultima posicion
        # varia mas rapido)
        pass

class Plate_Iterator:

    def __init__(self, num_digits, digit_values, num_letters, letter_values):
        # Construir dos My_Iterator: uno para numeros y otro para letras
        pass

    def next(self):

        # Implementar usando yield combinando los dos iteradores:
        # para cada combinacion de numeros, recorrer todas las
        # combinaciones de letras y emitir la matricula "NNNNLLL"
        pass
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