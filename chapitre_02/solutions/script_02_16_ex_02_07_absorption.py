# Chapitre 2 – Script 2.16 – Solution 2.7

import math


def somme_gauche(values):
    total = 0.0
    for value in values:
        total += value
    return total

values = [1.0e16] + [1.0] * 100_000 + [-1.0e16]
print(somme_gauche(values))
print(somme_gauche(sorted(values, key=abs)))
print(math.fsum(values))
