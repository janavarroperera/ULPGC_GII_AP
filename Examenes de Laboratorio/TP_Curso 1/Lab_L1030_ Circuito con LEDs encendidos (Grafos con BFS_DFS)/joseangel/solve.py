# solve_vpl.py — ESQUELETO (alumno)
# Dado un grafo dirigido SIN pesos, devuelve la lista de
# LEDs encendidos, es decir, aquellos LED* que están en
# un camino Vcc -> ... -> LED -> ... -> GND
#
# Entrada:
#   V E
#   (E líneas) u v
#
# Salida:
#   LEDs encendidos: [ ... ]

from simple_queue import Queue

# NOTA PARA EL ALUMNO:
# - main.py ya construye el grafo (MiniGraph) y compone la salida.
# - Aquí debes implementar SOLO la función pedida sobre el grafo.

def solve_find_lit_leds(graph):
    """
    Ejercicio: LEDs encendidos por conectividad.

    Devuelve una lista (puede ser SIN ordenar) de los nodos LED*
    donde existe un camino Vcc -> ... -> LED y LED -> ... -> GND
    en el grafo.

    """
    return
