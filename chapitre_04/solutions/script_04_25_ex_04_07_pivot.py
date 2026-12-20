# Chapitre 4 – Script 4.25 – Solution 4.7

def tableau_reel(x):
    return np.asarray(x, dtype=float)

def verifier_systeme(A, b, carree=True):
    A, b = tableau_reel(A), tableau_reel(b)
    if A.ndim != 2 or b.shape != (A.shape[0],):
        raise ValueError("Dimensions incompatibles")
    if carree and A.shape[0] != A.shape[1]:
        raise ValueError("Matrice carrée requise")
    return A, b

def substitution_avant(L, b):
    n = len(b)
    x = np.zeros(n)
    for i in range(n):
        # Les composantes d'indice j < i sont déjà connues.
        somme = 0.0
        for j in range(i):
            somme += L[i, j] * x[j]
        x[i] = (b[i] - somme) / L[i, i]
    return x

def substitution_arriere(U, b):
    n = len(b)
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        # Les composantes d'indice j > i sont déjà connues.
        somme = 0.0
        for j in range(i + 1, n):
            somme += U[i, j] * x[j]
        x[i] = (b[i] - somme) / U[i, i]
    return x

def lu_pivot_partiel(A):
    U = A.astype(float).copy()
    n = len(A)
    L, P = np.eye(n), np.eye(n)

    for k in range(n - 1):
        # 1. Choisir le plus grand pivot disponible dans la colonne k.
        p = k + np.argmax(np.abs(U[k:, k]))
        if U[p, k] == 0.0:
            raise np.linalg.LinAlgError("Pivot nul dans la factorisation")

        # 2. Placer le pivot sur la diagonale.
        if p != k:
            U[[k, p]] = U[[p, k]]
            P[[k, p]] = P[[p, k]]
            L[[k, p], :k] = L[[p, k], :k]

        # 3. Éliminer les coefficients situés sous le pivot.
        for i in range(k + 1, n):
            L[i, k] = U[i, k] / U[k, k]
            U[i, k+1:] -= L[i, k] * U[k, k+1:]
            U[i, k] = 0.0

    if U[-1, -1] == 0.0:
        raise np.linalg.LinAlgError("Pivot nul dans la factorisation")

    return P, L, U

import numpy as np


def gauss_sans_pivot(A, b):
    """Élimination sans pivotage : destinée ici à montrer ses limites."""
    A, b = verifier_systeme(A, b)
    U, c = A.copy(), b.copy()
    with np.errstate(over="raise", invalid="raise", divide="raise"):
        for k in range(b.size - 1):
            if U[k, k] == 0.0:
                raise np.linalg.LinAlgError("Pivot calculé nul.")
            for i in range(k + 1, b.size):
                m = U[i, k] / U[k, k]
                U[i, k+1:] -= m * U[k, k+1:]
                # Appliquer au second membre la même opération que sur la ligne de matrice.
                c[i] -= m * c[k]
                U[i, k] = 0.0
    if U[-1, -1] == 0.0:
        raise np.linalg.LinAlgError("Dernier pivot calculé nul.")
    return substitution_arriere(U, c)


def gauss_pivot_partiel(A, b):
    A, b = verifier_systeme(A, b)
    P, L, U = lu_pivot_partiel(A)
    return substitution_arriere(U, substitution_avant(L, P @ b))

if __name__ == "__main__":
    A = np.array([[0.0, 1.0, 1.0],
                  [1.0, 1.0, 0.0],
                  [2.0, 1.0, 1.0]])
    b = np.array([1.0, 2.0, 0.0])

    # Le pivot initial nul est un échec attendu de l'algorithme sans permutation.
    try:
        x = gauss_sans_pivot(A, b)
    except (ValueError, np.linalg.LinAlgError) as e:
        print(e)

    x = gauss_pivot_partiel(A, b)
    r = b - A @ x
    nr = np.linalg.norm(r, 2)
    eta = nr / (np.linalg.norm(A, 2) * np.linalg.norm(x, 2)
                + np.linalg.norm(b, 2))
    x_ref = np.linalg.solve(A, b)
    print(f"solution avec pivotage = {x}")
    print(f"écart avec np.linalg.solve = {np.linalg.norm(x - x_ref, 2):.3e}")
    print(f"résidu relatif = {np.linalg.norm(r, 2) / np.linalg.norm(b, 2):.3e}")
    print(f"eta_A,b = {eta:.3e}")

    # Un pivot non nul peut lui aussi être numériquement défavorable.
    A_petit = np.array([[1e-20, 1.0], [1.0, 1.0]])
    b_petit = np.array([1.0, 2.0])
    xs = gauss_sans_pivot(A_petit, b_petit)
    xp = gauss_pivot_partiel(A_petit, b_petit)
    print(f"petit pivot, sans permutation = {xs}")
    print(f"petit pivot, avec permutation = {xp}")
