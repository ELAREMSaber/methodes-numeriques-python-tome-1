# Chapitre 4 – Script 4.2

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

import numpy as np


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


A = np.array([[0., 2., 1.],
              [1., 1., 0.],
              [2., 1., 1.]])
b = np.array([1., 2., 0.])
P, L, U = lu_pivot_partiel(A)
y = substitution_avant(L, P @ b)
x = substitution_arriere(U, y)

print(f"défaut PA-LU = {np.linalg.norm(P @ A - L @ U, np.inf):.3e}")
print(f"x = {x}")
print(f"résidu relatif = {np.linalg.norm(b - A @ x, np.inf) / np.linalg.norm(b, np.inf):.3e}")
