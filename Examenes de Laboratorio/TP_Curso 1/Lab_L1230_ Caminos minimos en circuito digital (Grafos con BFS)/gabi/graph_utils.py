import minigraph as nx


def build_graph(edges_list):
    """
    Construye un grafo dirigido a partir de una lista de pares (u, v).
    Cada par representa una arista u -> v.
    """
    graph = nx.DiGraph()
    for u, v in edges_list:
        graph.add_edge(u, v)
    return graph
