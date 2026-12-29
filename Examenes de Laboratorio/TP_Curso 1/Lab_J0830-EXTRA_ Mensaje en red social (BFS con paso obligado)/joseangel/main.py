from utils import open_test_file, close_test_file, get_line
from minigraph import Graph
from solve import solve_friends_via

TEST_FILE = None  # Cambiar a "test1.txt" para pruebas locales

inp = open_test_file(TEST_FILE)
try:
    # U F: número de usuarios y de amistades.
    _, F = map(int, get_line(inp).split())
    # Nombres de los U usuarios (incluidos los que no tienen amigos).
    users = get_line(inp).split()
    # F amistades no dirigidas.
    edges = [tuple(get_line(inp).split()) for _ in range(F)]
    # Última línea: origen, intermedio y destino.
    src, via, dst = get_line(inp).split()

    # Construir el grafo no dirigido con MiniGraph.
    net = Graph()
    for u in users:
        net.add_node(u)
    for a, b in edges:
        net.add_edge(a, b)

    dist, path = solve_friends_via(net, src, via, dst)

    # Salida: distancia (o inf) y, si existe, el camino.
    steps = dist if dist is not None else "inf"
    print(f"distancia_social({src}, {via}, {dst}) = {steps} saltos")
    if dist is not None:
        print("camino: " + " -> ".join(path))
finally:
    close_test_file(TEST_FILE, inp)
