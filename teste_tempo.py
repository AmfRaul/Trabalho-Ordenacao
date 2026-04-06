import time
import random

def testar(algoritmo, tamanho):
    arr = [random.randint(0, 10000) for _ in range(tamanho)]

    inicio = time.time()
    algoritmo(arr)
    fim = time.time()

    return fim - inicio
