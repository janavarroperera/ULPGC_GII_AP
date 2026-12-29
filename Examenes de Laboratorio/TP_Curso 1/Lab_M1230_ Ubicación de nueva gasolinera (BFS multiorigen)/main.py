from utils import open_test_file, close_test_file, get_line
from minigraph import Graph
from solve import solve_nueva_gasolinera



test_file = None
input_source = open_test_file(test_file)
try:
    n, m, k = map(int, get_line(input_source).split())
    gasolineras = list(map(int, get_line(input_source).split()))
    grafo = Graph()
    for v in range(1, n + 1):
        grafo.add_node(v)
    for _ in range(m):
        u, v = map(int, get_line(input_source).split())
        grafo.add_edge(u, v)
    punto, distancia = solve_nueva_gasolinera(grafo, gasolineras)
    print(f"Punto={punto}, Distancia={distancia}")
finally:
    close_test_file(test_file, input_source)
