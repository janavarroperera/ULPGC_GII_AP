# L0830 - Festival

**Ficheros requeridos**: ![minizinc](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/minizinc.svg "minizinc") festival.mzn ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=348603))  
 **Tipo de trabajo**:  Individual  

## Montaje de un festival

Una productora debe montar **n** estructuras (escenario, carpas, pantallas…) antes de abrir el festival. La estructura `i` tarda `duration[i]` horas en montarse y, durante todo su montaje, necesita `workers[i]` operarios y `cranes[i]` grúas. Se dispone en total de `W` operarios y `C` grúas, y cada operario o grúa solo puede estar en una estructura a la vez. Una vez iniciado, el montaje de una estructura no se interrumpe.

Además existen `p` precedencias `(a, b)`: la estructura `a` debe estar completamente montada **antes** de que empiece el montaje de la `b`.

**Objetivo:** decidir cuándo empieza cada estructura (instantes enteros, a partir de 0) de modo que se minimice el **tiempo total** hasta que todas las estructuras estén montadas.

### Datos de entrada

| Parámetro | Significado |
| --- | --- |
| `n` | número de estructuras |
| `W` | operarios disponibles |
| `C` | grúas disponibles |
| `duration[1..n]` | horas de montaje de cada estructura |
| `workers[1..n]` | operarios que necesita cada estructura |
| `cranes[1..n]` | grúas que necesita cada estructura |
| `p` | número de precedencias |
| `prec[1..p,1..2]` | pares `(a, b)`: `a` termina antes de que empiece `b` |

### Salida

El programa debe imprimir una línea con el tiempo total mínimo y otra con los tiempos de inicio asignados a cada tarea:

```
Slots asignados: [a, b, c, d, e]  
Tiempo total: X
```

**No modifiques la parte de datos ni la de salida de la plantilla**: completa la variable de decisión, el cálculo de `total_time`, las restricciones y la sentencia `solve`.

### Ejemplo

```
n = 5;
W = 4;
C = 2;
duration = [5, 4, 6, 3, 4];
workers  = [2, 1, 2, 1, 1];
cranes   = [0, 1, 1, 1, 1];
p = 3;
prec = array2d(1..3, 1..2, [1,4,  1,5,  3,4]);
```

Salida esperada:

```
Slots asignados: [0, 5, 0, 9, 6]  
Tiempo total: 12
```

Una planificación óptima (la estructura 1 no usa grúas; las precedencias son 1→4, 1→5 y 3→4):

|  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| **Estr. 1** | 5 h | | | | |  | | | | | | |
| **Estr. 2** |  | | | | | 4 h | | | |  | | |
| **Estr. 3** | 6 h | | | | | |  | | | | | |
| **Estr. 4** |  | | | | | | | | | 3 h | | |
| **Estr. 5** |  | | | | | | 4 h | | | |  | |

Inicios: `start = [0, 5, 0, 9, 6]`. En ningún instante se superan 4 operarios ni 2 grúas.

## Setting up a festival

A production company must set up **n** structures (stage, tents, screens…) before the festival opens. Structure `i` takes `duration[i]` hours to set up and, throughout its set-up, needs `workers[i]` workers and `cranes[i]` cranes. In total, there are `W` workers and `C` cranes available, and each worker or crane can only be at one structure at a time. Once started, the set-up of a structure cannot be interrupted.

In addition, there are `p` precedences `(a, b)`: structure `a` must be completely set up **before** the set-up of the next structure `b` begins.

**Goal:** decide when each structure starts (integer instants, beginning at 0) so as to minimize the **total time** until all structures are set up.

### Input data

| Parameter | Meaning |
| --- | --- |
| `n` | number of structures |
| `W` | available workers |
| `C` | available cranes |
| `duration[1..n]` | set-up hours of each structure |
| `workers[1..n]` | workers needed by each structure |
| `cranes[1..n]` | cranes needed by each structure |
| `p` | number of precedences |
| `prec[1..p,1..2]` | pairs `(a, b)`: `a` finishes before `b` starts |

### Output

The program must print a line with the minimum total time and the time slots assignment (start times):

```
Slots asignados: [a, b, c, d, e]  
Tiempo total: X
```

**Do not modify the data or output parts of the template**: complete the decision variable, the computation of `total_time`, the constraints, and the `solve minimize` statement.

### Example

```
n = 5;
W = 4;
C = 2;
duration = [5, 4, 6, 3, 4];
workers  = [2, 1, 2, 1, 1];
cranes   = [0, 1, 1, 1, 1];
p = 3;
prec = array2d(1..3, 1..2, [1,4,  1,5,  3,4]);
```

Expected output:

```
Slots asignados: [0, 5, 0, 9, 6]  
Tiempo total: 12
```

An optimal schedule (structure 1 uses no cranes; the precedences are 1→4, 1→5 and 3→4):

|  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
|  | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| **Struct. 1** | 5 h | | | | |  | | | | | | |
| **Struct. 2** |  | | | | | 4 h | | | |  | | |
| **Struct. 3** | 6 h | | | | | |  | | | | | |
| **Struct. 4** |  | | | | | | | | | 3 h | | |
| **Struct. 5** |  | | | | | | 4 h | | | |  | |

Starts: `start = [0, 5, 0, 9, 6]`. At no instant are more than 4 workers or 2 cranes in use.

## Ficheros requeridos

#### minizinc festival.mzn

```
include "globals.mzn";

int: n; % amount of items
int: W; % # amount of workers
int: C; % # amount of cranes (grúas)
array[1..n] of int: duration; % per item
array[1..n] of int: workers; % per item
array[1..n] of int: cranes; % per item
int: p; % amount of precedence constraints

array[1..p, 1..2] of int: prec;

int: horizon = sum(duration); 

array[1..n] of var 0..horizon: start;
var 0..horizon: total_time;

output ["Slots asignados: ",show(start),"\nTiempo total: \(total_time)"];

% --------- Resuelve el ejercicio a partir de aqui ---------
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)