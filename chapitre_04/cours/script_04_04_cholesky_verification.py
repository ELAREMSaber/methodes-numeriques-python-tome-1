# Chapitre 4 – Script 4.4

import numpy as np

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

A = np.array([[4., 2., 2.],
              [2., 5., 3.],
              [2., 3., 6.]])
b = np.array([14., 21., 26.])

# 1. Factoriser A une seule fois : A = L L^T.
L = cholesky(A)

# 2. Descendre dans L y = b, puis remonter dans L^T x = y.
y = substitution_avant(L, b)
x = substitution_arriere(L.T, y)

# 3. Contrôler avec A et b, et non les seuls facteurs.
defaut = np.linalg.norm(A - L @ L.T, np.inf)
defaut /= np.linalg.norm(A, np.inf)
residu = np.linalg.norm(b - A @ x, np.inf)
residu /= np.linalg.norm(b, np.inf)

print("L =")
print(L)
print(f"y = {y}")
print(f"x = {x}")
print(f"défaut relatif de factorisation = {defaut:.3e}")
print(f"résidu relatif = {residu:.3e}")
