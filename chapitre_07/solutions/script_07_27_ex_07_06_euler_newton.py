# Chapitre 7 – Script 7.27 – Solution 7.6

import numpy as np


def solution_exacte(t):
    return 1.0/np.sqrt(1.0+2.0*t)


def pas_euler_implicite(y_n, h, tol):
    y = y_n                         # initialisation de Newton
    for k in range(21):
        G = y + h*y**3 - y_n
        if abs(G) <= tol*(1.0+abs(y_n)):
            return y, k
        if k == 20:
            break
        correction = -G/(1.0+3.0*h*y**2)
        y += correction
        if abs(correction) <= np.finfo(float).eps*max(1.0, abs(y)):
            residu = y + h*y**3 - y_n
            if abs(residu) <= tol*(1.0+abs(y_n)):
                return y, k+1
            raise RuntimeError("Newton stagne sans satisfaire le critère de résidu.")
    raise RuntimeError("Newton n'a pas convergé")


def integrer(T, h, tol):
    N = round(T/h)
    y, iterations = 1.0, []
    for _ in range(N):
        y, k = pas_euler_implicite(y, h, tol)
        iterations.append(k)
    return y, np.mean(iterations)


for tol in [1e-4, 1e-8, 1e-12]:
    yT, it_moy = integrer(1.0, 0.05, tol)
    print(f"tol={tol:.0e}  erreur(T)={abs(yT-solution_exacte(1.0)):.3e}  "
          f"it_moy={it_moy:.2f}")
