# Chapitre 5 – Script 5.1

import numpy as np

def affine(x, y, z):
    x, y = np.asarray(x, float), np.asarray(y, float)
    if x.ndim != 1 or x.size < 2 or x.shape != y.shape:
        raise ValueError("Dimensions incompatibles")
    if not (np.isfinite(x).all() and np.isfinite(y).all()):
        raise ValueError("Donnée non finie")
    if not np.all(np.diff(x) > 0):
        raise ValueError("Abscisses non strictement croissantes")
    if np.ndim(z) != 0:
        raise ValueError("Abscisse scalaire attendue")
    if not x[0] <= z <= x[-1]:
        raise ValueError("Hors du domaine mesuré")
    return np.interp(z, x, y)

x = np.array([0.05, 0.10, 0.26, 0.36])
y = np.array([63.0801, 51.8687, 33.2205, 27.8124])
z = 0.18
assert abs(affine(x, 2*x + 3, z) - (2*z + 3)) < 1e-14
print(f"{affine(x, y, z):.4f}")  # 42.5446
