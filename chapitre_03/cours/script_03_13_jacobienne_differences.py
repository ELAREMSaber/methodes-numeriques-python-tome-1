# Chapitre 3 – Script 3.13

import numpy as np

def jacobienne_df(F, x, h=1e-6):
    x = np.array(x, dtype=float)
    if not (0 < h < np.inf):
        raise ValueError("Le pas doit être positif et fini.")
    F0 = F(x)
    n = x.size
    J = np.zeros((n, n))

    for j in range(n):
        xp = x.copy()
        xp[j] += h
        if xp[j] == x[j]:
            raise ValueError("Perturbation non représentable.")
        pas = xp[j] - x[j]  # incrément effectivement représenté
        J[:, j] = (F(xp) - F0) / pas

    return J
