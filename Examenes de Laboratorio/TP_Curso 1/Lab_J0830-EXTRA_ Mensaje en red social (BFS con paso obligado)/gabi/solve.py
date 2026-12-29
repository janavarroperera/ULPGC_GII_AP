from simple_queue import Queue


def solve_friends_via(net, src, via, dst):
    """
    Calcula el camino mínimo (en número de saltos) desde 'src' hasta 'dst'
    que pasa obligatoriamente por el usuario intermedio 'via'.

    Parámetros
    ----------
    net : Graph (MiniGraph)
        Grafo no dirigido con usuarios como nodos y amistades como aristas.
    src, via, dst : str
        Usuarios origen, intermedio y destino (distintos entre sí).

    Devuelve
    --------
    (int, list[str])  si existe: (número de saltos, camino src -> ... -> dst)
    (None, None)      si no existe un camino que pase por 'via'.

    Si hay varios caminos mínimos, se devuelve el indicado en el enunciado
    (desempate alfabético). Usa BFS con la cola de simple_queue.py.
    No leas ni imprimas: main.py gestiona la entrada y la salida.
    """

    # Implementar aqui
    return None, None
