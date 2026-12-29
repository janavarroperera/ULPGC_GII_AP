from utils import open_test_file, close_test_file, get_line, get_n_lines
from solve import solve

test_file = None  # Usar "test1.txt" unicamente para depuracion local.
input_source = open_test_file(test_file)
try:
    # Primera linea: numero de objetos y capacidad.
    num_items, capacity = map(int, get_line(input_source).split())
    # Siguientes N lineas: "valor peso" o "valor peso *" sin convertir.
    input_list = get_n_lines(input_source, num_items)

    solution, total_value = solve(capacity, input_list)

    # Salida VPL: IMPOSIBLE si no caben los obligatorios; si no, la seleccion.
    if solution is None:
        print("IMPOSIBLE")
    else:
        print(f"{sorted(solution)} {total_value}")
finally:
    close_test_file(test_file, input_source)
