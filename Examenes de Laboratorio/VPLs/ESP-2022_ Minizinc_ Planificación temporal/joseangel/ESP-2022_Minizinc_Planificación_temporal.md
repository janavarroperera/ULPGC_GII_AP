# ESP-2022: Minizinc: Planificación temporal

**Ficheros requeridos**: ![minizinc](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/minizinc.svg "minizinc") planning.mzn ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=168944))  
 **Tipo de trabajo**:  Individual  

Planificación de proyectos.

Una empresa tiene que desarrollar ***n*** aplicaciones.

Para ello dispone de ***k*** programadores y **z** analistas.

Suponemos que cada programador y cada analista se dedica a una sola aplicación en cada momento.

Cada aplicación :

- tarda un tiempo determinado en realizarse (array ***tiempo***)

- requiere una cantidad prefijada de programadores (array ***programadores***)

- y una cantidad prefijada de analistas (array ***analistas***).

Ninguna aplicación puede comenzar después de un tiempo determinado por **max\_tiempo**

Se trata de **minimizar** el tiempo  ***total*** que se requiere para acabar las ***n*** aplicaciones.

Como restricción adicional 2 proyectos no pueden comenzar en el mismo instante de tiempo.

## Ficheros requeridos

#### minizinc planning.mzn

```
%Planificacion temporal

include "globals.mzn";

int:n; % total programas

int:k; % numero total de programadores de la empresa
int:z; % numero total de analistas de la empresa 

int:max_tiempo; % limite superior de tiempo para el comienzo de las aplicaciones

array [1..n] of int: tiempo;
array [1..n] of int: programadores;
array [1..n] of int: analistas;

output["Total: "++show(total)++"\n"]++[show(comienzo[i])++" " | i in 1..n];

%Introducir el codigo a partir de aqui
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)