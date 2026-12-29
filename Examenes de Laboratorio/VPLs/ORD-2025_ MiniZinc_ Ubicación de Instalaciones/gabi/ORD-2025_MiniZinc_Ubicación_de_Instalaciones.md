# ORD-2025: MiniZinc: Ubicación de Instalaciones

**Ficheros requeridos**: ![minizinc](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/minizinc.svg "minizinc") facility\_location.mzn ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=168398))  
 **Tipo de trabajo**:  Individual  

# Problema de Localización de Instalaciones

## Planteamiento

Se dispone de un conjunto de instalaciones potenciales y un conjunto de clientes. Cada instalación tiene un costo fijo de apertura y una capacidad máxima de servicio. Cada cliente tiene una demanda específica y debe ser atendido por exactamente una instalación abierta. Las instalaciones pueden cubrir una demanda limitada por su capacidad, es decir, la suma de las demandas de los clientes asignados a una instalación no puede superar su capacidad máxima. Además, el costo de transporte entre una instalación y un cliente viene determinado por la distancia euclídea entre ellos.

## Parámetros, ejemplo:

* **Instalaciones:** Se tienen las siguientes instalaciones:
  + Instalación 1: capacidad = 500, costo de apertura = 100
  + Instalación 2: capacidad = 500, costo de apertura = 100
  + Instalación 3: capacidad = 500, costo de apertura = 100
* **Clientes:** Se tienen los siguientes clientes:
  + Cliente 1: demanda = 50
  + Cliente 2: demanda = 50
  + Cliente 3: demanda = 75
  + Cliente 4: demanda = 75
* **Costos de transporte:** La distancia entre las instalaciones y los clientes determina el costo de transporte basado en la distancia euclídea.

## Restricciones

Las restricciones para este problema son las siguientes:

1. Cada cliente debe ser atendido por exactamente una instalación.
2. Un cliente solo puede ser atendido por una instalación si esta está abierta.
3. La suma de las demandas de los clientes asignados a una instalación no puede exceder la capacidad de esta instalación. **(NOTA: Si no se tiene en cuenta esta restricción sólo pasará uno de los tests)**

## Función objetivo

El objetivo es minimizar el costo total, que incluye:

* El costo de apertura de las instalaciones abiertas.
* El costo de transporte de los clientes a las instalaciones asignadas.

Programar en minizinc una solución a este problema

![Grafo del problema de localización de instalaciones](img/2_sketch_(3).png)

## Ficheros requeridos

#### minizinc facility\_location.mzn

```
% Problema de Localización de Instalaciones
% Este problema consiste en decidir qué instalaciones abrir y cómo asignar clientes a estas instalaciones 
% para minimizar los costos totales (apertura + transporte). Cada instalación tiene una capacidad máxima 
% de servicio, y cada cliente tiene una demanda específica. El costo de transporte entre una instalación y 
% un cliente se calcula como la distancia euclidiana entre ellos.

% Parámetros del problema:
% - n_facilities: Número de instalaciones.
% - n_clients: Número de clientes.
% - setup_cost: Costo fijo de apertura para cada instalación.
% - capacity: Capacidad máxima de cada instalación.

% - x_f, y_f: Coordenadas de las instalaciones. x_f (coordenada x de la facility) y_f (coordenada y de la facility)
% - x_c, y_c: Coordenadas de los clientes. x_c (coordenada x de  cliente) y_c (coordenada y de la cliente)
% esto se utiliza para obtener las distancias euclideas entre facilities y clients que se guardan en el 
% parametro transportation_costs mediante la funcion euclidean_distance
% para programar este modelo, pueden usar directamente transportation_costs

% - demand: Demanda de cada cliente.

% Restricciones
%    Cada cliente debe ser atendido por exactamente una instalación.
%    Un cliente solo puede ser atendido por una instalación si esta está abierta.

%    La suma de las demandas de los clientes asignados a una instalación no puede 
%  exceder la capacidad de esta instalación. 
%  (NOTA: Si no se tiene en cuenta esta restricción sólo pasará uno de los tests)

% Función objetivo:
% Minimizar el costo total (total_cost), que incluye:
% - El costo de apertura de las instalaciones abiertas.
% - El costo de transporte de los clientes a las instalaciones asignadas.

int: n_facilities;  % Número de instalaciones
int: n_clients;     % Número de clientes

set of int: Facilities = 1..n_facilities;
set of int: Clients = 1..n_clients;

% Parámetros
array[Facilities] of float: setup_cost; % Costos de instalación
array[Facilities] of float: capacity;  % Capacidades de cada instalación
array[Facilities] of float: x_f;       % Coordenadas X de instalaciones
array[Facilities] of float: y_f;       % Coordenadas Y de instalaciones
array[Clients] of float: demand;       % Demandas de cada cliente
array[Clients] of float: x_c;          % Coordenadas X de clientes
array[Clients] of float: y_c;          % Coordenadas Y de clientes

% Función para calcular la distancia euclidea
function float: euclidean_distance(float: x1, float: y1, float: x2, float: y2) =
    sqrt((x1 - x2)^2 + (y1 - y2)^2);

%coste de transporte (distancia euclidea)
array[Facilities, Clients] of float: transportation_costs =
  array2d(Facilities, Clients, [euclidean_distance(x_f[f], y_f[f], x_c[c], y_c[c])
                                | f in Facilities, c in Clients]);

output[show(floor(total_cost))];

% ------------------------------------------- Resuelve el ejercicio aqui
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)