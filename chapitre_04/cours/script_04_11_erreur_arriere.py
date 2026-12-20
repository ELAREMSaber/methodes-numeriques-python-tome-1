# Chapitre 4 – Script 4.11

import numpy as np
from scipy import linalg


def diagnostics(A, x, b):
    r = b - A @ x
    nr = np.linalg.norm(r, np.inf)
    nb = np.linalg.norm(b, np.inf)
    denom = np.linalg.norm(A, np.inf) * np.linalg.norm(x, np.inf) + nb
    rr = nr / nb if nb > 0.0 else np.nan
    eta = nr / denom if denom > 0.0 else 0.0
    return rr, eta


A = np.array([[3., 1., 0.],
              [1., 4., 1.],
              [0., 1., 2.]])
b = np.array([1., 2., 0.])

for nom, x in (("NumPy", np.linalg.solve(A, b)),
               ("SciPy", linalg.solve(A, b))):
    rr, eta = diagnostics(A, x, b)
    print(f"{nom:5s}: x = {x}")
    print(f"       résidu relatif = {rr:.3e}, eta_A,b = {eta:.3e}")
