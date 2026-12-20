# Chapitre 4 – Script 4.3

import numpy as np


def cholesky(A):
    """Construire L triangulaire inférieure telle que A = L @ L.T."""
    A = np.asarray(A, dtype=float)
    n = len(A)
    L = np.zeros((n, n))

    for j in range(n):
        # 1. Retirer de A[j, j] la contribution des colonnes précédentes.
        s = 0.0
        for k in range(j):
            s += L[j, k] * L[j, k]
        d = A[j, j] - s

        # 2. Calculer le coefficient diagonal positif de la colonne j.
        if d <= 0.0 or not np.isfinite(d):
            raise np.linalg.LinAlgError(
                "Pivot de Cholesky non positif ou non fini"
            )
        L[j, j] = np.sqrt(d)

        # 3. Compléter la colonne j sous la diagonale.
        for i in range(j + 1, n):
            s = 0.0
            for k in range(j):
                s += L[i, k] * L[j, k]
            L[i, j] = (A[i, j] - s) / L[j, j]

    return L
