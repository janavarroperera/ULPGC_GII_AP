from simple_queue import Queue

def solve_friends_on_social_network(net, src, dst):
    """
    BFS en grafo no dirigido para calcular:
      - la distancia mínima (en aristas) entre 'src' y 'dst'
      - y un camino mínimo (cualquiera de los posibles).

    Parámetros
    ----------
    net : Graph (MiniGraph)
        Grafo no dirigido con usuarios como nodos y amistades como aristas.
    src, dst : str
        Nombres de origen y destino.

    Devuelve
    --------
    (int | None, list[str] | None)
        (número de saltos, camino). Si no existe camino: (None, None).
        Si existen varios caminos mínimos, se aceptará cualquiera de ellos.
    """
    
    # Si existe camino: (número de saltos, camino)
    # Si no existe camino: (None, None).
    return None, None
