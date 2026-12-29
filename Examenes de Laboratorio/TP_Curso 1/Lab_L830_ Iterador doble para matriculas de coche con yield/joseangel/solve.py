# Utilizando yield programa un iterador para resolver problemas
# mediante la estrategia de fuerza bruta donde el dominio
# de cada posicion tiene solo unos valores concretos.
#
# En este ejercicio se generan matriculas de coche 
# (4 numeros seguidos de 3 letras) combinando DOS iteradores:
#   - My_Iterator genera las combinaciones de numeros
#   - otro My_Iterator genera las combinaciones de letras
# Plate_Iterator combina ambos con yield.

class My_Iterator:

    def __init__(self, num_positions, value_lists):
        # Store configuration
        self.num_positions = num_positions
        self.value_lists = value_lists

    def next(self):

        # Implementar usando yield

        # Debe producir cada combinacion como una lista
        # en el orden de bucles anidados (la ultima posicion
        # varia mas rapido)
        pass


class Plate_Iterator:

    def __init__(self, num_digits, digit_values, num_letters, letter_values):
        # Construir dos My_Iterator: uno para numeros y otro para letras
        pass

    def next(self):

        # Implementar usando yield combinando los dos iteradores:
        # para cada combinacion de numeros, recorrer todas las
        # combinaciones de letras y emitir la matricula "NNNNLLL"
        pass
