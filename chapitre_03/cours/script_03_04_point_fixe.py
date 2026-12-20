# Chapitre 3 – Script 3.4

import math

def f_cos(x):
    return math.cos(x) - x

def point_fixe(g, x0, q, tol_x=1e-10, max_iter=200):
    """q majore |g'| sur l'intervalle invariant contenant x0."""
    if not (0 <= q < 1 and 0 < tol_x < math.inf):
        raise ValueError("Exiger 0 <= q < 1 et une tolérance positive finie.")
    x = x0
    for k in range(1, max_iter + 1):
        xn = g(x)
        if not math.isfinite(xn):
            raise ValueError("Évaluation non finie.")
        # Borne théorique issue du théorème de contraction.
        borne = q / (1 - q) * abs(xn - x)
        if borne <= tol_x:
            return xn, borne, k
        x = xn
    raise RuntimeError("Nombre maximal d'itérations atteint.")



f = f_cos
q = math.sin(1.0)       # majore |g'(x)| pour g(x)=cos(x) sur [0,1]
x, borne, k = point_fixe(math.cos, 0.5, q)

print(f"x = {x:.12f}")
print(f"borne de contraction = {borne:.2e}")
print(f"itérations = {k}, |f(x)| = {abs(f(x)):.2e}")
