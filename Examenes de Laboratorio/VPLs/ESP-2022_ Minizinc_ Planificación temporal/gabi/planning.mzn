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
