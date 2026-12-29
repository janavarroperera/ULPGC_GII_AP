# ORD-2023: Minzinc: Transfusión de sangre

**Ficheros requeridos**: ![minizinc](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/minizinc.svg "minizinc") maxflow.mzn ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=168971))  
 **Tipo de trabajo**:  Individual  

**Problema de flujo máximo: Transfusión de sangre**

Supongamos que trabajas en un hospital y te piden desarrollar un programa que permita determinar si el suministro actual de sangre será suficiente para satisfacer la demanda de transfusiones prevista para la semana siguiente.

Por desgracia, no es tan sencillo como comprobar si el número de litros actualmente disponibles es mayor que el número de litros necesarios: las personas tienen tipos de sangre que limitan los tipos de sangre que pueden recibir. El suministro de sangre de una persona tiene ciertos antígenos presentes, y una persona no puede recibir sangre que contenga un antígeno particular si su propia sangre no tiene este antígeno.

En concreto, la sangre se divide en cuatro tipos: O, A, B, AB. La sangre del tipo A tiene el antígeno A, la sangre del tipo B tiene el antígeno B, la sangre del tipo AB tiene ambos antígenos y la sangre del tipo O no tiene ninguno. Por tanto, un paciente con sangre del tipo A sólo puede recibir los tipos A u O en una transfusión, un paciente con sangre del tipo B sólo puede recibir los tipos B u O, un paciente con sangre del tipo AB puede recibir cualquiera de los cuatro tipos y un paciente con sangre del tipo O sólo puede recibir el tipo O.

(a) Sea sO= 50, sA= 36, sB= 11 y sAB = 8 la cantidad de cada uno de los diferentes tipos de sangre (números enteros positivos) disponible para la próxima semana. Sean dO=45, dA= 42, dB= 8 y dAB= 3 la demanda de cada uno de los diferentes tipos de sangre en la próxima semana.  Obtener el flujo máximo, para lo cual debe:

**Plantear el modelo mediante Minizinc como un problema de flujo de red (es decir, representar el problema mediante un grafo y, a continuación, ejecutar un algoritmo de flujo máximo en el grafo dirigido resultante). Es decir:**

**1) Primero se debe plantear el grafo correspondiente**

**2) Se deben trasladar los parámetros correspondientes al fichero con formato mzn**

**3) Utilizar el código realizado en la parte 1 para resolver el modelo que calcula el flujo máximo en t**

Por ejemplo, si el grafo fuera el siguiente, G, el flujo máximo vendría determinado por el grafo resultante, F:

![](img/2_image_(3).png)

En este caso el flujo máximo es 5 (lo que llega al nodo sumidero, t).

Los parámetros del punto 2 que habría que determinar serían los siguientes: número de nodos (num\_nodes), nodo fuente, s (source), nodo sumidero, t (sink), número de aristas (num\_edges), lista de aristas (edges) y capacidad de cada arista (capacity). 

Por ejemplo, dado el grafo G, los parámetros serían:

```
num_nodes = 6;
```

```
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
 
```

## Ficheros requeridos

#### minizinc maxflow.mzn

```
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
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)