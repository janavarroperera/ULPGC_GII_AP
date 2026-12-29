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
