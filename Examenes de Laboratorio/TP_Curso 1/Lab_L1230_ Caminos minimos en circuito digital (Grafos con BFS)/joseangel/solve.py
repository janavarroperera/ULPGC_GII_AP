from simple_queue import Queue


def solve_shortest_paths(graph):
    """
    Para cada nodo de entrada INk, encuentra el camino más corto hasta
    alguna salida OUTj usando BFS.

    Se garantiza que toda entrada alcanza al menos una salida.

    Si existen varios caminos mínimos de la misma longitud, se debe
    obtener un resultado determinista explorando los sucesores en orden
    alfabético.

    Parámetros:
        graph: grafo dirigido ya construido.

    Retorna:
        list[list[str]]: un camino mínimo por cada entrada,
        ordenados por el nombre de la entrada.

    Ejemplo:
        [
            ['IN1', 'XOR1', 'OUT2'],
            ['IN2', 'AND1', 'OR1', 'OUT1']
        ]

    No debe leer de la entrada estándar ni imprimir resultados.
    """

    # Implementar mediante BFS.
    pass
