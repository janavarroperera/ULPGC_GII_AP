from utils import open_test_file, close_test_file, get_line, get_n_lines
from solve import solve

test_file = None  # Usar "test1.txt" unicamente para depuracion local.
input_source = open_test_file(test_file)
try:
    # Primera linea: numero de objetos y capacidad.
    num_items, capacity = map(int, get_line(input_source).split())
    # Siguientes N lineas: "valor peso" sin convertir (lo hace solve()).
    input_list = get_n_lines(input_source, num_items)

    greedy, single, best = solve(capacity, input_list)

    # Salida VPL: tres lineas con indices ordenados y valor total.
    for label, (indexes, value) in (("Densidad", greedy),
                                    ("Objeto", single),
                                    ("Mejor", best)):
        print(f"{label}: {sorted(indexes)} {value}")
finally:
    close_test_file(test_file, input_source)
