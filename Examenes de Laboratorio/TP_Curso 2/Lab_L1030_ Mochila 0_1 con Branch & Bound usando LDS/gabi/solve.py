from node import *

def solve_branch_and_bound_LDS(capacity, items, record_visiting_order = False):
    """
    Mochila 0/1 con Branch & Bound y Limited Discrepancy Search (LDS).

    Completa esta función para que, dada la capacidad de la mochila y la
    lista de ítems, explore el árbol de decisiones (tomar / no tomar cada
    ítem) y devuelva la mejor selección, siguiendo las reglas de
    exploración indicadas en la sección "Tarea del alumno" del README.md.

    :param capacity: entero con la capacidad de la mochila.
    :param items: lista de Item(index, value, weight) (namedtuple definida en
        node.py), en el orden de la entrada; items[k].index vale k + 1.
    :param record_visiting_order: si es True, se debe registrar el 'index' de
        cada nodo extraído de la lista de nodos vivos (main.py siempre lo
        llama con True).
    :return: tupla (best_value, taken, visiting_order):
        - best_value: valor total de la mejor selección encontrada.
        - taken: lista de índices 1-based de los ítems seleccionados.
        - visiting_order: lista con el 'index' de cada nodo visitado, en
          orden de visita (lista vacía si no se registra).

    Restricciones:
        - Usa la clase Node de node.py y su método estimate(items) como
          bound; node.py se proporciona completo y no debe modificarse.
        - Usa una lista de Python ('alive') para los nodos vivos.
        - No uses networkx, itertools, yield from, collections.deque ni heapq.
        - No leas de la entrada ni imprimas: main.py lee los datos, construye
          la lista de ítems y muestra el resultado.
    """

    best_value = 0
    taken = []
    visiting_order = []

    # Completar aquí la implementación.

    return best_value, taken, visiting_order
