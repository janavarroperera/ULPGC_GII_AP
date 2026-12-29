from utils import open_test_file, close_test_file, get_line
from solve import Plate_Iterator

TEST_FILE = None  # Cambiar a "test1.txt" para pruebas locales

inp = open_test_file(TEST_FILE)

# --- Parte numerica: 4 posiciones ---
num_digits = int(get_line(inp).split()[0])

digit_values = []
for _ in range(num_digits):
    line = get_line(inp).split()
    int_values = [int(value) for value in line]
    digit_values.append(int_values)

# --- Parte de letras: 3 posiciones ---
num_letters = int(get_line(inp).split()[0])

letter_values = []
for _ in range(num_letters):
    line = get_line(inp).split()
    letter_values.append(line)  # se mantienen como cadenas

# --- Iterador combinado de matricula ---
obj = Plate_Iterator(num_digits, digit_values, num_letters, letter_values)
for plate in obj.next():
    print(plate)

close_test_file(TEST_FILE, inp)
