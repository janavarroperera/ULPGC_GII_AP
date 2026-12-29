int: num_nodes;                          % número de nodos del grafo
int: num_edges;                          % número de aristas del grafo

1..num_nodes:source;                     % nodo fuente
1..num_nodes:sink;                       % nodo sumidero

array[1..num_edges, 1..2] of int: edges; % aristas del grafo (origen->destino)
array[1..num_edges] of int: capacity;    % capacidad de cada arista

var int: max_flow;                       % variable de decision para el valor
                                         % del flujo máximo
array[1..num_edges] of var int: flow;    % variable de decisión para el flujo
                                         % final de cada arista

output
[ 
  "max flow =" ++ show(max_flow)
];

% Sustituir los datos de entrada, por los valores adecuados para el 
% problema de flujo de sangre

num_nodes = 6; 

source= 1;

sink = 6;

num_edges = 8;

edges = array2d(1..num_edges, 1..2,

[

       1, 2, 

       1, 3,

       2, 3,

       2, 4,

       2, 5,

       3, 5,

       4, 6,

       5, 6]);

capacity = [3,5,1,2,4,2,4,3];


% Escribir el código a partir de aquí-----------------------------------------