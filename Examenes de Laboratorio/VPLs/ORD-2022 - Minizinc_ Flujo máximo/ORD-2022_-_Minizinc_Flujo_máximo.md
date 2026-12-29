# ORD-2022 - Minizinc: Flujo máximo

**Ficheros requeridos**: ![minizinc](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/minizinc.svg "minizinc") maxflow.mzn ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=168965))  
 **Tipo de trabajo**:  Individual  

Dado un [grafo dirigido](https://es.wikipedia.org/wiki/Grafo#Grafo_dirigido "Grafo") donde existen dos nodos especiales, uno llamado **fuente** **(s****),** y otro llamado **sumidero** **(t)**.

A cada arista se le asocia cierta **capacidad** positiva.

Se plantean como restricciones:

a) Que para cada nodo del grafo, excepto el nodo fuente y el nodo sumidero, la suma de flujos entrantes a un nodo debe ser igual a la suma de flujos que salen de él.

b) el flujo tanto de entrada como de salida no puede superar la capacidad de la arista correspondiente.

### Características principales

* El flujo va a ser siempre positivo y con unidades enteras.
* El flujo que entra en un vértice es igual al que sale.
* El flujo que atraviesa una arista  nunca será mayor que la capacidad, solo puede ser menor o igual que ella.

Objetivo: Maximizar la cantidad de flujo que llega al nodo sumidero, t.

Ejemplo:

![](img/2_imagen_(2).png)

En este caso el flujo máximo es 5 (lo que llega al nodo sumidero, t).

## Ficheros requeridos

#### minizinc maxflow.mzn

```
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
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)