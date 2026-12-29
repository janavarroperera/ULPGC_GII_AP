include "globals.mzn";

int: n; % cities
array[1..n, 1..n] of int: dist; % distances
array[1..n, 1..n] of int: hotel; % costs

array[1..n] of var 1..n: succ;
array[1..n] of var 1..n: day;

var int: total_cost;

output ["Coste total: \(total_cost)\nRecorrido: \(succ)"];

% ---------------- SOLUTION ----------------
