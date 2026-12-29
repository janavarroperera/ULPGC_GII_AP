# Esqueleto del alumno:
#
# capacity: capacidad entera de la mochila (C >= 1).
# input_list: lista con N cadenas, una por objeto y en orden de entrada, con
#             el formato "valor peso" o "valor peso *". El '*' indica que el
#             objeto es OBLIGATORIO. La conversion se hace dentro de solve().
#
# Debe devolver (solution, total_value):
# - solution: indices seleccionados (desde 1) en orden ascendente,
#   incluidos los obligatorios.
# - total_value: suma de los valores de los objetos seleccionados.
#
# Si los objetos obligatorios no caben juntos en la mochila, devuelve
# (None, None).
#
# Estrategia: voraz por densidad (valor/peso), segun el enunciado.
# No leas ni imprimas: main.py gestiona la entrada y la salida.

from fractions import Fraction

def solve(capacity, input_list):
    total_value = 0
    solution = []

    # Resuelve aqui tu ejercicio
    # ...

    return solution, total_value
