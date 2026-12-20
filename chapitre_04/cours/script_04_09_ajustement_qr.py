# Chapitre 4 – Script 4.9

import numpy as np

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

def qr_householder(A):
    R = np.array(A, dtype=float, copy=True)
    m, n = R.shape
    vecteurs = []
    for j in range(n):
        # 1. Construire le réflecteur de la sous-colonne j.
        v = R[j:, j].copy()
        norme = np.linalg.norm(v)
        if norme == 0.0:
            raise np.linalg.LinAlgError("Sous-colonne calculée nulle")
        alpha = -norme if v[0] >= 0.0 else norme
        v[0] -= alpha
        v /= np.linalg.norm(v)

        # 2. Appliquer la réflexion au bloc restant, sans former H.
        R[j:, j:] -= 2.0 * np.outer(v, v @ R[j:, j:])
        R[j, j] = alpha
        R[j+1:, j] = 0.0
        vecteurs.append(v)

    # 3. Appliquer H_0 H_1 ... H_(n-1) aux n premiers vecteurs canoniques.
    Q = np.eye(m, n)
    for j in range(n - 1, -1, -1):
        v = vecteurs[j]
        Q[j:, :] -= 2.0 * np.outer(v, v @ Q[j:, :])
    return Q, R[:n, :]

A = np.array([[1., 0.], [1., 1.], [1., 2.]])
y = np.array([1., 2., 2.])
Q, R = qr_householder(A)
coefficients = substitution_arriere(R, Q.T @ y)
r = y - A @ coefficients
print(f"a = {coefficients[0]:.6f}, b = {coefficients[1]:.6f}")
print(f"norme du résidu = {np.linalg.norm(r):.6f}")
print(f"défaut d'optimalité = {np.linalg.norm(A.T @ r):.3e}")
