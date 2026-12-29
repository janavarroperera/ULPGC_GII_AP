# Lab_J0830-EXTRA: Mensaje en red social (BFS con paso obligado)

**Ficheros requeridos**: ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") main.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") solve.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") minigraph.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") simple\_queue.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") simple\_stack.py, ![python](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/python.svg "python") utils.py ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=343107))  
 **Número máximo de ficheros**: 7  
 **Tipo de trabajo**:  Individual  

## 

## Enunciado

En una red social, cada usuario tiene una lista de amigos. Se quiere hacer llegar un mensaje desde un usuario **origen** hasta un usuario **destino**, pero el mensaje debe pasar obligatoriamente por un usuario **intermedio** (por ejemplo, un moderador que tiene que revisarlo).

Además, el mensaje solo puede transmitirse entre **amigos directos**:

1. **Cada envío va de un usuario a un amigo suyo.** Si `Ana` tiene el mensaje, solo puede pasarlo a alguien con quien tenga una amistad declarada en la entrada (una línea "`a b`"). No puede enviarlo directamente a cualquier usuario de la red.
2. **No hay atajos.** Si `Ana` y `Luis` no son amigos, el mensaje tiene que pasar por otros usuarios de forma que cada dos usuarios consecutivos de la cadena sean amigos: por ejemplo, `Ana -> Bea -> Luis` es válido porque `Ana` es amiga de `Bea` y `Bea` es amiga de `Luis`.

Se pide calcular la **distancia mínima** en **número de saltos** (amistades recorridas) de esa ruta y mostrar **el camino** que sigue el mensaje.

## Objetivo

* Representar la red social como un **grafo no dirigido**.
* Usar **BFS** para obtener el camino mínimo del **origen** al **intermedio** y el del **intermedio** al **destino**.
* Componer ambos tramos en un único camino `SRC -> ... -> VIA -> ... -> DST`.
* Determinar si **no existe** ruta posible (distancia `inf`).

## Formato de entrada

```
U F
name1 name2 ... nameU
a1 b1
a2 b2
...
aF bF
SRC VIA DST
```

donde:

* `U`: número de usuarios y `F`: número de amistades.
* Lista de `U` nombres (sin espacios) en una sola línea.
* `F` líneas con amistades "`ai bi`" no dirigidas, es decir, "`ai bi`" y "`bi ai`" describen la misma amistad.
* Última línea: `SRC VIA DST` (usuarios **origen**, **intermedio** y **destino**).

> **NOTA:** En este ejercicio se garantiza que `SRC`, `VIA` y `DST` son **tres usuarios distintos** de la red y que, cuando existe la ruta, el camino obtenido **no repite ningún usuario**. Sin embargo, tener en cuenta que si puede haber usuarios en **componentes distintas** (sin camino entre ellos).

## Formato de salida

Si existe la ruta, se imprimen dos líneas:

```
distancia_social(SRC, VIA, DST) = K saltos
camino: u0 -> u1 -> ... -> uK
```

donde `u0 = SRC`, `uK = DST`, `VIA` aparece en el camino y `K` es el número de saltos.

Si **no existe** la ruta (el intermedio no es alcanzable desde el origen o el destino no es alcanzable desde el intermedio), se imprime únicamente:

```
distancia_social(SRC, VIA, DST) = inf saltos
```

**Desempate:** la ruta se compone de un camino mínimo `SRC -> VIA` seguido de un camino mínimo `VIA -> DST`. Si en un tramo hay varios caminos mínimos, se elige el **alfabéticamente menor**, comparando las secuencias de usuarios posición a posición (es el que se obtiene si en cada usuario sus amigos se exploran en **orden alfabético**).

## Ejemplo de caso de prueba

**Entrada:**

```
5 5
Ana Bea Carlos Diana Luis
Ana Bea
Bea Luis
Ana Carlos
Carlos Diana
Diana Luis
Ana Carlos Luis
```

**Salida esperada:**

```
distancia_social(Ana, Carlos, Luis) = 3 saltos
camino: Ana -> Carlos -> Diana -> Luis
```

El camino directo más corto de `Ana` a `Luis` es `Ana -> Bea -> Luis` (2 saltos), pero no pasa por `Carlos`. La ruta pedida combina `Ana -> Carlos` (1 salto) con `Carlos -> Diana -> Luis` (2 saltos) dando como resultado un camino total de 3 saltos.

![c01_ej](img/2_c01_ej.png)

## Tarea del alumno

Implementar la siguiente función en `solve.py`:

```
def solve_friends_via(net, src, via, dst):
    """
    Parámetros:
      - net: grafo no dirigido con usuarios como nodos y amistades como aristas
      - src, via, dst: nombres de origen, intermedio y destino

    Devuelve:
      - (distancia_minima: int, camino: list[str]) si existe la ruta
      - (None, None) si no existe
    """
```

**Consideraciones:**

* `main.py` lee la entrada, construye el grafo no dirigido con `minigraph.py` (incluidos los usuarios sin amigos), llama a `solve_friends_via` y formatea la salida convirtiendo `None` en `inf` cuando sea el caso para solo imprimir el camino cuando existe.
* La función de `solve.py` debe devolver el resultado, sin leer la entrada ni imprimir la salida.
* Usa **BFS** con la cola FIFO implementada en `simple_queue.py`.

---

### Estrategia requerida

1. Implementar un **BFS** desde un usuario origen que:
   * explore los amigos de cada usuario en **orden alfabético**
   * para cada usuario descubierto, guarde su **predecesor** (usuario desde el que se llegó a él)
   * termine cuando el **destino** salga de la cola (o, de forma equivalente, cuando se descubra)
   * **reconstruya el camino** siguiendo los predecesores desde el destino hasta el origen e invirtiendo la lista resultante
2. Aplicarlo al tramo `SRC -> VIA`; si no hay camino, devolver `(None, None)`.
3. Aplicarlo al tramo `VIA -> DST`; si no hay camino, devolver `(None, None)`.
4. Unir los dos caminos **sin repetir** `VIA` y devolver `(saltos, camino)`, con `saltos = len(camino) - 1`.

### Pistas y consideraciones

* El camino mínimo directo `SRC -> DST` **no sirve** si no pasa por `VIA`, aunque sea más corto.
* `VIA` es el final del primer tramo y el inicio del segundo: al unirlos debe aparecer **una sola vez**.
* Que `SRC` y `DST` estén conectados **no garantiza** que exista la ruta: `VIA` puede estar en otra componente de la red.

## Ficheros requeridos

#### python main.py

```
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
```

#### Cargando

#### python solve.py

```
from simple_queue import Queue

def solve_friends_via(net, src, via, dst):
    """
    Calcula el camino mínimo (en número de saltos) desde 'src' hasta 'dst'
    que pasa obligatoriamente por el usuario intermedio 'via'.

    Parámetros
    ----------
    net : Graph (MiniGraph)
        Grafo no dirigido con usuarios como nodos y amistades como aristas.
    src, via, dst : str
        Usuarios origen, intermedio y destino (distintos entre sí).

    Devuelve
    --------
    (int, list[str])  si existe: (número de saltos, camino src -> ... -> dst)
    (None, None)      si no existe un camino que pase por 'via'.

    Si hay varios caminos mínimos, se devuelve el indicado en el enunciado
    (desempate alfabético). Usa BFS con la cola de simple_queue.py.
    No leas ni imprimas: main.py gestiona la entrada y la salida.
    """

    # Implementar aqui
    return None, None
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