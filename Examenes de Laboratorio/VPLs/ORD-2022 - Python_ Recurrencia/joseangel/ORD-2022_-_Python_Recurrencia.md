# ORD-2022 - Python: Recurrencia

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") my\_tests.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") test\_utils.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=168959))  
 **Tipo de trabajo**:  Individual  

Programa mediante la técnica de memoization la siguiente ecuación de recurrencia:

![](img/2_image.png)

**No es válido utilizar ningún soporte automático de Python para memoization.**

## Ficheros requeridos

#### python main.py

```
from solve    import *
from my_tests import *

# Check my tests
tests = My_Tests()
tests.test_from_data_to_item()
tests.test_1()
# ..                 # Add more tests as you consider convenient

first_line = input().split()
from_value = int(first_line[0])
to_value   = int(first_line[1])
step       = int(first_line[2])

for i in range(from_value, to_value+1, step):
    print(solve(i,to_value), end=' ')
print('')
```

#### Cargando

#### python solve.py

```
# Resuelve aqui el ejercicio

def solve(p, q):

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
        content = """3 4 1
                  """
        p, q, _ = from_data_to_items(content)
        self.assertEqual(3, p)
        self.assertEqual(4, q)
        return

    def test_1(self):
        content = """3 3 1
                  """
        p, q, _ = from_data_to_items(content)
        result  = solve(p, q)

        self.assertEqual(1, result)
        return
```

#### Cargando

#### python test\_utils.py

```
# Routine used in my_tests.py to read input-data from a string!
def from_data_to_items(input_data):
    lines = input_data.split('\n')

    first_line = lines[0].split()
    from_value = int(first_line[0])
    to_value   = int(first_line[1])
    step       = int(first_line[2])

    return from_value, to_value, step
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)