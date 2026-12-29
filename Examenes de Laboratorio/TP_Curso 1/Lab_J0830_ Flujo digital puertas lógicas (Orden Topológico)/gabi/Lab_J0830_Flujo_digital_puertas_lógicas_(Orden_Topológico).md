# Lab_J0830: Flujo digital puertas lógicas (Orden Topológico)

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") minigraph.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") simple\_queue.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") simple\_stack.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") utils.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") graph\_utils.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=343106))  
 **Tipo de trabajo**:  Individual  

**Contexto**

Se pide modelar el flujo de la señal de un circuito digital como un **grafo dirigido**: los **nodos** representan puertas lógicas y las **aristas dirigidas** representan la dirección de propagación de la señal. Para hacerlo es necesario determinar un **orden topológico** de los nodos que “respete todas las dependencias”.

Un **orden topológico** es una enumeración de los nodos tal que, para toda arista dirigida **U** → **V** (dependencia), el nodo **U** aparece antes que **V** en la lista.

Por tanto, “respetar todas las dependencias” significa cumplir todas esas relaciones “antes-después” que impone el grafo: si **V** necesita la salida de **U**, entonces **U** debe ir antes que **V**.

**Objetivo**

* Calcular **un orden topológico válido** de los nodos del **grafo dirigido** mediante **DFS iterativo** (sin recursión).
* Detectar si el grafo contiene un **ciclo** (no es un **DAG**) y, en ese caso, indicar que **no existe orden válido**.

**Formato de entrada**

<E>          # número de aristas dirigidas

<U1> <V1>    # arista U1 -> V1

...

<UE> <VE>

donde:

* Los identificadores de nodos son cadenas de texto sin espacios (por ejemplo: A, AND1, OUT).
* En la entrada de datos no es necesario declarar los nodos por separado, ya que se infieren de las aristas. Para permitir esto, se garantiza que todos los nodos participan en al menos una arista; no hay nodos aislados.

**Formato de salida**

* Si el grafo contiene un **ciclo**, no existe un orden válido y la salida debe ser exactamente: CYCLE.
* Si el grafo es un **DAG** (sin ciclos), la salida debe ser una sola línea con la lista de los nodos en un **orden topológico válido** (separados por coma), por ejemplo: A, B, C, OUT.

**Ejemplo de caso de prueba**

**Entrada:**

6

IN1 AND1

IN2 AND1

AND1 OR1

IN3 OR1

OR1 NOT1

NOT1 OUT

**Salida esperada (una posible):**

IN1, IN2, AND1, IN3, OR1, NOT1, OUT

**![orden_topologico](img/2_c03.png)**

**Tarea del alumno**

Implementar la siguiente función del fichero solve.py que calcule un **orden topológico mediante DFS con detección de ciclos**:

def solve\_topo\_sort\_dfs(G: nx.DiGraph):

    """

    Calcula un orden topológico mediante DFS con detección de ciclos.

    Retorna: List[str] (lista con los nodos en orden topológico o vacía si se detecta ciclo)

    """

La función debe:

* Retornar la lista de nodos en orden topológico válido, o [] si existe un ciclo.
* No imprimir ni leer de la entrada estándar ya que eso lo gestiona main.py.

**Archivos principales:**

* main.py: Lee la entrada estándar, construye el grafo y llama a la función a implementar en solve.py para que, a partir de lo retornado, genere la salida final formateada adecuadamente. Finalmente, esta salida se compara con los casos de prueba para verificar si es correcta.
* graph\_utils.py: Contiene utilidades para construir grafos a partir de una lista de aristas, en este caso, solo la función build\_graph().
* minigraph.py: Utilidad de implementación propia y mínima (equivalente a NetworkX) de MiniGraph para el grafo dirigido DiGraph usado en el ejercicio.

**Lógica de entrada/salida:**

La lógica incluida en el archivo main.py:

* Lee E (número de aristas) y las siguientes E líneas con pares U V desde la entrada estándar.
* Construye el grafo G con build\_graph() de graph\_utils.py.
* Llama a order = solve\_topo\_sort\_dfs(G) de solve.py.
* Valida el resultado con is\_valid\_topo\_order(G, order) y, **si es válido**, calcula e imprime el orden canónico con canonical\_topo\_order(G). **Si no es válido**, imprime CYCLE.

![](TP1.3%20-%20Orden%20topologico%20de%20puertas%20logicas%20(Grafos%20con%20DFS).fld/image001.png)

**Pistas y consideraciones**

* En un orden topológico puede haber múltiples respuestas válidas y los casos de prueba aceptan todas las alternativas válidas.
* En el recorrido del grafo, se recomienda recorrer los nodos y sus sucesores siempre en el mismo orden (por ejemplo, descendente) para así obtener siempre el mismo resultado.
* No es necesario almacenar el ciclo encontrado; basta con detectar su existencia y devolver [].

## Ficheros requeridos

#### python main.py

```
from typing import List, Tuple
import heapq
from utils import open_test_file, close_test_file, get_line, get_n_lines
from graph_utils import build_graph
from solve import *

def parse_edges_from_input(input_source) -> List[Tuple[str, str]]:
    """
    Lee E y las siguientes E líneas ("U V") desde input_source y devuelve
    la lista de aristas [(U, V), ...]. Asume entrada válida (tests controlados).
    """

    # Leer primera línea (E)
    first = get_line(input_source).strip()
    E = int(first)
    # Leer exactamente E líneas
    edge_lines = get_n_lines(input_source, E)
    edges: List[Tuple[str, str]] = []
    for ln in edge_lines:
        u, v = ln.split()
        edges.append((u, v))
    return edges

# Verifica si order es un orden topológico válido
# del grafo dirigido G.
def is_valid_topo_order(G, order: List[str]) -> bool:
    nodes = list(G.nodes())
    if len(order) != len(nodes):
        return False
    if set(order) != set(nodes):
        return False
    pos = {u: i for i, u in enumerate(order)}
    for u in nodes:
        for v in G.successors(u):
            if pos[u] >= pos[v]:
                return False
    return True

# Calcula un orden topológico canónico
# (lexicográficamente mínimo) del grafo dirigido G.
def canonical_topo_order(G):
    nodes = sorted(G.nodes())
    indeg = {u: G.in_degree(u) for u in nodes}
    adj = {u: sorted(G.successors(u)) for u in nodes}
    h: List[str] = []
    for u in nodes:
        if indeg[u] == 0:
            heapq.heappush(h, u)
    order: List[str] = []
    while h:
        u = heapq.heappop(h)
        order.append(u)
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                heapq.heappush(h, v)
    if len(order) != len(nodes):
        return [], False
    return order, True

# Para redirigir entrada en local, asigna un nombre de fichero.
test_file = None  # p.ej.: "test1.txt"
#test_file = "test1.txt"
input_source = open_test_file(test_file)

edges = parse_edges_from_input(input_source)
G = build_graph(edges)

order = solve_topo_sort_dfs(G)

#print(order)

if is_valid_topo_order(G, order):
    canon_order, ok = canonical_topo_order(G)
    if ok:
        print(", ".join(canon_order))
    else:
        print("CYCLE")
else:
    print("CYCLE")

close_test_file(test_file, input_source)
```

#### Cargando

#### python solve.py

```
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
```

#### Cargando

#### python minigraph.py

```
# ---------------- MiniGraph (mini NetworkX Cheat Sheet)
#
# MiniGraph facilita la depuración de nuestro programa porque, en vez
# de retornar subvistas o iteradores, retorna siempre listas (que son
# más fáciles de depurar).
#
# import minigraph as nx
#
# G = nx.Graph()           	  # Crear un grafo
# G = nx.DiGraph()         	  # Crear un digrafo (grafo dirigido)
#
# G.add_node(u)            	  # Añadir un vertice al grafo
# G.add_edge(u,v)          	  # Añadir una arista al grafo
# G.add_edge(u,v,weight=w)	  # Añadir una arista con peso al grafo
#
# G.number_of_nodes()         # (int)  Número de vertices del grafo
# G.number_of_edges()      	  # (int)  Número de aristas del grafo
#
# G.nodes()	             	  # (list) Vértices del grafo
#
# G.edges()	              	  # (list) Aristas del grafo
# G.edges(data=True)       	  # (list) Aristas del grafo con su peso
#
# G.edge(u,v)                     # (tuple) Arista desde u a v (None si no existe)
# G.edge(u,v,data=True)           # (tuple) Arista desde u a v con su peso
#                                                              (None si no existe)
#
# Grafo no dirigido (Graph)
# -------------------------
# G.edges(u)               	  # (list) Aristas del vértice u
# G.edges(u, data=True)       # (list) Aristas del vértice u con su peso
#
# G.neighbors(u)			  # (list) Vértices vecinos del vértice u
# G.degree(u)	              # (int)  Número de aristas del vértice u
#
# Grafo dirigido (DiGraph)
# ------------------------ 
# G.edges(u)                  # (list) Aristas de salida desde el vértice u
# G.edges(u, data=True)       # (list) Aristas de salida vértice u con su peso
#
# G.out_edges(u)              # (list) Aristas de salida desde el vértice u
# G.out_edges(u, data=True)   # (list) Aristas de salida desde u con su peso
#
# G.in_edges(u)               # (list) Aristas de entrada hacia el vértice u
# G.in_edges(u, data=True)    # (list) Aristas de entrada hacia u con su peso
#
# G.neighbors(u)              # (list) Vértices sucesores del vértice u
# G.successors(u)             # (list) Vértices sucesores del vértice u
#
# G.predecessors(u)			  # (list) Vértices predecesores del vértice u
#
# G.in_degree(u)              # (int) Número de aristas de entrada del vértice u
# G.out_degree(u)             # (int) Número de aristas de salida del vértice u
#
# Aristas
# -------
# Cada arista 'e' que obtenemos llamando a G.edges, G.in_edges, G.out_edges
# es una tupla con estos campos:
#     e[0]                    # Origen de la arista
#     e[1]                    # Destino de la arista
#     e[2]['weight']		  # Peso de la arista
#
# ----------------------------------------------------------------------- Graph
class Graph():
    def __init__(self):
        self.graph = MiniGraph()

    def add_node(self, nodeid):
        self.graph.add_node (nodeid)

    def add_edge(self, u, v, weight=None):
        if not weight:
           self.graph.add_edge (u, v, data={}, directed=False)
        else:
           self.graph.add_edge (u, v, data={'weight':weight}, directed=False)

    def number_of_nodes(self):
        return len(self.graph.nodes())

    def number_of_edges(self):
        return len(self.graph.edges())

    def nodes(self):
        return [id for id,_ in self.graph.nodes()]

    def edge(self, u, v, data=False):
        result = None

        if not data:
           result = [(u1,v1) for u1,v1,_,d,_ in self.graph.edges() if u1==u and v1==v] + \
                  [(v1,u1) for u1,v1,_,d,_ in self.graph.edges() if u1==v and v1==u]
        else:
           result = [(u1,v1,d) for u1,v1,_,d,_ in self.graph.edges() if u1==u and v1==v] + \
                  [(v1,u1,d) for u1,v1,_,d,_ in self.graph.edges() if u1==v and v1==u]

        # In general we should have a single unique edge
        if len(result) == 0:
           return None
        elif len(result) == 1:
           return result[0]    # Return the unique edge
        else:
           return result       # Return the list with all edges

    def edges(self, u=None, data=False):
        if (not u) and (not data):
           return [(u,v) for u,v,_,_,_ in self.graph.edges()]
        elif not u and data:
           return [(u,v,d) for u,v,_,d,_ in self.graph.edges()]
        elif u and not data:
           return [(u1,v1) for u1,v1,_,d,_ in self.graph.edges() if u1==u] + \
                  [(v1,u1) for u1,v1,_,d,_ in self.graph.edges() if v1==u]
        else:
           return [(u1,v1,d) for u1,v1,_,d,_ in self.graph.edges() if u1==u] + \
                  [(v1,u1,d) for u1,v1,_,d,_ in self.graph.edges() if v1==u]

    def neighbors(self, u):
        return list(set([v1 for u1,v1,_,_,_ in self.graph.edges() if u1==u] + \
                        [u1 for u1,v1,_,_,_ in self.graph.edges() if v1==u]))

    def degree(self, u):
        return self.graph.degree(u)

# --------------------------------------------------------------------- DiGraph
class DiGraph():
    def __init__(self):
        self.graph = MiniGraph()

    def add_node(self, nodeid):
        self.graph.add_node (nodeid)

    def add_edge(self, u, v, weight=None):
        if not weight:
           self.graph.add_edge (u, v, directed=True)
        else:
           self.graph.add_edge (u, v, data={'weight':weight}, directed=True)

    def number_of_nodes(self):
        return len(self.graph.nodes())

    def number_of_edges(self):
        return len(self.graph.edges())

    def nodes(self):
        return [id for id,_ in self.graph.nodes()]

    def edge(self, u, v, data=False):
        result = None

        if not data:
           result = [(u1,v1) for u1,v1,_,d,_ in self.graph.edges() if u1==u and v1==v]
        else:
           result = [(u1,v1,d) for u1,v1,_,d,_ in self.graph.edges() if u1==u and v1==v]

        # In general we should have a single unique edge
        if len(result) == 0:
           return None
        elif len(result) == 1:
           return result[0]    # Return the unique edge
        else:
           return result       # Return the list with all edges

    def edges(self, u=None, data=False):
        if (not u) and (not data):
           return [(u,v) for u,v,_,_,_ in self.graph.edges()]
        elif not u and data:
           return [(u,v,d) for u,v,_,d,_ in self.graph.edges()]
        elif u and not data:
           return [(u1,v1) for u1,v1,_,d,_ in self.graph.edges() if u1==u]
        else:
           return [(u1,v1,d) for u1,v1,_,d,_ in self.graph.edges() if u1==u]

    def in_edges(self, u, data=False):
        if not data:
           return [(u1,v1) for u1,v1,_,d,_ in self.graph.edges() if v1==u]
        else:
           return [(u1,v1,d) for u1,v1,_,d,_ in self.graph.edges() if v1==u]

    def out_edges(self, u, data=False):
        if not data:
           return [(u1,v1) for u1,v1,_,d,_ in self.graph.edges() if u1==u]
        else:
           return [(u1,v1,d) for u1,v1,_,d,_ in self.graph.edges() if u1==u]

    def neighbors(self, u):
        return self.successors(u)

    def successors(self, u):
        return list(set([v1 for u1,v1,_,_,_ in self.graph.edges() if u1==u]))

    def predecessors(self, v):
        return list(set([u1 for u1,v1,_,_,_ in self.graph.edges() if v1==v]))

    def in_degree(self, u):
        return self.graph.in_degree(u)

    def out_degree(self, u):
        return self.graph.out_degree(u)

    def degree(self, u):
        return self.out_degree(u)

# ----------------------------------------------------------------- MiniGraph
import warnings
from collections import namedtuple, defaultdict

class MiniGraphError(Exception): pass
class MiniGraphWarning(Warning): pass

class MiniGraph(object):

    __slots__ = ('_graph',)

    def __init__(self, nodes=None, edges=None):
        self._graph = {}
        if nodes is None: nodes = {}
        self.add_nodes(nodes)
        if edges is None: edges = {}
        self.add_edges(edges)

    def add_node(self, nodeid, data=None):
        if data is None:
            data = {}
        if nodeid in self._graph:
            self._graph[nodeid][1].update(data)
        else:
            self._graph[nodeid] = (nodeid, data, {}, {})

    def add_nodes(self, nodes):
        for node in nodes:
            try:
                node, data = node
            except TypeError:
                data = {}
            self.add_node(node, data=data)

    def remove_node(self, nodeid):
        g = self._graph
        if nodeid not in g:
            raise KeyError(nodeid)
        _prune_edges(g, nodeid)
        del g[nodeid]

    def node(self, nodeid):
        return self._graph[nodeid]

    def nodes(self):
        return [(nid, n[1]) for nid, n in self._graph.items()]

    def add_edge(self, start, end, label=None, data=None, directed=True):
        self.add_edges([(start, end, label, data, directed)])

    #@profile
    def add_edges(self, edges):
        g = self._graph
        add_edge = _add_edge

        for edge in edges:
            edgelen = len(edge)
            if edgelen == 5:
                start, end, label, data, directed = edge
            elif edgelen == 2:
                start, end = edge; label = data = None; directed = True
            elif edgelen == 4:
                start, end, label, data = edge; directed = True
            elif edgelen == 3:
                start, end, label = edge; data = None; directed = True
            else:
                raise MiniGraphError('Invalid edge: {}'.format(edge))

            if data is None: data = {}
            if start not in g: g[start] = (start, {}, {}, {})
            if end not in g: g[end] = (end, {}, {}, {})

            e = (start, end, label, data, directed)

            #add_edge(g[start][2], label, end, e)
            d = g[start][2]
            if label not in d:
                d[label] = innerdict = {}
            else:
                innerdict = d[label]
            if end not in innerdict:
                innerdict[end] = e
            else:
                if innerdict[end][4] != e[4]:
                    raise MiniGraphError(
                        'Cannot update directed and undirected edges.'
                    )
                innerdict[end][3].update(e[3])
            
            #add_edge(g[end][3], label, start, e)
            d = g[end][3]
            if label not in d:
                d[label] = innerdict = {}
            else:
                innerdict = d[label]
            if start not in innerdict:
                innerdict[start] = e
            else:
                if innerdict[start][4] != e[4]:
                    raise MiniGraphError(
                        'Cannot update directed and undirected edges.'
                    )
                innerdict[start][3].update(e[3])

            if directed is False:
                #add_edge(g[end][2], label, start, e)
                d = g[end][2]
                if label not in d:
                    d[label] = innerdict = {}
                else:
                    innerdict = d[label]
                if start not in innerdict:
                    innerdict[start] = e
                else:
                    if innerdict[start][4] != e[4]:
                        raise MiniGraphError(
                            'Cannot update directed and undirected edges.'
                        )
                    innerdict[start][3].update(e[3])

                #add_edge(g[start][3], label, end, e)
                d = g[start][3]
                if label not in d:
                    d[label] = innerdict = {}
                else:
                    innerdict = d[label]
                if end not in innerdict:
                    innerdict[end] = e
                else:
                    if innerdict[end][4] != e[4]:
                        raise MiniGraphError(
                            'Cannot update directed and undirected edges.'
                        )
                    innerdict[end][3].update(e[3])

    def remove_edge(self, start, end, label=None, directed=None):
        g = self._graph
        if start not in g: raise KeyError(start)
        edges = g[start][2]
        if label not in edges: raise KeyError(label)
        if end not in edges[label]: raise KeyError(end)
        _dir = g[start][2][label][end][4]
        if directed is not None:
            assert _dir == directed

        try:
            in_edges = g[end][3]
            del edges[label][end]
            if len(edges[label]) == 0:
                del edges[label]
            del in_edges[label][start]
            if len(in_edges[label]) == 0:
                del in_edges[label]
            # undirected links are listed twice (except simple loops)
            if not _dir and start != end:
                edges = g[end][2]
                in_edges = g[start][3]
                del edges[label][start]
                if len(edges[label]) == 0:
                    del edges[label]
                del in_edges[label][end]
                if len(in_edges[label]) == 0:
                    del in_edges[label]

        except KeyError:
            raise
            warnings.warn(
                'Unexpected KeyError while removing {} edge ({}, {}, {})'
                .format('directed' if directed else 'undirected',
                        start, end, label),
                MiniGraphWarning
            )

    def edge(self, start, end, label=None, directed=None):
        e = self._graph[start][2][label][end]
        if directed is not None:
            assert e[4] == directed
        return e

    def edges(self):
        return [e
            for nid, n in self._graph.items()
            for ed in n[2].values()
            for e in ed.values()
            # only include undirected links from the source node (whatever
            # the source node was when it was instantiated)
            if e[4] or e[0] == nid
        ]

    def order(self):
        return len(self._graph)

    def size(self):
        return len(self.edges())

    def degree(self, nodeid):
        n = self._graph[nodeid]
        return (
            sum(len(ed) for ed in n[2].values()) +
            len([
                e for ed in n[3].values() for e in ed.values()
                # only count undirected edges here if they are simple loops
                if e[4] or e[0] == e[1]
            ])
        )

    def out_degree(self, nodeid):
        n = self._graph[nodeid]
        return sum(len(ed) for ed in n[2].values())
        # return (
        #     sum(len(ed) for ed in n[2].values()) +
        #     len([e  for ed in n[3].values()
        #             for e in ed.values()
        #             if e[4] == False and e[0] != e[1]])
        # )

    def in_degree(self, nodeid):
        n = self._graph[nodeid]
        return sum(len(ed) for ed in n[3].values())
        # return (
        #     sum(len(ed) for ed in n[3].values()) +
        #     len([e  for ed in n[2].values()
        #             for e in ed.values()
        #             if e[4] == False and e[0] != e[1]])
        # )

    def subgraph(self, nodeids):
        g = self._graph
        nidset = set(nodeids)
        return MiniGraph(
            nodes=[(nid, g[nid][1]) for nid in nodeids],
            edges=[e for start in nodeids
                     for label, ed in g[start][2].items()
                     for end, e in ed.items() if end in nidset]
        )

# for a bit more speed, this can be inlined directly
def _add_edge(d, label, idx, e):
    if label not in d:
        d[label] = innerdict = {}
    else:
        innerdict = d[label]
    if idx not in innerdict:
        innerdict[idx] = e
    else:
        if innerdict[idx][4] != e[4]:
            raise MiniGraphError(
                'Cannot update directed and undirected edges.'
            )
        innerdict[idx][3].update(e[3])
```

#### Cargando

#### python simple\_queue.py

```
class Queue:
    def __init__(self):
        self.items = []

    def isEmpty(self):
        return self.items == []

    def enqueue(self, item):
        self.items.insert(0,item)

    def dequeue(self):
        return self.items.pop()

    def size(self):
        return len(self.items)
```

#### Cargando

#### python simple\_stack.py

```
class Stack:
   def __init__(self):
       self.items = []

   def isEmpty(self):
       return self.items == []

   def push(self, item):
       self.items.append(item)

   def pop(self):
       return self.items.pop()

   def peek(self):
       return self.items[len(self.items)-1]

   def size(self):
       return len(self.items)
```

#### Cargando

#### python utils.py

```
import sys

def open_test_file(test_file):
    if test_file is not None:
        input_source = open(test_file, 'r', newline='')
    else:
        input_source = sys.stdin
    return input_source

def close_test_file(test_file, input_source):
    if test_file is not None:
        input_source.close()
    return

def get_line (input_source):
    # Return a single line of text from the given input
    return input_source.readline().rstrip('\n')

def get_n_lines(input_source, n):
    # Return a list containing the next N lines of text from the given input
    input_list = []
    for j in range(n):
        input_list.append(get_line(input_source))
    return input_list
```

#### Cargando

#### python graph\_utils.py

```
from typing import List, Tuple
import minigraph as nx

def build_graph(edges: List[Tuple[str, str]]) -> nx.DiGraph:
    """
    Construye y devuelve un grafo dirigido (MiniGraph DiGraph) a partir
    de la lista de aristas (u, v).
    """
    G = nx.DiGraph()
    for u, v in edges:
        G.add_edge(u, v)
    return G
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)