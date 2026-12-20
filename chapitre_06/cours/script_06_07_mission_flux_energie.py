# Chapitre 6 – Script 6.7

import numpy as np

x = np.array([0.05, 0.10, 0.18, 0.26, 0.36, 0.40])   # m
T = np.array([63.0801, 51.8687, 40.2759,
              33.2205, 27.8124, 26.6454])            # degC

k = 15.0          # W / (m K)
rho = 7800.0      # kg / m**3
cp = 500.0        # J / (kg K)
A = 1.0e-4        # m**2
T_amb = 22.0181   # degC


def derivee_3pts_nonuniforme(x, y):
    d = np.empty(len(x) - 2)
    for i in range(1, len(x) - 1):
        hm = x[i] - x[i - 1]
        hp = x[i + 1] - x[i]
        # Pentes à gauche et à droite, puis moyenne pondérée.
        gauche = (y[i] - y[i - 1]) / hm
        droite = (y[i + 1] - y[i]) / hp
        d[i - 1] = (hp * gauche + hm * droite) / (hm + hp)
    return d


def trapezes_tabules(x, y):
    total = 0.0
    for i in range(len(x) - 1):
        largeur = x[i + 1] - x[i]
        total += largeur * (y[i] + y[i + 1]) / 2.0
    return total


dTdx = derivee_3pts_nonuniforme(x, T)
q = -k * dTdx
E = rho * cp * A * trapezes_tabules(x, T - T_amb)

print("x (m)   q (W/m^2)")
for xi, qi in zip(x[1:-1], q):
    print(f"{xi:4.2f}     {qi:8.1f}")
print(f"énergie = {E:.1f} J")

# Sortie de référence :
# x (m)   q (W/m^2)
# 0.10       2905.8
# 0.18       1748.3
# 0.26       1095.5
# 0.36        544.4
# énergie = 2314.2 J
