from typing import List, Tuple

def solve_house_robber(values: List[int]) -> Tuple[int, List[int]]:
    """
    Variante del ladrón de casas con salto por alarma:
    Si robas la casa i, debes saltarte las dos siguientes (i-1 e i-2), 
    es decir, solo puedes sumar lo mejor de i-3.

    Recibe la lista `values` con los valores de las casas.
    Devuelve: (max_benefit, houses_1_based)
    """

    max_benefit = 0 # mejor beneficio
    houses = [] # lista de casas robadas 

    return max_benefit, houses
