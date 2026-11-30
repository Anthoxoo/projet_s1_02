import time
from math import isqrt


def Premier_V3(n):
    """Teste 2, puis les impairs de 3 à racine(n) inclus.
    Retourne (est_premier, nb_iterations).
    """
    nb_ops = 0

    if n < 2:
        return False, nb_ops
    if n == 2:
        return True, nb_ops
    if n % 2 == 0:
        return False, nb_ops

    for d in range(3, isqrt(n) + 1, 2):
        nb_ops += 1
        if n % d == 0:
            return False, nb_ops

    return True, nb_ops


t1 = time.time()
Premier_V3(2305843009213693951)
t2 = time.time()
t3 = t2 - t1
print(t3)
