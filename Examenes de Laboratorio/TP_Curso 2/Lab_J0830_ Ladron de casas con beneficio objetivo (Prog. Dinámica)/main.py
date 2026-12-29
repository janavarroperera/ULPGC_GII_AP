from utils import open_test_file, close_test_file, get_line
from solve import *

# Para depuración local, p.ej. "test1.txt"
TEST_FILE = None


inp = open_test_file(TEST_FILE)

first = get_line(inp)
parts = first.strip().split()

n = int(parts[0])
B = int(parts[1])

# Leemos los beneficios v1..vn (pueden venir en una o varias líneas)
values = []
while len(values) < n:
    line = get_line(inp)
    values.extend(map(int, line.strip().split()))

best, houses = solve_knapsack(values, B)

# Línea 1: beneficio máximo (<= B)
print(best)

# Línea 2: lista de índices de casas robadas (1..n) en orden creciente
if houses:
    print(" ".join(str(h) for h in houses))
else:
    print()

close_test_file(TEST_FILE, inp)

