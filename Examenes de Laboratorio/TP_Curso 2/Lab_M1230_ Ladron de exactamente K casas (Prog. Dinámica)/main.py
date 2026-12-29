from utils import open_test_file, close_test_file, get_line
from solve import solve

test_file = None  # Para depuración local puede usarse "test1.txt".
source = open_test_file(test_file)
try:
    n, count = map(int, get_line(source).split())
    values = list(map(int, get_line(source).split()))
    result, chosen = solve(values, count)
    if result is None:
        print("IMPOSIBLE")
    else:
        print(f"beneficio={result}")
        print(f"seleccion={chosen}")
finally:
    close_test_file(test_file, source)
