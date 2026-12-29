# M1230 - TSP + hoteles

**Ficheros requeridos**: ![minizinc](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/minizinc.svg "minizinc") tsp2.mzn ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=348606))  
 **Tipo de trabajo**:  Individual  

## Viajante con hoteles

Un viajante debe visitar **n** ciudades, pasando **una sola vez** por cada una, y volver a la ciudad de salida (la 1). Entre algunas parejas de ciudades no hay carretera directa: en `dist` aparece `-1` y ese tramo no se puede usar; en los demás casos, `dist[i,j]` es la distancia de ir de `i` a `j`.

El viaje dura `n` días: el día 1 está en la ciudad 1, el día 2 en la segunda ciudad del recorrido, y así hasta el día `n`. Cada noche duerme en la ciudad donde está y el hotel tiene un precio que depende de la ciudad **y del día**: dormir en la ciudad `i` el día `d` cuesta `hotel[i,d]`. La vuelta a la ciudad 1 al final no cuesta hotel, pero sí su distancia.

**Objetivo:** minimizar el **coste total** = suma de las distancias recorridas (incluida la vuelta) + suma de los precios de hotel.

### Datos de entrada

| Parámetro | Significado |
| --- | --- |
| `n` | número de ciudades (la ciudad 1 es la de salida) |
| `dist[1..n,1..n]` | distancia directa de `i` a `j`; `-1` si no hay carretera; diagonal 0 |
| `hotel[1..n,1..n]` | `hotel[i,d]`: coste de dormir en la ciudad `i` el día `d` |

### Salida

El programa debe imprimir una única línea con el coste total mínimo:

```
Coste total: X
```

No modifique la parte de datos ni la de salida de la plantilla: complete las variables de decisión `succ` (ciudad que se visita justo después de `i`) y `day` (día en que se visita la ciudad `i`), el cálculo de `total_cost`, las restricciones y la sentencia `solve minimize`.

### Ejemplo

```
n = 5;
dist = array2d(1..5, 1..5, [
    0,  12,  -1,  -1,  22,
   12,   0,   8,  19,  -1,
   -1,   8,   0,  11,  20,
   -1,  19,  11,   0,   9,
   22,  -1,  20,   9,   0]);
hotel = array2d(1..5, 1..5, [
    0,   7,   2,   2,   2,
   12,  10,   2,   8,  12,
    5,   8,   2,  10,   5,
    9,   9,  10,   5,   7,
    5,  12,   5,   9,   6]);
```

Salida esperada:

```
Coste total: 85
```

Datos del ejemplo (`n = 5`):

`dist` (— = no hay carretera directa (en los datos, `-1`)):

| i \ j | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 12 | — | — | 22 |
| 2 | 12 | 0 | 8 | 19 | — |
| 3 | — | 8 | 0 | 11 | 20 |
| 4 | — | 19 | 11 | 0 | 9 |
| 5 | 22 | — | 20 | 9 | 0 |

`hotel[i,d]` (coste de dormir en la ciudad `i` el día `d`):

| i \ d | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 7 | 2 | 2 | 2 |
| 2 | 12 | 10 | 2 | 8 | 12 |
| 3 | 5 | 8 | 2 | 10 | 5 |
| 4 | 9 | 9 | 10 | 5 | 7 |
| 5 | 5 | 12 | 5 | 9 | 6 |

El recorrido óptimo es 1 → 2 → 3 → 4 → 5 → 1. Distancias: 12 + 8 + 11 + 9 + 22 = 62. Hoteles: ciudad 1 el día 1 (0), ciudad 2 el día 2 (10), ciudad 3 el día 3 (2), ciudad 4 el día 4 (5) y ciudad 5 el día 5 (6), que suman 23. Total: 62 + 23 = 85. El mismo recorrido en sentido contrario tiene las mismas distancias, pero hoteles más caros (44), porque las ciudades se visitan en otros días.

## Salesman with hotels

A salesman must visit **n** cities, going through each one **exactly once**, and return to the starting city (city 1). Between some pairs of cities there is no direct road: `dist` contains `-1` and that leg cannot be used; otherwise `dist[i,j]` is the distance from `i` to `j`.

The trip lasts `n` days: on day 1 the salesman is in city 1, on day 2 in the second city of the tour, and so on up to day `n`. Each night he sleeps in the city where he is and the hotel price depends on the city **and on the day**: sleeping in city `i` on day `d` costs `hotel[i,d]`. The return to city 1 at the end costs no hotel, but its distance is counted.

**Goal:** minimize the **total cost** = sum of the distances travelled (including the return) + sum of the hotel prices.

### Input data

| Parameter | Meaning |
| --- | --- |
| `n` | number of cities (city 1 is the starting one) |
| `dist[1..n,1..n]` | direct distance from `i` to `j`; `-1` if there is no road; diagonal 0 |
| `hotel[1..n,1..n]` | `hotel[i,d]`: cost of sleeping in city `i` on day `d` |

### Output

The program must print a single line with the minimum total cost:

```
Coste total: X
```

Do not modify the data or output parts of the template: complete the decision variables `succ` (city visited right after `i`) and `day` (day on which city `i` is visited), the computation of `total_cost`, the constraints and the `solve minimize` statement.

### Example

```
n = 5;
dist = array2d(1..5, 1..5, [
    0,  12,  -1,  -1,  22,
   12,   0,   8,  19,  -1,
   -1,   8,   0,  11,  20,
   -1,  19,  11,   0,   9,
   22,  -1,  20,   9,   0]);
hotel = array2d(1..5, 1..5, [
    0,   7,   2,   2,   2,
   12,  10,   2,   8,  12,
    5,   8,   2,  10,   5,
    9,   9,  10,   5,   7,
    5,  12,   5,   9,   6]);
```

Expected output:

```
Coste total: 85
```

Example data (`n = 5`):

`dist` (— = no direct road (in the data, `-1`)):

| i \ j | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 12 | — | — | 22 |
| 2 | 12 | 0 | 8 | 19 | — |
| 3 | — | 8 | 0 | 11 | 20 |
| 4 | — | 19 | 11 | 0 | 9 |
| 5 | 22 | — | 20 | 9 | 0 |

`hotel[i,d]` (cost of sleeping in city `i` on day `d`):

| i \ d | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 7 | 2 | 2 | 2 |
| 2 | 12 | 10 | 2 | 8 | 12 |
| 3 | 5 | 8 | 2 | 10 | 5 |
| 4 | 9 | 9 | 10 | 5 | 7 |
| 5 | 5 | 12 | 5 | 9 | 6 |

The optimal tour is 1 → 2 → 3 → 4 → 5 → 1. Distances: 12 + 8 + 11 + 9 + 22 = 62. Hotels: city 1 on day 1 (0), city 2 on day 2 (10), city 3 on day 3 (2), city 4 on day 4 (5) and city 5 on day 5 (6), adding up to 23. Total: 62 + 23 = 85. The same tour in the opposite direction has the same distances but more expensive hotels (44), because the cities are visited on different days.

## Ficheros requeridos

#### minizinc tsp2.mzn

```
include "globals.mzn";

int: n; % cities
array[1..n, 1..n] of int: dist; % distances
array[1..n, 1..n] of int: hotel; % costs

array[1..n] of var 1..n: succ;
array[1..n] of var 1..n: day;

var int: total_cost;

output ["Coste total: \(total_cost)\nRecorrido: \(succ)"];

% ---------------- SOLUTION ----------------
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)