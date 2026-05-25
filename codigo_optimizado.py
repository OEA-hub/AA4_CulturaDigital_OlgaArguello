import time
import math
import numpy as np

inicio = time.time()

def es_primo(n):
    if n < 2:
        return False

    for i in range(2, int(math.sqrt(n)) + 1):
        if n % i == 0:
            return False

    return True

numeros = np.arange(1, 100000)

primos = [n for n in numeros if es_primo(n)]

fin = time.time()

print("Cantidad de primos:", len(primos))
print("Tiempo optimizado:", fin - inicio)