# Chapitre 4 – Script 4.18

import numpy as np


def tableau_reel(x):
    return np.asarray(x, dtype=float)


def verifier_systeme(A, b, carree=True):
    A, b = tableau_reel(A), tableau_reel(b)
    if A.ndim != 2 or b.shape != (A.shape[0],):
        raise ValueError("Dimensions incompatibles")
    if carree and A.shape[0] != A.shape[1]:
        raise ValueError("Matrice carrée requise")
    return A, b


def norme2(v):
    return float(np.linalg.norm(v, 2))
