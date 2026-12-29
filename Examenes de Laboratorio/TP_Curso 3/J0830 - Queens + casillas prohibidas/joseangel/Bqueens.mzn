include "globals.mzn";

int: n; % board size
int: f; % forbidden squares
array[1..f, 1..2] of int: forbidden; % (row,column) forbidden squares

% queen[c] = row of the queen in column c, or 0 if empty
array[1..n] of var 0..n: queen;


output ["Reinas colocadas: \(queen)\n"];
