from solve    import *
from my_tests import *

# Check my tests
tests = My_Tests()
tests.test_from_data_to_item()
tests.test_1()
# ..                 # Add more tests as you consider convenient

first_line = input().split()
from_value = int(first_line[0])
to_value   = int(first_line[1])
step       = int(first_line[2])

for i in range(from_value, to_value+1, step):
    print(solve(i,to_value), end=' ')
print('')
