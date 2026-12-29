from typing import List
import minigraph as nx
from simple_stack import Stack

def solve_topo_sort_dfs(G: nx.DiGraph):
    """
    Calcular un orden topológico válido de los nodos del grafo dirigido
    mediante DFS iterativo (sin recursión) con detección de ciclos.
    
    Retorna:
      order: List[str] (lista vacía si se detecta ciclo)
    """

    order = []

    # Retorno por defecto: lista vacía si hay ciclo
    return order
