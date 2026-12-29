include "globals.mzn";

int: N; % n students = n tutors
array[1..N, 1..N] of int: srank; % student preferences 
array[1..N, 1..N] of int: trank; % tutor preferences

array[1..N] of var 1..N: tutor;      % tutor[e]   = tutor of student e
array[1..N] of var 1..N: student;    % student[t] = student of tutor t

var int: total_cost;

output ["Coste total: \(total_cost)\nTutores: \(tutor)"];

% --------------- Your Solution -----------------

