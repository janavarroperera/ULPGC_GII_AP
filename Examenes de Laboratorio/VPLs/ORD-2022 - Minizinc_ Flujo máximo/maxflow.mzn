%Maximum_flow
int: num_nodes; % número de nodos del grafo
int: num_edges; % número de aristas del grafo

1..num_nodes:source; % nodo fuente
1..num_nodes:sink;   % nodo sumidero

array[1..num_edges, 1..2] of int: edges; % aristas del grafo (origen->destino)
array[1..num_edges] of int: capacity; % capacidad de cada arista

var int: max_flow; % variable de decision, donde se maxima el flujo maximo
array[1..num_edges] of var int: flow; % variable de decisión donde se indica el flujo final de cada arista

output
[ 
  "max flow =" ++ show(max_flow)
];

%Escribir el código a partir de aquí