# M0830 - Tutores FG

**Ficheros requeridos**: ![minizinc](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/minizinc.svg "minizinc") tfgs.mzn ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=348608))  
 **Tipo de trabajo**:  Individual  

## Tutores de TFG

**N** estudiantes deben asignarse a **N** tutores de TFG, uno a uno: cada estudiante tiene exactamente un tutor y cada tutor exactamente un estudiante. Cada estudiante ordena a los tutores según su preferencia (1 = el más preferido) y cada tutor hace lo mismo con los estudiantes. No hay empates en las listas.

Un emparejamiento es **estable** si no existe ninguna pareja (estudiante `e`, tutor `t`) que no estén asignados entre sí y que se prefieran mutuamente a sus asignados actuales: es decir, `e` prefiere a `t` a su tutor actual **y** `t` prefiere a `e` a su estudiante actual. Siempre existe al menos un emparejamiento estable.

**Objetivo:** entre todos los emparejamientos estables, minimizar la **suma de las posiciones** que ocupan en las listas de preferencia el tutor asignado a cada estudiante y el estudiante asignado a cada tutor.

### Datos de entrada

| Parámetro | Significado |
| --- | --- |
| `N` | número de estudiantes (= número de tutores) |
| `srank[1..N,1..N]` | `srank[e,t]`: posición (1 = la mejor) que el estudiante `e` da al tutor `t` |
| `trank[1..N,1..N]` | `trank[t,e]`: posición (1 = la mejor) que el tutor `t` da al estudiante `e` |

### Salida

El programa debe imprimir una línea con el coste total mínimo y otra con los tutores asignados:

```
Coste total: X  
Tutores: [a, b, c, d, e]
```

No modifique la parte de datos ni la de salida de la plantilla: complete las variables de decisión `tutor` y `student`, el cálculo de `total_cost`, las restricciones (asignación uno a uno y estabilidad) y la sentencia `solve minimize`.

### Ejemplo

```
N = 4;
srank = array2d(1..4, 1..4, [2,1,3,4,
                             2,3,4,1,
                             4,1,2,3,
                             4,3,2,1]);
trank = array2d(1..4, 1..4, [4,2,3,1,
                             3,1,2,4,
                             4,3,1,2,
                             1,3,4,2]);
```

**Salida esperada:**

```
Coste total: 16  
Tutores: [4, 1, 2, 3]
```

Preferencias del ejemplo (en naranja, las posiciones de la asignación óptima):

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `srank[e,t]`   | E\T | T1 | T2 | T3 | T4 | | --- | --- | --- | --- | --- | | E1 | 2 | 1 | 3 | 4 | | E2 | 2 | 3 | 4 | 1 | | E3 | 4 | 1 | 2 | 3 | | E4 | 4 | 3 | 2 | 1 | | `trank[t,e]`   | T\E | E1 | E2 | E3 | E4 | | --- | --- | --- | --- | --- | | T1 | 4 | 2 | 3 | 1 | | T2 | 3 | 1 | 2 | 4 | | T3 | 4 | 3 | 1 | 2 | | T4 | 1 | 3 | 4 | 2 | |

En este ejemplo hay tres emparejamientos estables (tutor de los estudiantes E1…E4):

* `[3, 1, 2, 4]`: coste 7 + 10 = 17
* `[4, 1, 2, 3]`: coste 9 + 7 = 16 ← óptimo
* `[4, 2, 3, 1]`: coste 13 + 4 = 17

**Ojo:** El óptimo no coincide con el emparejamiento mejor para los estudiantes ni con el mejor para los tutores.

## Final-project supervisors

**N** students must be assigned to **N** final-project supervisors, one to one: each student has exactly one supervisor and each supervisor exactly one student. Each student ranks the supervisors by preference (1 = most preferred) and each supervisor does the same with the students. There are no ties in the lists.

A matching is **stable** if there is no pair (student `e`, supervisor `t`) who are not assigned to each other and who prefer each other to their current partners: that is, `e` prefers `t` to their current supervisor **and** `t` prefers `e` to their current student. At least one stable matching always exists.

**Goal:** among all stable matchings, minimize the **sum of the positions** in the preference lists of the supervisor assigned to each student and of the student assigned to each supervisor.

### Input data

| Parameter | Meaning |
| --- | --- |
| `N` | number of students (= number of supervisors) |
| `srank[1..N,1..N]` | `srank[e,t]`: position (1 = best) that student `e` gives to supervisor `t` |
| `trank[1..N,1..N]` | `trank[t,e]`: position (1 = best) that supervisor `t` gives to student `e` |

### Output

The program must print a line with the minimum total cost and the tutors:

```
Coste total: X  
Tutores: [a, b, c, d, e]
```

Do not modify the data or output parts of the template: complete the decision variables `tutor` and `student`, the computation of `total_cost`, the constraints (one-to-one assignment and stability) and the `solve minimize` statement.

### Example

```
N = 4;
srank = array2d(1..4, 1..4, [2,1,3,4,
                             2,3,4,1,
                             4,1,2,3,
                             4,3,2,1]);
trank = array2d(1..4, 1..4, [4,2,3,1,
                             3,1,2,4,
                             4,3,1,2,
                             1,3,4,2]);
```

**Expected output:**

```
Coste total: 16  
Tutores: [4, 1, 2, 3]
```

Preferences in the example (in orange, the positions of the optimal assignment):

|  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `srank[e,t]`   | E\T | T1 | T2 | T3 | T4 | | --- | --- | --- | --- | --- | | E1 | 2 | 1 | 3 | 4 | | E2 | 2 | 3 | 4 | 1 | | E3 | 4 | 1 | 2 | 3 | | E4 | 4 | 3 | 2 | 1 | | `trank[t,e]`   | T\E | E1 | E2 | E3 | E4 | | --- | --- | --- | --- | --- | | T1 | 4 | 2 | 3 | 1 | | T2 | 3 | 1 | 2 | 4 | | T3 | 4 | 3 | 1 | 2 | | T4 | 1 | 3 | 4 | 2 | |

In this example, there are three stable matchings (supervisor of students E1…E4):

* `[3, 1, 2, 4]`: cost 7 + 10 = 17
* `[4, 1, 2, 3]`: cost 9 + 7 = 16 ← optimal
* `[4, 2, 3, 1]`: cost 13 + 4 = 17

**Attention:** The optimum is neither the best matching for the students nor the best one for the supervisors.

## Ficheros requeridos

#### minizinc tfgs.mzn

```
include "globals.mzn";

int: N; % n students = n tutors
array[1..N, 1..N] of int: srank; % student preferences 
array[1..N, 1..N] of int: trank; % tutor preferences

array[1..N] of var 1..N: tutor;      % tutor[e]   = tutor of student e
array[1..N] of var 1..N: student;    % student[t] = student of tutor t

var int: total_cost;

output ["Coste total: \(total_cost)\nTutores: \(tutor)"];

% --------------- Your Solution -----------------
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)