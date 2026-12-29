# Routine used in my_tests.py to read input-data from a string!
def from_data_to_items(input_data):
    lines = input_data.split('\n')

    first_line = lines[0].split()
    from_value = int(first_line[0])
    to_value   = int(first_line[1])
    step       = int(first_line[2])

    return from_value, to_value, step