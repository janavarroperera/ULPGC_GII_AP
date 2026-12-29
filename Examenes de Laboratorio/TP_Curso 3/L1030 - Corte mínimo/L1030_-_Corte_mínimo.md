# L1030 - Corte mínimo

**Límite de entrega**: lunes, 14 de diciembre de 2026, 12:10  
 **Ficheros requeridos**: ![minizinc](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/minizinc.svg "minizinc") pipes.mzn ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=348610))  
 **Tipo de trabajo**:  Individual  

## Corte mínimo de una red

Una red de distribución tiene `num_nodes` nodos (numerados de 1 a `num_nodes`) unidos por `num_edges` tuberías dirigidas, cada una con una capacidad. Hay un nodo `source` (fuente, *s*) y un nodo `sink` (depósito, *t*).

Para aislar el depósito *t* de la fuente *s* hay que repartir los nodos en dos conjuntos: **A**, que contiene a *s*, y **B**, que contiene a *t*. Se cortan todas las tuberías que van **de A a B**; las que van de B a A no cuentan.

**Objetivo:** minimizar la capacidad total cortada. Si hay varios cortes con la misma capacidad, elegir el que tenga **menos nodos en A**.

### Datos de entrada

| Parámetro | Significado |
| --- | --- |
| `num_nodes` | número de nodos |
| `num_edges` | número de tuberías |
| `source` | nodo *s* (fuente) |
| `sink` | nodo *t* (depósito) |
| `edges[1..num_edges,1..2]` | origen y destino de cada tubería: `edges[e,1]` → `edges[e,2]` |
| `capacity[1..num_edges]` | capacidad de cada tubería |

### Salida

El programa debe imprimir dos líneas: la capacidad del corte y los nodos de A en orden creciente.

```
Nodos de A: [1, 4, ...]  
Capacidad del corte: X
```

No modifique la parte de datos ni la de salida de la plantilla: complete la variable de decisión `A`, el cálculo de `cut_capacity`, las restricciones y la sentencia `solve minimize`.

### Ejemplo

```
num_nodes = 6;
num_edges = 9;
source = 1;
sink = 6;
edges = array2d(1..9, 1..2, [1,3, 1,4, 1,6, 2,1, 2,4, 2,5, 3,6, 5,1, 6,4]);
capacity = [1, 9, 4, 8, 8, 9, 4, 6, 4];
```

Salida esperada:

```
Nodos de A: [1, 4]  
Capacidad del corte: 5
```

Con *s* = 1, *t* = 6 y A = {1, 4} (B = {2, 3, 5, 6}), las tuberías son:

| Origen | Destino | Capacidad | Tipo |
| --- | --- | --- | --- |
| 1 | 3 | 1 | cortada (A→B) |
| 1 | 4 | 9 | dentro de un mismo conjunto |
| 1 | 6 | 4 | cortada (A→B) |
| 2 | 1 | 8 | B→A, no cuenta |
| 2 | 4 | 8 | B→A, no cuenta |
| 2 | 5 | 9 | dentro de un mismo conjunto |
| 3 | 6 | 4 | dentro de un mismo conjunto |
| 5 | 1 | 6 | B→A, no cuenta |
| 6 | 4 | 4 | B→A, no cuenta |

Capacidad del corte = 1 + 4 = 5. Añadir el nodo 2 o el 5 a A no cambia la capacidad, pero aumenta |A|, así que el corte pedido es el de menos nodos.

***Pistas (te puede hacer falta según cómo escribas las restricciones)***

1. **Funciones útiles de MiniZinc**
   * `bool2int(b)` convierte una expresión booleana en un entero: `1` si es verdadera, `0` si es falsa. Sirve para "contar" o "sumar condicionalmente" dentro de un `sum`.
   * `card(S)` devuelve el número de elementos del conjunto `S`.
2. **Dos criterios en un solo objetivo.** Queremos minimizar primero la capacidad del corte y, si hay empate, el número de nodos de `A`. Un truco habitual es combinar ambos en un único valor:  
   `obj = criterio1 * K + criterio2`  
   eligiendo `K` mayor que el valor máximo que puede tomar `criterio2`. ¿Cuánto puede valer como mucho `card(A)`?

## Minimum cut of a network

A distribution network has `num_nodes` nodes (numbered from 1 to `num_nodes`) joined by `num_edges` directed pipes, each with a capacity. There is a `source` node (*s*) and a `sink` node (the tank, *t*).

To isolate the tank *t* from the source *s*, the nodes must be split into two sets: **A**, which contains *s*, and **B**, which contains *t*. All the pipes going **from A to B** are cut; those going from B to A do not count.

**Goal:** minimize the total capacity cut. If several cuts have the same capacity, choose the one with **fewer nodes in A**.

### Input data

| Parameter | Meaning |
| --- | --- |
| `num_nodes` | number of nodes |
| `num_edges` | number of pipes |
| `source` | node *s* (source) |
| `sink` | node *t* (tank) |
| `edges[1..num_edges,1..2]` | origin and destination of each pipe: `edges[e,1]` → `edges[e,2]` |
| `capacity[1..num_edges]` | capacity of each pipe |

### Output

The program must print two lines: the capacity of the cut and the nodes of A in increasing order.

```
Nodos de A: [1, 4]  
Capacidad del corte: X
```

Do not modify the data or output parts of the template: complete the decision variable `A`, the computation of `cut_capacity`, the constraints and the `solve minimize` statement.

### Example

```
num_nodes = 6;
num_edges = 9;
source = 1;
sink = 6;
edges = array2d(1..9, 1..2, [1,3, 1,4, 1,6, 2,1, 2,4, 2,5, 3,6, 5,1, 6,4]);
capacity = [1, 9, 4, 8, 8, 9, 4, 6, 4];
```

Expected output:

```
Nodos de A: [1, 4]  
Capacidad del corte: 5
```

With *s* = 1, *t* = 6 and A = {1, 4} (B = {2, 3, 5, 6}), the pipes are:

| Origin | Destination | Capacity | Type |
| --- | --- | --- | --- |
| 1 | 3 | 1 | cut (A→B) |
| 1 | 4 | 9 | inside one set |
| 1 | 6 | 4 | cut (A→B) |
| 2 | 1 | 8 | B→A, does not count |
| 2 | 4 | 8 | B→A, does not count |
| 2 | 5 | 9 | inside one set |
| 3 | 6 | 4 | inside one set |
| 5 | 1 | 6 | B→A, does not count |
| 6 | 4 | 4 | B→A, does not count |

Cut capacity = 1 + 4 = 5. Adding node 2 or 5 to A does not change the capacity but increases |A|, so the required cut is the one with fewer nodes.

***Hints (may be needed depending on how you write the constraints)***

1. **Useful MiniZinc functions**
   * `bool2int(b)` converts a Boolean expression into an integer: `1` if it is true, `0` if it is false. It is useful for "counting" or "conditionally adding" inside a `sum`.
   * `card(S)` returns the number of elements in the set `S`.
2. **Two criteria in a single objective.** We want to minimize the cut capacity first and, in case of a tie, the number of nodes in `A`. A common trick is to combine both into a single value:  
   `obj = criterion1 * K + criterion2`  
   choosing `K` larger than the maximum value that `criterion2` can take. What is the largest possible value of `card(A)`?

## Ficheros requeridos

#### minizinc pipes.mzn

```
include "globals.mzn";

int: num_nodes; % amount of nodes
int: num_edges; % amount of edges
int: source;
int: sink;
array[1..num_edges, 1..2] of int: edges;
array[1..num_edges] of int: capacity;

var int: cut_capacity;
var set of 1..num_nodes: A; % set A definition

output [
    "Nodos de A: \(show([i | i in 1..num_nodes where i in fix(A)]))\n",
    "Capacidad del corte: \(cut_capacity)"
];

% ---------------- Resuelve el ejercicio a continuación ----------------
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)