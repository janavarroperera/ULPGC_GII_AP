# X0830 - Wi-Fi (graph coloring)

**Ficheros requeridos**: ![minizinc](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/minizinc.svg "minizinc") wifi2.mzn ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=348605))  
 **Tipo de trabajo**:  Individual  

## Canales wifi con separación

Un campus tiene **n** routers wifi y **K** canales numerados de 1 a `K`. Hay **m** pares de routers que se interfieren; para cada par `e`, los canales de sus dos routers deben diferir en **al menos** `sep[e]` (es decir, `|canala − canalb| ≥ sep[e]`). Con `sep[e] = 1` basta con que sean distintos; con valores mayores, también interfieren los canales vecinos.

Además:

* Cada router `i` tiene un conjunto de **canales prohibidos** `forbidden[i]` (normativa local, equipos antiguos…) que no puede usar.
* Como mucho `cap` routers pueden usar el **mismo canal**, incluso si no se interfieren entre sí.

**Objetivo:** asignar un canal a cada router cumpliendo todas las condiciones y minimizando el **número del canal más alto utilizado**.

### Datos de entrada

| Parámetro | Significado |
| --- | --- |
| `n`, `m`, `K` | routers, pares que se interfieren y canales disponibles |
| `cap` | máximo de routers por canal |
| `edges[1..m,1..2]` | extremos de cada par que se interfiere |
| `sep[1..m]` | separación mínima entre los canales de cada par |
| `forbidden[1..n]` | `set of int` con los canales que el router `i` no puede usar (puede estar vacío) |

### Salida

El programa debe imprimir una única línea con el número del canal más alto utilizado, el mínimo posible:

```
Max Channel: X  
Channel Asignation: [a, b, c, d, e, f]
```

No modifique la parte de datos ni la de salida de la plantilla: complete la variable de decisión `channel`, el cálculo de `top`, las restricciones y la sentencia `solve minimize`.

### Ejemplo

```
n = 6;
m = 8;
K = 9;
cap = 2;
edges = array2d(1..8, 1..2, [1,2, 1,5, 2,3, 2,4, 2,6, 3,4, 3,6, 4,5]);
sep = [1, 3, 2, 1, 1, 2, 2, 1];
forbidden = [{6}, {}, {}, {2, 3}, {3, 6}, {}];
```

Salida esperada:

```
Max Channel: 5  
Channel Asignation: [4, 1, 3, 5, 1, 5]
```

Una asignación óptima del ejemplo (canal más alto: 5):

| Router | Canales prohibidos | Canal asignado |
| --- | --- | --- |
| 1 | 6 | 1 |
| 2 | — | 2 |
| 3 | — | 5 |
| 4 | 2, 3 | 1 |
| 5 | 3, 6 | 4 |
| 6 | — | 3 |

| Par | Separación mínima | |diferencia| real |
| --- | --- | --- |
| 1–2 | 1 | 1 |
| 1–5 | 3 | 3 |
| 2–3 | 2 | 3 |
| 2–4 | 1 | 1 |
| 2–6 | 1 | 1 |
| 3–4 | 2 | 4 |
| 3–6 | 2 | 2 |
| 4–5 | 1 | 3 |

Los pares con separación 2 y 3 obligan a saltarse canales; con `cap = 2` el canal 1 lo comparten dos routers (el 1 y el 4), que no se interfieren. No es la única asignación óptima: solo se pide el valor.

## Wifi channels with separation

A campus has **n** wifi routers and **K** channels numbered from 1 to `K`. There are **m** pairs of routers that interfere with each other; for each pair `e`, the channels of its two routers must differ by **at least** `sep[e]` (that is, `|channela − channelb| ≥ sep[e]`). With `sep[e] = 1` it is enough for them to be different; with larger values, neighbouring channels also interfere.

In addition:

* Each router `i` has a set of **forbidden channels** `forbidden[i]` (local regulations, old equipment…) that it cannot use.
* At most `cap` routers can use the **same channel**, even if they do not interfere with each other.

**Goal:** assign a channel to every router meeting all the conditions and minimizing the **number of the highest channel used**.

### Input data

| Parameter | Meaning |
| --- | --- |
| `n`, `m`, `K` | routers, interfering pairs and available channels |
| `cap` | maximum number of routers per channel |
| `edges[1..m,1..2]` | ends of each interfering pair |
| `sep[1..m]` | minimum separation between the channels of each pair |
| `forbidden[1..n]` | `set of int` with the channels router `i` cannot use (may be empty) |

### Output

The program must print a single line with the number of the highest channel used, the smallest possible:

```
Max Channel: X  
Channel Asignation: [a, b, c, d, e, f]
```

Do not modify the data or output parts of the template: complete the decision variable `channel`, the computation of `top`, the constraints and the `solve minimize` statement.

### Example

```
n = 6;
m = 8;
K = 9;
cap = 2;
edges = array2d(1..8, 1..2, [1,2, 1,5, 2,3, 2,4, 2,6, 3,4, 3,6, 4,5]);
sep = [1, 3, 2, 1, 1, 2, 2, 1];
forbidden = [{6}, {}, {}, {2, 3}, {3, 6}, {}];
```

**Expected output:**

```
Max Channel: 5  
Channel Asignation: [4, 1, 3, 5, 1, 5]
```

An optimal assignment for the example (highest channel: 5):

| Router | Forbidden channels | Assigned channel |
| --- | --- | --- |
| 1 | 6 | 1 |
| 2 | — | 2 |
| 3 | — | 5 |
| 4 | 2, 3 | 1 |
| 5 | 3, 6 | 4 |
| 6 | — | 3 |

| Pair | Minimum separation | Actual |difference| |
| --- | --- | --- |
| 1–2 | 1 | 1 |
| 1–5 | 3 | 3 |
| 2–3 | 2 | 3 |
| 2–4 | 1 | 1 |
| 2–6 | 1 | 1 |
| 3–4 | 2 | 4 |
| 3–6 | 2 | 2 |
| 4–5 | 1 | 3 |

Pairs with separation 2 and 3 force channels to be skipped; with `cap = 2`, channel 1 is shared by two routers (1 and 4), which do not interfere. It is not the only optimal assignment: only the value is required.

## Ficheros requeridos

#### minizinc wifi2.mzn

```
include "globals.mzn";

int: n;   % routers 1..n
int: m;   % pairs causing interference
int: K;   % available channels 1..K
int: cap; % max routers per channel
array[1..m, 1..2] of int: edges;
array[1..m] of int: sep;              % minimum channel spacing (pairs causing interference)
array[1..n] of set of int: forbidden; % forbidden channels per router

array[1..n] of var 1..K: channel;
var 1..K: top = max(channel);

% To ensure the channels are assigned in order
constraint value_precede_chain([c | c in 1..n], channel);

output ["Max Channel: \(top)\nChannel Asignation: \(channel)"];

% ---------------- Solve the exercise here ----------------
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)