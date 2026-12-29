# Lab_M1030: Amigos en red social (distancia social con BFS)

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") simple\_queue.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") simple\_stack.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") utils.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") minigraph.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=343104))  
 **Tipo de trabajo**:  Individual  

**Enunciado**

En una red social, cada usuario tiene una lista de amigos. Queremos saber si **existe una relación de amistad** (camino) entre dos usuarios concretos (p. ej., entre “Ana” y “Luis”) y calcular la **distancia mínima** en **número de saltos** (aristas recorridas) entre ellos. Una aplicación real de esto es el cálculo de **grados de separación** en redes sociales.

**Objetivo**

* Representar la red social como un **grafo no dirigido**.
* Usar **BFS** para obtener la **distancia mínima** en número de **saltos** (número de aristas).
* Determinar si **no existe** camino entre origen y destino (o, lo que es lo mismo, la distancia es inf).

**Formato de entrada/salida**

**Entrada**

U F

name1 name2 ... nameU

a1 b1

a2 b2

...

aF bF

SRC DST

donde:

* U: número de usuarios.
* F: número de líneas de amistad que se proporcionan a continuación de los nombres.
* Lista de U nombres (sin espacios) en una sola línea.
* F líneas con amistades "ai bi" con cada pareja representada como una arista no dirigida, es decir, "ai bi" y "bi ai" describen la misma amistad.
* Última línea: SRC DST (usuarios origen y destino).

**NOTA**: Se permiten repeticiones, que cuentan como líneas de entrada, pero no añaden amistades distintas al grafo.

**Salida**

Si existe camino (existe relación de amistad), se debe mostrar una primera línea con los **grados de separación** entre los usuarios, es decir, la **distancia mínima en número de saltos** (aristas recorridas). Además, se debe imprimir en una segunda línea con "un camino mínimo".

distancia\_social(SRC, DST) = K saltos

camino: u0 -> u1 -> ... -> uK

donde u0 = SRC, uK = DST y K es el número de aristas (o num\_nodos-1) del camino mínimo.

Si **existen varios caminos mínimos**, se aceptará cualquiera de ellos.

Si **no existe camino** (no existe relación de amistad), la distancia será infinita y se imprimirá únicamente esta línea:

distancia\_social(SRC, DST) = inf saltos

**NOTAS**:

* Tener en cuenta que el número de saltos no es el número de usuarios intermedios: dos amigos directos están a un salto y no tienen usuarios intermedios.
* Si alguno de los usuarios consultados no pertenece al grafo, se considera que no existe camino y se muestra inf.

**Ejemplo de caso de prueba**

**Entrada del ejemplo**

4 3

Ana Bea Carlos Luis

Ana Bea

Bea Carlos

Carlos Luis

Ana Luis

**NOTA:** Tener en cuenta que la última línea, "`Ana Luis`", indica los usuarios de origen (`SRC`) y destino (`DST`) de la consulta (no es una arista por lo que no añade una amistad al grafo).

**Salida esperada**

distancia\_social(Ana, Luis) = 3 saltos

camino: Ana -> Bea -> Carlos -> Luis

**![distancia_social](img/2_c04.png)**

**Tarea del alumno**

Implementar la siguiente función en solve.py:

def solve\_friends\_on\_social\_network(net, src, dst):

    """

    Parámetros:

      - net: grafo no dirigido con usuarios como nodos y amistades como aristas

      - src, dst: nombres de origen y destino

 

    Devuelve:

      - (distancia\_minima: int, camino: list[str]) si existe camino

      - (0, [src]) si src == dst y el usuario pertenece al grafo

      - (None, None) si no existe camino o algún usuario no pertenece al grafo

    """

Sigue estas recomendaciones al hacerlo:

* Usa **BFS** con la cola FIFO implementada en simple\_queue.py.
* Considera que pueden existir usuarios **aislados** (sin amistades) y usuarios en **componentes distintas** (sin un camino entre ellos).

**Consideraciones**

* El fichero main.py es el encargado de leer los datos de entrada y construir el grafo no dirigido usando minigraph.py (incluyendo los usuarios aislados).
* Entonces llama a solve\_friends\_on\_social\_network de solve.py y **formatea** la salida adecuadamente: convierte la distancia None en el texto inf y solo imprime el camino cuando existe.
* La función de solve.py debe devolver el resultado, sin leer la entrada ni imprimir la salida.

## Ficheros requeridos

#### python main.py

```
from utils import open_test_file, close_test_file, get_line
from minigraph import Graph
from solve import *

TEST_FILE = None  # Cambiar a "test1.txt" para pruebas locales

inp = open_test_file(TEST_FILE)

# U F
_, F = map(int, get_line(inp).split())

# nombres (U)
users = get_line(inp).split()

# amistades (F líneas)
edges = [tuple(get_line(inp).split()) for _ in range(F)]

# SRC DST
src, dst = get_line(inp).split()

# Construir grafo no dirigido con MiniGraph
net = Graph()
for u in users:
    net.add_node(u)
for a, b in edges:
    net.add_edge(a, b)

dist, path = solve_friends_on_social_network(net, src, dst)
# Salida estandarizada:
# distancia_social(SRC, DST) = K saltos | inf si no hay camino
steps = dist if dist is not None else "inf"
print(f"distancia_social({src}, {dst}) = {steps} saltos")

# Si hay camino, imprimir también el camino (mínimo en número de saltos)
if dist is not None and path:
    print("camino: " + " -> ".join(path))

close_test_file(TEST_FILE, inp)
```

#### Cargando

#### python solve.py

```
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

[VPL](http://vpl.dis.ulpgc.es/)