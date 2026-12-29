from typing import List, Set
import minigraph as nx


def build_graph(lines: List[str]):
    """
    Parsea las líneas y construye el grafo dirigido (MiniGraph) SIN pesos.

    Entrada:
    - 1ª línea: "V E" (V: número de vértices; no se usa,
      los vértices se deducen de las aristas),
    - E líneas: aristas "u v" para u->v.

    Devuelve:
    - G (minigraph.DiGraph) con nodos y aristas.
    """
    it = iter(lines)
    _, E = map(int, next(it).split())
    edges = []
    nodes_all: Set[str] = set()
    for _ in range(E):
        parts = next(it).split()
        u, v = parts[0], parts[1]
        edges.append((u, v))
        nodes_all.add(u)
        nodes_all.add(v)

    # Construir grafo dirigido con MiniGraph
    G = nx.DiGraph()
    for n in nodes_all:
        G.add_node(n)
    for u, v in edges:
        G.add_edge(u, v)
    return G
