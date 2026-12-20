# Chapitre 2 – Script 2.1

import math

L = 1.0          # m
B_L = 1.0e-3     # m
g = 9.81         # m/s^2
B_g = 1.0e-4 * g # m/s^2

T = 2.0 * math.pi * math.sqrt(L / g)
B_rel = 0.5 * B_L / L + 0.5 * B_g / g

print(f"T = {T:.6f} s")  # Affiche : T = 2.006067 s
print(f"Majorant relatif = {B_rel:.2e}")  # Affiche : Majorant relatif = 5.50e-04
