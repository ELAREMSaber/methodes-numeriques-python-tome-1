# Chapitre 3 – Script 3.6

import math

def f_cos(x):
    return math.cos(x) - x

def newton_scalaire(f, df, x0, tol_f=1e-12, max_iter=50):
    if not 0 < tol_f < math.inf:
        raise ValueError("La tolérance doit être positive et finie.")
    x = x0
    for k in range(max_iter + 1):
        if not math.isfinite(x):
            raise ValueError("Abscisse non finie dans Newton.")
        fx = f(x)
        if not math.isfinite(fx):
            raise ValueError("Évaluation non finie.")
        if abs(fx) <= tol_f:
            return x, k
        if k == max_iter:
            break
        dfx = df(x)
        if not math.isfinite(dfx):
            raise ValueError("Dérivée non finie.")
        # Tester une division impossible, pas une convergence.
        if dfx == 0.0:
            raise ZeroDivisionError("Dérivée calculée nulle.")
        x = x - fx / dfx
    raise RuntimeError("Nombre maximal d'itérations atteint.")



def df(x):
    return -math.sin(x) - 1.0


f = f_cos
x, k = newton_scalaire(f, df, 0.5)
print(f"x = {x:.12f}")
print(f"itérations = {k}, |f(x)| = {abs(f(x)):.2e}")
