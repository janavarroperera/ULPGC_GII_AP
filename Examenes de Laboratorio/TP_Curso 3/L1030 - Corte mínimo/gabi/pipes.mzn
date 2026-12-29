include "globals.mzn";

int: num_nodes; % amount of nodes
int: num_edges; % amount of edges
int: source;
int: sink;
array[1..num_edges, 1..2] of int: edges;
array[1..num_edges] of int: capacity;

var int: cut_capacity;
var set of 1..num_nodes: A; % set A definition

output [
    "Nodos de A: \(show([i | i in 1..num_nodes where i in fix(A)]))\n",
    "Capacidad del corte: \(cut_capacity)"
];

% ---------------- Resuelve el ejercicio a continuación ---------------- 
