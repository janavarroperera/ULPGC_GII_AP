# M1030 - Mochila 2.0

**Ficheros requeridos**: ![minizinc](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/minizinc.svg "minizinc") expedition.mzn ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=348607))  
 **Tipo de trabajo**:  Individual  

## Mochila de expedición

Una expedición elige entre **n** objetos, cada uno con un peso y un valor. Los objetos se agrupan en categorías (tienda, alimentos, herramientas…) y la mochila aguanta como máximo un peso total `W`.

**Reglas:**

* Se lleva, **como máximo, un objeto de cada categoría**. Un objeto puede no pertenecer a ninguna categoría; por lo tanto, no tiene esa restricción.
* Los objetos **esenciales** deben ir siempre.
* Hay `m` pares de objetos **incompatibles** que no pueden ir juntos.

**Objetivo:** maximizar el valor total de los objetos que se llevan, sin superar el peso `W`.

### Datos de entrada

| Parámetro | Significado |
| --- | --- |
| `n`, `W` | número de objetos y peso máximo de la mochila |
| `weight[1..n]`, `value[1..n]` | peso y valor de cada objeto |
| `num_cat` | número de categorías |
| `categories[1..num_cat]` | `set of 1..n` con los objetos de cada categoría |
| `essential` | `set of 1..n` con los objetos esenciales |
| `m`, `conflicts[1..m,1..2]` | número de pares incompatibles y los pares |

### Salida

El programa debe imprimir dos líneas con el valor total máximo y los ítems escogidos:

```
Total Value: X  
Items: {a, b, c}
```

No modifique la parte de datos ni la de salida de la plantilla: complete la variable de decisión `chosen`, el cálculo de `total_value`, las restricciones y la sentencia `solve maximize`.

### Ejemplo

```
n = 8;
W = 11;
weight = [1, 1, 2, 8, 4, 6, 2, 8];
value  = [7, 11, 10, 8, 5, 9, 4, 5];
num_cat = 2;
categories = [{1, 4, 8}, {5, 6, 7}];
essential = {5};
m = 2;
conflicts = array2d(1..2, 1..2, [1,3, 2,6]);
```

**Salida esperada:**

```
Total value: 26  
Items: {2,3,5}
```

Datos del ejemplo: categoría A = {1, 4, 8}, categoría B = {5, 6, 7}, esencial = {5}, incompatibles 1–3 y 2–6. En naranja, la selección óptima: objetos 2, 3 y 5 (peso 7, valor 26).

| Objeto | Categoría | Peso | Valor |
| --- | --- | --- | --- |
| 1 | A | 1 | 7 |
| 2 | — | 1 | 11 |
| 3 | — | 2 | 10 |
| 4 | A | 8 | 8 |
| 5 (esencial) | B | 4 | 5 |
| 6 | B | 6 | 9 |
| 7 | B | 2 | 4 |
| 8 | A | 8 | 5 |

**¿Por qué no sale más?** El 5 es obligatorio y, al ser de la categoría B, deja fuera al 6 y al 7. El 1 cabe de sobra, pero es incompatible con el 3, que vale más (10 frente a 7). Pesa 7 de 11 y aun así es óptimo: los otros de A (4 y 8) pesan 8 cada uno y ya no caben.

***Pistas (te puede hacer falta según cómo escribas las restricciones)***

1. **Funciones útiles de MiniZinc**
   * `A subset B` el conjunto A es un subconjunto de B.
   * `A intersect B` el conjunto A intersecta con B.
   * `card(S)` devuelve el número de elementos del conjunto `S`.

## Expedition backpack

An expedition chooses among **n** items, each with a weight and a value. Items are grouped into categories (tent, food, tools…) and the backpack can carry at most a total weight `W`.

Rules:

* At most **one item from each category** is taken. An item may belong to no category; then it has no such restriction.
* **Essential** items must always be taken.
* There are `m` pairs of **incompatible** items that cannot be taken together.

**Goal:** maximize the total value of the items taken, without exceeding weight `W`.

### Input data

| Parameter | Meaning |
| --- | --- |
| `n`, `W` | number of items and maximum backpack weight |
| `weight[1..n]`, `value[1..n]` | weight and value of each item |
| `num_cat` | number of categories |
| `categories[1..num_cat]` | `set of 1..n` with the items of each category |
| `essential` | `set of 1..n` with the essential items |
| `m`, `conflicts[1..m,1..2]` | number of incompatible pairs and the pairs |

### Output

The program must print two lines with the maximum total value and the selected items:

```
Total value: X  
Items: {a, b, c}
```

Do not modify the data or output parts of the template: complete the decision variable `chosen`, the computation of `total_value`, the constraints and the `solve maximize` statement.

### Example

```
n = 8;
W = 11;
weight = [1, 1, 2, 8, 4, 6, 2, 8];
value  = [7, 11, 10, 8, 5, 9, 4, 5];
num_cat = 2;
categories = [{1, 4, 8}, {5, 6, 7}];
essential = {5};
m = 2;
conflicts = array2d(1..2, 1..2, [1,3, 2,6]);
```

**Expected output:**

```
Total value: 26  
Items: {2,3,5}
```

Example data: category A = {1, 4, 8}, category B = {5, 6, 7}, essential = {5}, incompatible pairs 1–3 and 2–6. In orange, the optimal selection: items 2, 3 and 5 (weight 7, value 26).

| Item | Category | Weight | Value |
| --- | --- | --- | --- |
| 1 | A | 1 | 7 |
| 2 | — | 1 | 11 |
| 3 | — | 2 | 10 |
| 4 | A | 8 | 8 |
| 5 (essential) | B | 4 | 5 |
| 6 | B | 6 | 9 |
| 7 | B | 2 | 4 |
| 8 | A | 8 | 5 |

Why it cannot be higher: item 5 is mandatory and, being in category B, rules out items 6 and 7. Item 1 fits easily but is incompatible with item 3, which is worth more (10 versus 7). The weight is 7 out of 11 and it is still optimal: the other items of A (4 and 8) weigh 8 each and no longer fit.

***Clues (may be needed depending on how you write the constraints)***

1. **Useful MiniZinc functions**
   * `A subset B` set A is a subset of B.
   * `A intersect B` set A intersects with B.
   * `card(S)` returns the number of elements in `S`.

## Ficheros requeridos

#### minizinc expedition.mzn

```
include "globals.mzn";

int: n; % number of objects
int: W; % capacity
array[1..n] of int: weight; % item weights
array[1..n] of int: value; % item values
int: num_cat; % categories
array[1..num_cat] of set of 1..n: categories; % item groups per category
set of 1..n: essential; % mandatory items
int: m; % m conflicts
array[1..m, 1..2] of int: conflicts; % items involved in the conflict

var set of 1..n: chosen; % optimal choice
var int: total_value;

output ["Total value: \(total_value)\nItems: \(chosen)"];

% ------------------- Write your solution here -------------------
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)