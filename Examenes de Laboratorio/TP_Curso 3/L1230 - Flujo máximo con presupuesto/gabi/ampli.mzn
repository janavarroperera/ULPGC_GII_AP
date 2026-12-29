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


