from utils import open_test_file, close_test_file, get_line
from graph_utils import build_graph
from solve import *

TEST_FILE = None


def read_edges(input_source, num_edges):
    edges = []
    for _ in range(num_edges):
        line = get_line(input_source)
        parts = line.split()
        edges.append((parts[0], parts[1]))
    return edges


def format_path(path):
    return " -> ".join(path)


input_source = open_test_file(TEST_FILE)

first_line = get_line(input_source)
num_edges = int(first_line)
edges = read_edges(input_source, num_edges)

graph = build_graph(edges)
paths = solve_shortest_paths(graph)

# La función devuelve un camino por entrada. Se muestran ordenados
# por el nombre del nodo INk para obtener una salida reproducible.
paths = sorted(paths, key=lambda path: path[0] if path else "")

for path in paths:
    print(f"{path[0]}: {format_path(path)}")

close_test_file(TEST_FILE, input_source)
