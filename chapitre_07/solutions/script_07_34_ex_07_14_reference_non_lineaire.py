# Chapitre 7 – Script 7.34 – Solution 7.14

from ch7_algorithmes import (
    euler_explicite, rk2_heun, rk4
)

import numpy as np
from scipy.integrate import solve_ivp


def f_non_lineaire(t, y, params=None):
    return -y**3 + np.sin(t)

references = []
for rtol in [1e-11, 1e-13]:
    sol = solve_ivp(f_non_lineaire, (0.0, 2.0), [1.0],
                    method="DOP853", rtol=rtol, atol=rtol*0.01)
    if not sol.success:
        raise RuntimeError(sol.message)
    references.append(sol.y[0, -1])
print(f"variation référence = {abs(references[1]-references[0]):.2e}")

for nom, methode in [("Euler", euler_explicite),
                     ("Heun", rk2_heun), ("RK4", rk4)]:
    erreurs = []
    for N in [80, 160, 320]:
        t = np.linspace(0.0, 2.0, N+1)
        y = methode(f_non_lineaire, t, 1.0)
        erreurs.append(abs(y[-1]-references[-1]))
    p = np.log2(np.array(erreurs[:-1])/erreurs[1:])
    print(f"{nom:5s} erreur fine={erreurs[-1]:.2e} ordres={p[0]:.3f}/{p[1]:.3f}")
