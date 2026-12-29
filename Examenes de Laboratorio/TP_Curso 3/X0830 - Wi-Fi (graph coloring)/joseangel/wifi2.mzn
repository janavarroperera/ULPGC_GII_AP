include "globals.mzn";

int: n;   % routers 1..n
int: m;   % pairs causing interference
int: K;   % available channels 1..K
int: cap; % max routers per channel
array[1..m, 1..2] of int: edges;
array[1..m] of int: sep;              % minimum channel spacing (pairs causing interference)
array[1..n] of set of int: forbidden; % forbidden channels per router

array[1..n] of var 1..K: channel;
var 1..K: top = max(channel);

% To ensure the channels are assigned in order
constraint value_precede_chain([c | c in 1..n], channel);

output ["Max Channel: \(top)\nChannel Asignation: \(channel)"];

% ---------------- Solve the exercise here ----------------

