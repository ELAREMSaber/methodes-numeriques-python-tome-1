# Chapitre 2 – Script 2.18 – Solution 2.9

import math


def phi_directe(x):
    return (1.0 - math.cos(x)) / x**2


def phi_stable(x):
    z = x / 2.0
    if z == 0.0:
        return 0.5
    return 0.5 * (math.sin(z) / z)**2

print("x         écart direct à 1/2   écart stable à 1/2")
for k in (2, 4, 6, 8, 10, 12):
    x = 10.0**(-k)
    print(f"{x:.0e}          {abs(phi_directe(x) - 0.5):.3e}"
          f"             {abs(phi_stable(x) - 0.5):.3e}")

print(f"phi_stable(1e-200) = {phi_stable(1e-200):.1f}")
