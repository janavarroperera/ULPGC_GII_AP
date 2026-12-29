# L1230 - Flujo máximo con presupuesto

**Ficheros requeridos**: ![minizinc](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/minizinc.svg "minizinc") ampli.mzn ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=348609))  
 **Tipo de trabajo**:  Individual  

## Flujo máximo con presupuesto

En una red de tuberías dirigidas, con nodos numerados de 1 a `num_nodes`, una fuente `source` y un sumidero `sink`, la tubería `e` (de `edges[e,1]` a `edges[e,2]`) tiene capacidad inicial `capacity[e]`.

Cada tubería se puede **ampliar** en `extra[e]` unidades enteras (`extra[e] ≥ 0`) a un coste de `cost[e]` por unidad, con `cost[e] ≥ 1`. El presupuesto total para ampliaciones es `B`. El flujo por cada tubería es entero, no negativo y no puede superar su capacidad ampliada `capacity[e] + extra[e]`.

En los nodos distintos de `source` y `sink` entra tanta cantidad de flujo como sale.

**Objetivo:** decidir qué tuberías ampliar y cuánto flujo enviar por cada una, sin superar el presupuesto, para **maximizar el flujo que llega a `sink`**.

### Datos de entrada

| Parámetro | Significado |
| --- | --- |
| `num_nodes`, `num_edges` | número de nodos y de tuberías |
| `source`, `sink` | nodo fuente y nodo sumidero |
| `edges[1..num_edges,1..2]` | origen y destino de cada tubería |
| `capacity[1..num_edges]` | capacidad inicial de cada tubería |
| `cost[1..num_edges]` | coste por unidad ampliada (≥ 1) |
| `B` | presupuesto total de ampliaciones |

### Salida

El programa imprime tres líneas: el flujo decidido para cada tubería, las unidades extra de cada tubería (m = `num_edges` valores en cada lista, en el mismo orden que `edges`) y el flujo máximo que llega a `sink`:

```
Solución: [f1, f2, ..., fm]
Extra: [x1, x2, ..., xm]
Flujo máximo: X
```

**Solo se evalúa la línea del flujo máximo.** Como puede haber varias soluciones óptimas, los vectores `flow` y `extra` de su solución pueden ser distintos de los del ejemplo y aun así ser correctos.

No modifique la parte de datos ni la de salida de la plantilla: complete las variables de decisión `flow` y `extra`, el cálculo de `total_flow`, las restricciones y la sentencia `solve maximize`.

### Ejemplo

```
num_nodes = 6;
num_edges = 9;
source = 1;
sink = 6;
edges = array2d(1..9, 1..2, [1,2, 1,4, 1,5, 2,3, 2,4, 2,5, 2,6, 3,4, 5,6]);
capacity = [1, 5, 5, 4, 6, 3, 1, 5, 3];
cost     = [2, 4, 2, 1, 4, 4, 3, 4, 1];
B = 6;
```

Salida esperada (una de las posibles; solo se evalúa la línea del flujo máximo):

```
Solución: [2, 0, 5, 0, 0, 2, 0, 0, 7]
Extra: [1, 0, 0, 0, 0, 0, 0, 0, 4]
Flujo máximo: 7
```

Sin ampliar nada, el flujo máximo sería 4. Con `B = 6` se llega a 7: la salida mostrada lo consigue ampliando +1 la tubería 1→2 (coste 2) y +4 la 5→6 (coste 4), con un gasto de 6 ≤ 6: entran 2 unidades por 1→2, que siguen por 2→5, y 5 por 1→5, y las 7 llegan al sumidero por 5→6. Otras soluciones con el mismo flujo máximo también son correctas; por ejemplo, ampliar +1 la 1→2 y +3 la 5→6 (gasto 5), enviando 1 unidad por 2→6 y 1 por 2→5. Las tuberías son:

| Origen | Destino | Capacidad | Coste/unidad | Ampliación | Observación |
| --- | --- | --- | --- | --- | --- |
| 1 | 2 | 1 | 2 | 1 | capacidad final 2 |
| 1 | 4 | 5 | 4 | 0 |  |
| 1 | 5 | 5 | 2 | 0 |  |
| 2 | 3 | 4 | 1 | 0 |  |
| 2 | 4 | 6 | 4 | 0 |  |
| 2 | 5 | 3 | 4 | 0 |  |
| 2 | 6 | 1 | 3 | 0 |  |
| 3 | 4 | 5 | 4 | 0 |  |
| 5 | 6 | 3 | 1 | 4 | capacidad final 7 |

El nodo 4 no tiene tuberías de salida: el flujo que entrara en él se perdería (en un nodo intermedio entra lo mismo que sale), así que no puede usarse.

![](img/2_sketch_(2).png)

## Maximum flow with a budget

In a network of directed pipes with nodes numbered from 1 to `num_nodes`, a source `source` and a sink `sink`, pipe `e` (from `edges[e,1]` to `edges[e,2]`) has initial capacity `capacity[e]`.

Each pipe can be **expanded** by `extra[e]` integer units (`extra[e] ≥ 0`) at a cost of `cost[e]` per unit, with `cost[e] ≥ 1`. The total budget for expansions is `B`. The flow through each pipe is an integer, non-negative, and cannot exceed its expanded capacity `capacity[e] + extra[e]`.

At every node other than `source` and `sink`, the amount of flow entering equals the amount leaving.

**Goal:** decide which pipes to expand and how much flow to send through each one, without exceeding the budget, so as to **maximize the flow reaching `sink`**.

### Input data

| Parameter | Meaning |
| --- | --- |
| `num_nodes`, `num_edges` | number of nodes and of pipes |
| `source`, `sink` | source node and sink node |
| `edges[1..num_edges,1..2]` | origin and destination of each pipe |
| `capacity[1..num_edges]` | initial capacity of each pipe |
| `cost[1..num_edges]` | cost per expanded unit (≥ 1) |
| `B` | total expansion budget |

### Output

The program prints three lines: the flow of each pipe, the extra units of each pipe (m = `num_edges` values in each list, in the same order as `edges`) and the maximum flow reaching `sink`:

```
Solución: [f1, f2, ..., fm]
Extra: [x1, x2, ..., xm]
Flujo máximo: X
```

**Only the maximum flow line is evaluated.** Since there may be several optimal solutions, the `flow` and `extra` vectors of your solution may differ from those in the example and still be correct.

Do not modify the data or output parts of the template: complete the decision variables `flow` and `extra`, the computation of `total_flow`, the constraints and the `solve maximize` statement.

### Example

```
num_nodes = 6;
num_edges = 9;
source = 1;
sink = 6;
edges = array2d(1..9, 1..2, [1,2, 1,4, 1,5, 2,3, 2,4, 2,5, 2,6, 3,4, 5,6]);
capacity = [1, 5, 5, 4, 6, 3, 1, 5, 3];
cost     = [2, 4, 2, 1, 4, 4, 3, 4, 1];
B = 6;
```

Expected output (one possible solution; only the maximum flow line is evaluated):

```
Solución: [2, 0, 5, 0, 0, 2, 0, 0, 7]
Extra: [1, 0, 0, 0, 0, 0, 0, 0, 4]
Flujo máximo: 7
```

Without expanding anything, the maximum flow would be 4. With `B = 6` it reaches 7: the output shown achieves it by expanding pipe 1→2 by +1 (cost 2) and pipe 5→6 by +4 (cost 4), spending 6 ≤ 6: 2 units enter through 1→2 and continue through 2→5, 5 units enter through 1→5, and all 7 reach the sink through 5→6. Other solutions with the same maximum flow are also correct; for example, expanding 1→2 by +1 and 5→6 by +3 (spending 5), sending 1 unit through 2→6 and 1 through 2→5. The pipes are:

| Origin | Destination | Capacity | Cost/unit | Expansion | Note |
| --- | --- | --- | --- | --- | --- |
| 1 | 2 | 1 | 2 | 1 | final capacity 2 |
| 1 | 4 | 5 | 4 | 0 |  |
| 1 | 5 | 5 | 2 | 0 |  |
| 2 | 3 | 4 | 1 | 0 |  |
| 2 | 4 | 6 | 4 | 0 |  |
| 2 | 5 | 3 | 4 | 0 |  |
| 2 | 6 | 1 | 3 | 0 |  |
| 3 | 4 | 5 | 4 | 0 |  |
| 5 | 6 | 3 | 1 | 4 | final capacity 7 |

Node 4 has no outgoing pipes: any flow entering it would be lost (at an intermediate node, inflow equals outflow), so it cannot be used.

## Ficheros requeridos

#### minizinc ampli.mzn

```
include "globals.mzn";

int: num_nodes;
int: num_edges;
int: source;
int: sink;
array[1..num_edges, 1..2] of int: edges;
array[1..num_edges] of int: capacity; 
array[1..num_edges] of int: cost; % ampliation cost
int: B; % ampliation budget

array[1..num_edges] of var int: flow;     % flow per pipe
array[1..num_edges] of var int: extra;     % ampliation units (cost >= 1 then <= B)
var int: total_flow;

output ["Solución: \(flow)\nExtra: \(extra)\nFlujo máximo: \(total_flow)"];

% ------------------------ YOUR SOLUTION ------------------------
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)