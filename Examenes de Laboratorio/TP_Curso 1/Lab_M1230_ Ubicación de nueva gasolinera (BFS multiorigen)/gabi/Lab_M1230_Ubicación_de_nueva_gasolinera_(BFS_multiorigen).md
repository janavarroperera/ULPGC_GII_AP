# Lab_M1230: Ubicación de nueva gasolinera (BFS multiorigen)

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") minigraph.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") simple\_queue.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") simple\_stack.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") utils.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=343105))  
 **Número máximo de ficheros**: 7  
 **Tipo de trabajo**:  Individual  

**Contexto**

Una red de **carreteras de doble sentido** conecta varias localidades. Ya existen gasolineras en algunas de ellas y se desea abrir una nueva en la **localidad peor atendida**. Cada carretera recorrida suma un **tramo** así que la distancia entre dos localidades es el **número mínimo de tramos** necesarios para ir de una a otra.

**Objetivo**

Elige el vértice (**nodo candidato**) con **distancia máxima** a su gasolinera más cercana y, si hay empate, elige el de **menor identificador**. Tener en cuenta que los vértices inalcanzables no son candidatos.

Para la *estrategia requerida* se debe realizar un único **BFS multiorigen** utilizando la cola FIFO Queue de simple\_queue.py.

**Formato de entrada**

La entrada contiene el siguiente formato:

1. "N M K": número de vértices, aristas y gasolineras, respectivamente.
2. Los K identificadores distintos de gasolineras, en **cualquier orden**.
3. M líneas "u v", una por arista **no dirigida y sin peso**.

Los vértices se numeran de 1 a N y se considera que N >= 1, M >= 0 y K >= 1.

**Consideraciones:**

* El grafo es simple (sin bucles ni aristas repetidas) pero **puede estar desconectado**.
* Se garantiza que existe **al menos un vértice sin gasolinera alcanzable desde alguna gasolinera existente**. Solo esos vértices son **candidatos**; los que ya tienen gasolinera quedan excluidos.

**Formato de salida**

Imprime exactamente "Punto=p, Distancia=d", donde p es el identificador elegido y d es la distancia a la gasolinera existente más cercana.

**Ejemplo de caso de prueba**

**Entrada:**

7 6 2

1 3

1 2

2 3

3 4

4 5

5 6

6 7

**Salida esperada:**

Punto=7, Distancia=4

Las distancias para los vértices 1 a 7 son 0, 1, 0, 1, 2, 3 y 4. Por tanto, se elige el vértice 7.

![c02_evolucion](img/2_c02_evolucion.png)

**Tarea del alumno**

Implementar la siguiente función en solve.py:

def solve\_nueva\_gasolinera(grafo, gasolineras):

donde:

* grafo es un objeto Graph (**grafo no dirigido**) de minigraph.py. Contiene todos los vértices de 1 a N (también los aislados) y las carreteras como **aristas sin peso**.
* gasolineras contiene los **identificadores** de las gasolineras existentes.

Devuelve la tupla (punto, distancia), donde punto es el **vértice elegido** y distancia es su **distancia mínima** a una gasolinera existente. En caso de empate, elige el **menor identificador**.

**NOTA:** Se garantiza al menos un **candidato alcanzable sin gasolinera**, por lo que la distancia devuelta es positiva.

**Pistas y consideraciones**

* **Maximizar la distancia mínima:** para cada localidad candidata, calcula cuántos tramos la separan de su gasolinera existente más cercana. Elige aquella para la que esta distancia sea mayor; no se usa la distancia a la gasolinera más lejana.
* **No optimizar la red tras la apertura:** la elección se basa únicamente en las distancias a las gasolineras *ya existentes*. No hay que añadir primero una gasolinera y buscar después la ubicación que minimice la distancia máxima de todas las localidades a la red resultante: ese sería otro problema.
* **Excluir los inalcanzables:** si desde ninguna gasolinera existente se puede llegar a una localidad, no tiene distancia mínima calculable en este problema y no es candidata. No interpretes su falta de distancia como una distancia infinita que deba ganar.
* **Resolver los empates por identificador:** si varias candidatas tienen la misma distancia máxima, elige la de menor número. El orden en que aparecen las gasolineras o las carreteras puede cambiar el recorrido del BFS, pero no debe cambiar el resultado.

## Ficheros requeridos

#### python main.py

```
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
```

#### Cargando

#### python solve.py

```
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

[VPL](http://vpl.dis.ulpgc.es/)