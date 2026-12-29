
import numpy as np

def solve_tabulation(items, capacity):
    taken = []
    table = np.zeros((len(items)+1,capacity+1), dtype=int)
    # print(items)

    def fill_table():
        for i in range(1, len(items)+1):
            peso = items[i-1].weight
            valor = items[i-1].value
            for w in range(capacity+1):
                if peso <= w:
                    table[i][w] = max(table[i-1][w],                    #no cojo el item
                                       table[i-1][w - peso] + valor)    #cojo el item
                else:
                    table[i][w] = table[i-1][w]
        return

    def fill_taken():
        return

    fill_table()
    fill_taken()
    print(table)
    return table[-1][-1], taken



def solve_memoization(items, capacity):
    taken = []
    mem={}

    def t(n,w):
        # Primera fase: Calculamos la recurrencia guardando en
        # el diccionario la solución optima de cada subproblema.
        #   Aviso: Para resolver este ejercicio no es valido
        #          utilizar el soporte de @functools
        # ...
        return 0

    def fill_taken():
        # Segunda fase: Rellenamos la lista 'taken' con el
        # indice de los items elegidos.
        # ...

        return

    n = len(items)-1

    max_benefit = t(n,capacity)
    fill_taken()

    return 0, taken
    