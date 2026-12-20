# Chapitre 2 – Script 2.7

import math

a, b, c = 1.0, 1.0e8, 1.0
delta = b*b - 4.0*a*c
s = math.sqrt(delta)

x_direct = ((-b + s) / (2*a), (-b - s) / (2*a))
q = -0.5 * (b + math.copysign(s, b))
x_stable = (q / a, c / q)

print("méthode    racine proche de 0   autre racine")
print(f"directe    {x_direct[0]: .8e}    {x_direct[1]: .8e}")
print(f"stable     {x_stable[1]: .8e}    {x_stable[0]: .8e}")
