# Chapitre 4 – Script 4.28 – Solution 4.10

import numpy as np
from scipy import linalg

if __name__ == "__main__":
    # Construction : matrice symétrique avec une valeur propre négative
    A = np.array([[2.0, 1.0, 0.0],
                  [1.0, 1.0, 0.0],
                  [0.0, 0.0, -1.0]])

    try:
        L = np.linalg.cholesky(A)
        print(L)  # Non atteint
    except np.linalg.LinAlgError:
        print("Cholesky impossible.")

    # Pour une matrice symétrique, une valeur propre négative exclut le caractère SDP.
    lam = np.linalg.eigvalsh(A)
    print(f"valeurs propres = {lam}")
    print(f"lambda_min = {np.min(lam):.3e}")

    # Cholesky peut réussir même si les deux triangles diffèrent.
    C = np.array([[2.0, 100.0], [0.0, 2.0]])
    L = np.linalg.cholesky(C)  # Seul le triangle inférieur est lu.
    defaut = np.linalg.norm(C - L @ L.T, np.inf)
    print(f"tableau non symétrique : ||C-L L.T||_inf = {defaut:.1f}")
