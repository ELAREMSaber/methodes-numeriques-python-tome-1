# Chapitre 4 – Script 4.1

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


L = np.array([[2., 0., 0.],
              [1., 3., 0.],
              [4., -2., 1.]])
b = L @ np.ones(3)
print(f"avant   : {substitution_avant(L, b)}")

U = np.array([[2., 1., -1.],
              [0., 3.,  2.],
              [0., 0.,  1.]])
x_ref = np.array([-1., 1., 1.])
b = U @ x_ref
print(f"arrière : {substitution_arriere(U, b)}")
