# Chapitre 7 – Script 7.35 – Solution 7.16

import numpy as np
from scipy.integrate import solve_ivp


def reference(t):
    return 1.2*np.exp(-2*t) + 0.2*(2*np.sin(t)-np.cos(t))


def calcul(coefficient, points):
    def f(t, y):
        return -coefficient*y + np.sin(t)
    sol = solve_ivp(f, (0.0, 5.0), [1.0], method="DOP853",
                    rtol=1e-10, atol=1e-12, t_eval=np.linspace(0.0, 5.0, points))
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.y[0,-1]


def accepte(valeur, ref, rtol=1e-10, atol=1e-12):
    return abs(valeur-ref) <= atol + rtol*abs(ref)


ref = reference(5.0)
for points in [101, 103]:
    ok = accepte(calcul(2.0, points), ref)
    temoin = accepte(calcul(2.01, points), ref)
    print(f"{points} points : modèle accepté={ok}, témoin accepté={temoin}")
    if not ok or temoin:
        raise AssertionError("Échec du test de non-régression.")
