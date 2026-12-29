from simple_queue import Queue


def solve_nueva_gasolinera(grafo, gasolineras):
    """
    Completa un BFS multiorigen y la elección del candidato.

    `grafo` es un `Graph` no dirigido de minigraph.py con vértices de 1 a N.
    Usa `grafo.number_of_nodes()` y recorre directamente los vecinos
    mediante `grafo.neighbors(u)` durante el BFS.
    `gasolineras` contiene los identificadores de las gasolineras existentes.

    Devuelve la tupla `(punto, distancia)`, donde punto es el vértice elegido
    y distancia es su distancia mínima a una gasolinera existente.

    Consideraciones:
    - En caso de empate, elige el menor identificador.
    - Solo pueden elegirse vértices sin gasolinera y alcanzables.
    - Se garantiza que hay al menos uno. No modifiques los parámetros.
    - main.py construye el grafo y gestiona la entrada/salida.
    """
    pass
