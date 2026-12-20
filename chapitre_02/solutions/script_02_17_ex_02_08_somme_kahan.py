# Chapitre 2 – Script 2.17 – Solution 2.8

import math


def somme_gauche(values):
    total = 0.0
    for value in values:
        total += value
    return total


def somme_kahan(values):
    total = 0.0
    correction = 0.0
    for value in values:
        y = value - correction
        t = total + y
        correction = (t - total) - y
        total = t
    return total

values = [1.0e16] + [1.0] * 100_000 + [-1.0e16]
harm = [1.0 / k for k in range(1, 200_001)]
trois_termes = [1.0e16, 1.0, -1.0e16]

for nom, termes in (("absorption", values), ("harmonique", harm),
                    ("trois termes", trois_termes)):
    print(nom)
    print(f"  naïve = {somme_gauche(termes):.15f}")
    print(f"  Kahan = {somme_kahan(termes):.15f}")
    print(f"  fsum  = {math.fsum(termes):.15f}")
