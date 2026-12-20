# Chapitre 6 – Script 6.8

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


ell = 0.160120454
amplitude = 78.0442 - T_amb
T_mod = T_amb + amplitude * np.exp(-x / ell)

q_ref = k * (T_mod[1:-1] - T_amb) / ell
q_mod_h = -k * derivee_3pts_nonuniforme(x, T_mod)
print("x (m)   schéma   données    total  (W/m^2)")
for xi, qr, qh, qm in zip(x[1:-1], q_ref, q_mod_h, q):
    print(f"{xi:.2f} {qh-qr:+8.2f} {qm-qh:+8.2f} {qm-qr:+8.2f}")

facteur = rho * cp * A
h = np.diff(x)
m = (x[1:] + x[:-1]) / 2
courbure = amplitude * np.exp(-m / ell) / ell**2
estimation = facteur * np.sum(h**3 * courbure) / 12
E_ref = facteur * ell * (T_mod[0] - T_mod[-1])
E_mod_h = facteur * trapezes_tabules(x, T_mod - T_amb)
print(f"estimation       = {estimation:.2f} J")
print(f"quadrature       = {E_mod_h - E_ref:.2f} J")
print(f"données - modèle = {E - E_mod_h:.2f} J")
print(f"écart total      = {E - E_ref:.2f} J")

# Sortie de référence :
# x (m)   schéma   données    total  (W/m^2)
# 0.10   +70.32   +24.86   +95.18
# 0.18   +71.84   -28.95   +42.89
# 0.26   +52.98    +7.74   +60.72
# 0.36   +15.99   -25.75    -9.76
# estimation       = 40.60 J
# quadrature       = 40.87 J
# données - modèle = 0.78 J
# écart total      = 41.64 J
