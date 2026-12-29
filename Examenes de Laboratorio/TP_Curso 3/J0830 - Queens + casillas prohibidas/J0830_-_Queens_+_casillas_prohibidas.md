# J0830 - Queens + casillas prohibidas

**Ficheros requeridos**: ![minizinc](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/minizinc.svg "minizinc") Bqueens.mzn ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=348604))  
 **Tipo de trabajo**:  Individual  

## Máximo de reinas

En un tablero de **n × n** hay **f** casillas prohibidas donde no se puede colocar ninguna pieza.

Hay que colocar el mayor número posible de reinas sin que dos de ellas se ataquen (misma fila, misma columna o misma diagonal) y sin usar casillas prohibidas.

**Objetivo:** maximizar el número de reinas colocadas.

### Datos de entrada

| Parámetro | Significado |
| --- | --- |
| `n`, `f` | tamaño del tablero y número de casillas prohibidas |
| `forbidden[1..f,1..2]` | fila (`forbidden[k,1]`) y columna (`forbidden[k,2]`) de cada casilla prohibida |

### Salida

El programa debe imprimir una única línea con las posiciones de las reinas:

```
Reinas colocadas: [a, b, c, d, e]
```

No modifiques la parte de datos ni la de salida de la plantilla: completa la variable de decisión `queen` (fila de la reina de cada columna, o 0 si esa columna no tiene reina), el cálculo de `placed`, las restricciones y la sentencia `solve maximize`.

### Ejemplo

```
n = 6;
f = 14;
forbidden = array2d(1..14, 1..2, [1,1, 1,4, 1,6, 2,1, 2,3, 2,4, 2,5, 3,6, 5,1, 5,3, 5,4, 5,5, 5,6, 6,5]);
```

**Salida esperada:**

```
Reinas colocadas: [6, 3, 1, 0, 4, 2]
```

Tablero del ejemplo (en gris, las 14 casillas prohibidas; **R**, una colocación de 5 reinas):

|  | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | × | **R** |  | × |  | × |
| 2 | × |  | × | × | × | **R** |
| 3 |  |  | **R** |  |  | × |
| 4 | **R** |  |  |  |  |  |
| 5 | × |  | × | × | × | × |
| 6 |  |  |  | **R** | × |  |

filas ↓, columnas →

Reinas en (fila, columna): (4,1), (1,2), (3,3), (6,4) y (2,6). La columna 5 queda vacía: con las casillas prohibidas no cabe una sexta. La colocación no es única; solo se pide el número.

## Maximum number of queens

On an **n × n** board there are **f** forbidden squares where no piece can be placed.

As many queens as possible must be placed so that no two of them attack each other (same row, same column or same diagonal) and without using forbidden squares.

**Goal:** maximize the number of queens placed.

### Input data

| Parameter | Meaning |
| --- | --- |
| `n`, `f` | board size and number of forbidden squares |
| `forbidden[1..f,1..2]` | row (`forbidden[k,1]`) and column (`forbidden[k,2]`) of each forbidden square |

### Output

The program must print a single line with the placement of queens:

```
Reinas colocadas: [a, b, c, d, e]
```

Do not modify the data or output parts of the template: complete the decision variable `queen` (row of the queen of each column, or 0 if that column has no queen), the computation of `placed`, the constraints and the `solve maximize` statement.

### Example

```
n = 6;
f = 14;
forbidden = array2d(1..14, 1..2, [1,1, 1,4, 1,6, 2,1, 2,3, 2,4, 2,5, 3,6, 5,1, 5,3, 5,4, 5,5, 5,6, 6,5]);
```

**Expected output:**

```
Reinas colocadas: [6, 3, 1, 0, 4, 2]
```

Board of the example (in gray, the 14 forbidden squares; **R**, a placement of 5 queens):

|  | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | × | **R** |  | × |  | × |
| 2 | × |  | × | × | × | **R** |
| 3 |  |  | **R** |  |  | × |
| 4 | **R** |  |  |  |  |  |
| 5 | × |  | × | × | × | × |
| 6 |  |  |  | **R** | × |  |

rows ↓, columns →

Queens at (row, column): (4,1), (1,2), (3,3), (6,4) and (2,6). Column 5 stays empty: with the forbidden squares a sixth does not fit. The placement is not unique; only the number is required.

## Ficheros requeridos

#### minizinc Bqueens.mzn

```
include "globals.mzn";

int: n; % board size
int: f; % forbidden squares
array[1..f, 1..2] of int: forbidden; % (row,column) forbidden squares

% queen[c] = row of the queen in column c, or 0 if empty
array[1..n] of var 0..n: queen;

output ["Reinas colocadas: \(queen)\n"];
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)