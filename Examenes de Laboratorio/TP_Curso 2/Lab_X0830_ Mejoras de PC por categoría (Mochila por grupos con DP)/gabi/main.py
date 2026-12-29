from utils import open_test_file, close_test_file, get_line, get_n_lines
from solve import solve

test_file = None  # Usar "test1.txt" unicamente para depuracion local.
input_source = open_test_file(test_file)
try:
    # Primera linea: numero de categorias y presupuesto.
    num_groups, budget = map(int, get_line(input_source).split())
    # Cada categoria: una linea con M seguida de M lineas "mejora coste".
    groups = []
    for _ in range(num_groups):
        num_options = int(get_line(input_source))
        groups.append([tuple(map(int, line.split()))
                       for line in get_n_lines(input_source, num_options)])

    gain, selection = solve(budget, groups)

    print(f"rendimiento={gain}")
    print(f"eleccion={selection}")
finally:
    close_test_file(test_file, input_source)
