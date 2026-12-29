# ORD-2022: Minizinc: Planificación transportes

**Ficheros requeridos**: ![minizinc](https://aep27.ulpgc.es/mod/vpl/pix/fileicons/minizinc.svg "minizinc") planning.mzn ( [Descargar](https://aep27.ulpgc.es/mod/vpl/views/downloadrequiredfiles.php?id=168955))  
 **Tipo de trabajo**:  Individual  

**Planificación de transportistas**

Una empresa tiene que realizar ***n*** envíos. Para ello dispone de ***k*** transportistas y **t**camiones.  Cada transportista y cada camión se dedica a un sólo envío en cada momento. Cada envío tarda un tiempo determinado en realizarse y requiere una cantidad prefijada de transportistas y de camiones. No pueden haber dos camiones comenzando un envío a la vez.

Se trata de minimizar el tiempo total empleado en realizar los envíos.

El formato de salida es:

```
 
```

```
Tiempo total: 35
3 1 24 8 4 0
```

```
 
```

En la primera línea se indica el tiempo total empleado. En la segunda línea se indica los tiempos de comienzo.

## Ficheros requeridos

#### minizinc planning.mzn

```
%Planificacion temporal

include "globals.mzn";

int:n; % total transportes

int:k; % numero total de tranportistas

int:t; % numero total de camiones

int:max_tiempo; % limite superior de tiempo

array [1..n] of int: tiempo;
array [1..n] of int: transportistas;
array [1..n] of int: camiones;

output["Tiempo total: "++show(total)++"\n"]++[show(comienzo[i])++" " | i in 1..n];

%Introducir el codigo a partir de aqui
```

#### Cargando

[VPL](http://vpl.dis.ulpgc.es/)