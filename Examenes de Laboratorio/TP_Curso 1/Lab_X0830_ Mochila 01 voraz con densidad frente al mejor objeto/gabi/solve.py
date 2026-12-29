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
