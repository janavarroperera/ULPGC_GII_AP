# ESP-2023: Minizinc: Flujo máximo

**Ficheros requeridos**: ![minizinc](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/minizinc.svg "minizinc") maxflow.mzn ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=168984))  
 **Tipo de trabajo**:  Individual  

![](img/2_Resolver_mediante_programación_con_restricciones_en_Minizinc_el_siguiente_proble)

## Ficheros requeridos

#### minizinc maxflow.mzn

```
% Problema del Flujo de Agua en un Sistema de Tuberías con Estaciones de Bombeo

% Water Flow Problem in a Piping System with Pumping Stations

% Número de puntos de conexión en el sistema
% Number of connection points in the system
int: num_nodes;

% Número de tuberías en el sistema
% Number of pipes in the system
int: num_edges;

% Fuente principal
% Main Source
int: source;

% Contenedor o depósito final
% Container or final deposit
int: sink;

% Definición de las tuberías: [punto de entrada, punto de salida]
% Definition of the pipes: [entry point, exit point]
array[1..num_edges, 1..2] of int: edges;

% Capacidad de cada tubería en litros/segundo
% Capacity of each pipe in liters/second
array[1..num_edges] of int: capacity;

% Capacidad de manejo de las estaciones de bombeo. Usamos -1 para los puntos que no son estaciones.
% Handling capacity of the pumping stations. We use -1 for points that are not stations.
array[1..num_nodes] of int: node_capacity;

% Salida
% Output
output
[
"max flow =" ++ show(max_flow)
];

% Variable de decisión que representa el flujo máximo que llega al contenedor
% Decision variable that represents the maximum flow reaching the container
var int: max_flow;

% Variable de decisión que indica el volumen de agua en cada tubería
% Decision variable that indicates the volume of water in each pipe
array[1..num_edges] of var int: flow;

% Poner el código a partir de aquí
% Start coding from here
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)