# Chapitre 3 – Script 3.17 – Solution 3.5

import numpy as np

import math

def secante(f, x0, x1, tol_f=1e-12, max_iter=100):
    if not 0 < tol_f < math.inf:
        raise ValueError("La tolérance doit être positive et finie.")
    if not (math.isfinite(x0) and math.isfinite(x1)):
        raise ValueError("Abscisses initiales non finies.")
    f0, f1 = f(x0), f(x1)
    if not (math.isfinite(f0) and math.isfinite(f1)):
        raise ValueError("Évaluations initiales non finies.")
    if abs(f0) <= tol_f:
        return x0, 0
    if abs(f1) <= tol_f:
        return x1, 0
    for k in range(1, max_iter + 1):
        # Dénominateur calculé nul : ce n'est pas un critère d'arrêt.
        if f1 == f0:
            raise ZeroDivisionError("Sécante dégénérée.")
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        if not math.isfinite(x2):
            raise ValueError("Abscisse non finie dans la sécante.")
        f2 = f(x2)
        if not math.isfinite(f2):
            raise ValueError("Évaluation non finie.")
        if abs(f2) <= tol_f:
            return x2, k
        x0, f0 = x1, f1
        x1, f1 = x2, f2
    raise RuntimeError("Nombre maximal d'itérations atteint.")

x, k = secante(lambda t: np.exp(t) - 2.0, 0.0, 1.0)
print(f"x = {x:.12f}")
print(f"itérations = {k}")
print(f"écart à ln(2) = {abs(x - np.log(2)):.2e}")
