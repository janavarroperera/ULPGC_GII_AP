# solve_vpl.py — Plantilla para el estudiante
#
# Implementa la función solve_knapsack(values, B) usando Programación Dinámica.
#
# RECUERDA:
#   - No se pueden robar casas adyacentes.
#   - Se busca un beneficio máximo que NO supere B.
#   - Debes devolver también la lista de casas robadas.


from typing import List, Tuple


def solve_knapsack(values: List[int], B: int) -> Tuple[int, List[int]]:
    """
    Resuelve el problema del ladrón de casas con objetivo máximo B.

    Parámetros:
        values: lista de beneficios de cada casa (v[i]).
        B: beneficio objetivo máximo.

    Devuelve:
        (best_value, houses) donde:
          - best_value es el beneficio máximo <= B que se puede conseguir
            sin robar casas adyacentes.
          - houses es la lista (ordenada) de índices de las casas robadas.
    """

    return
