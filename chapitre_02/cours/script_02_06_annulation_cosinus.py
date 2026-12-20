# Chapitre 2 – Script 2.6

import math


def phi_directe(x):
    return (1.0 - math.cos(x)) / x**2


def phi_stable(x):
    z = x / 2.0
    if z == 0.0:  # Prolongement, y compris si x/2 est arrondi à zéro.
        return 0.5
    return 0.5 * (math.sin(z) / z)**2

print("x          formule directe   formule stable")
for x in (1e-3, 1e-6, 1e-8, 1e-10):
    print(f"{x:.0e}     {phi_directe(x):.12f}    {phi_stable(x):.12f}")
