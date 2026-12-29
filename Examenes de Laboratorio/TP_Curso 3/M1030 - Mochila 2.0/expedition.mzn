include "globals.mzn";

int: n; % number of objects
int: W; % capacity
array[1..n] of int: weight; % item weights
array[1..n] of int: value; % item values
int: num_cat; % categories
array[1..num_cat] of set of 1..n: categories; % item groups per category
set of 1..n: essential; % mandatory items
int: m; % m conflicts
array[1..m, 1..2] of int: conflicts; % items involved in the conflict

var set of 1..n: chosen; % optimal choice
var int: total_value;

output ["Total value: \(total_value)\nItems: \(chosen)"];

% ------------------- Write your solution here -------------------

