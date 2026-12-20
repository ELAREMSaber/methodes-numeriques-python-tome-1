# Chapitre 3 – Script 3.10

import math

x = 1.5
x_ref = math.sqrt(2.0)
erreurs = []
for j in range(4):
    erreurs.append(abs(x - x_ref))
    x = 0.5 * (x + 2.0 / x)
for j in range(3):
    print(f"{j} {erreurs[j]:.3e} "
          f"{erreurs[j + 1] / erreurs[j]**2:.6f}")
