# Chapitre 5 – Script 5.3

import numpy as np
from scipy.interpolate import BarycentricInterpolator

def f(x):
    return 1 / (1 + 25*x**2)

def lebesgue(x, z):
    L = BarycentricInterpolator(x, np.eye(x.size), rng=0)
    return np.abs(L(z)).sum(axis=1).max()

z = np.linspace(-1, 1, 20001)
exact = f(z)
for n in range(4, 33, 4):
    x = np.linspace(-1, 1, n + 1)
    k = np.arange(n + 1)
    u = np.cos((2*k + 1)*np.pi / (2*n + 2))
    p = BarycentricInterpolator(x, f(x), rng=0)
    q = BarycentricInterpolator(u, f(u), rng=0)
    valeurs = p(z), q(z), np.interp(z, x, f(x))
    a, b, c = [np.max(np.abs(v - exact)) for v in valeurs]
    assert c <= 25/n**2 + 1e-13
    print(f"{n:2d}  {a:.4e}  {b:.4e}  {c:.4e}  "
          f"{lebesgue(x, z):.3e}  {lebesgue(u, z):.3f}")
# n   Erreurs sur la grille                 Lebesgue
# 12  3.6634e+00  6.9216e-02  6.5048e-02  8.932e+01  2.596
# 16  1.4394e+01  3.2614e-02  5.3552e-02  9.345e+02  2.766
# 20  5.9822e+01  1.5334e-02  4.1834e-02  1.099e+04  2.901
