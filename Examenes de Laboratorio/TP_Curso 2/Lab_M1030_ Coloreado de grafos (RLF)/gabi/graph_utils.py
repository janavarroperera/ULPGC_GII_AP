from utils import open_test_file, close_test_file, get_line, get_n_lines
from graph_utils import build_graph
from solve import solve_rlf_graph_coloring

# set to a filename like "test1.txt" for local redirection
test_file = None
input_source = open_test_file(test_file)

first_line = get_line(input_source).split()
num_nodes  = int(first_line[0])
num_edges  = int(first_line[1])

edges_list = [tuple(map(int, line.split()))
              for line in get_n_lines(input_source, num_edges)]

graph = build_graph(num_nodes, edges_list)

colors = solve_rlf_graph_coloring(graph)
print(colors)

close_test_file(test_file, input_source)
