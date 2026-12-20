# Chapitre 3 – Script 3.21 – Solution 3.15

import numpy as np

racines = np.array([
    1.0, -0.5 + 0.5j * np.sqrt(3), -0.5 - 0.5j * np.sqrt(3)])


def classer_racine(z0, max_iter=50, ftol=1e-10, xtol=1e-8):
    if (not isinstance(max_iter, int) or max_iter < 0
            or not np.isfinite([ftol, xtol]).all()
            or ftol <= 0 or xtol <= 0):
        raise ValueError("Budget ou tolérances invalides.")
    z = np.complex128(z0)
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        for j in range(max_iter + 1):
            p = z**3 - 1
            if not np.isfinite(z) or not np.isfinite(p):
                return -3  # Incident arithmétique.
            distances = np.abs(z - racines)
            k = int(np.argmin(distances))
            if abs(p) <= ftol and distances[k] <= xtol:
                return k
            if z == 0:
                return -2  # Dérivée exactement nulle, résidu non nul.
            if j == max_iter:
                return -1  # Budget épuisé, sans conclusion asymptotique.
            derivee = 3 * z*z
            if derivee == 0 or not np.isfinite(derivee):
                return -3
            zn = z - p / derivee
            if zn == z:
                return -1  # Stagnation sans satisfaire les critères.
            z = zn
    return -1


grille = np.linspace(-1.5, 1.5, 101)
bassins = np.array([[classer_racine(x + 1j*y) for x in grille]
                  for y in grille])
codes, effectifs = np.unique(bassins, return_counts=True)
bilan = {int(k): int(v) for k, v in zip(codes, effectifs)}
print(bilan)  # Affiche : {-2: 1, 0: 3536, 1: 3332, 2: 3332}
