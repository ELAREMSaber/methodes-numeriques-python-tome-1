# Chapitre 2 – Script 2.25 – Solution 2.15

import math


def premiere_occurrence(lam, tol=1e-4):
    x = 1.0
    k_dx = k_r = None
    for k in range(1, 200_001):
        r = x - math.cos(x)
        x_new = x - lam * r
        dx = abs(x_new - x)
        r_new = abs(x_new - math.cos(x_new))
        if k_dx is None and dx <= tol:
            k_dx = (k, x_new, r_new)
        if k_r is None and r_new <= tol:
            k_r = (k, x_new, r_new)
        if k_dx is not None and k_r is not None:
            return k_dx, k_r
        x = x_new
    raise RuntimeError("Critères non atteints en 200000 étapes.")

for lam in (1e-4, 0.5):
    par_increment, par_residu = premiere_occurrence(lam)
    print(f"lambda = {lam:g}")
    print("critère          k       x_k           |f(x_k)|")
    for nom, resultat in (("incrément", par_increment),
                          ("résidu", par_residu)):
        k, x, residu = resultat
        print(f"{nom:10s}  {k:6d}   {x:.10f}   {residu:.3e}")
