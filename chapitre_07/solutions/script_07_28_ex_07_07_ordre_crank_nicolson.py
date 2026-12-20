# Chapitre 7 – Script 7.28 – Solution 7.7

from ch7_algorithmes import (
    solution_exacte
)

import numpy as np


def pas_cn(y_n, h, tol):
    cible = y_n - 0.5*h*y_n**3
    y = cible
    for k in range(21):
        G = y + 0.5*h*y**3 - cible
        if abs(G) <= tol*(1.0+abs(cible)):
            return y
        if k == 20:
            break
        y -= G/(1.0+1.5*h*y**2)
    raise RuntimeError("Newton n'a pas convergé")


def integrer_cn(T, h, tol):
    y = 1.0
    for _ in range(round(T/h)):
        y = pas_cn(y, h, tol)
    return y


hs = [0.1/(2**k) for k in range(7)]
for tol in [1e-12, 1e-6, 1e-3]:
    err = np.array([abs(integrer_cn(1.0, h, tol)-solution_exacte(1.0)) for h in hs])
    p = np.log2(err[:-1]/err[1:])
    print(f"tol={tol:.0e}  p_obs={np.array2string(p, precision=3)}")
