# Chapitre 4 – Script 4.7

import numpy as np


def jacobi(A, b, x0, tol=1e-12, max_iter=500):
    D = np.diag(A)
    R = A - np.diag(D)
    x = np.array(x0, dtype=float, copy=True)
    nb = np.linalg.norm(b)
    if nb == 0.0:
        raise ValueError("Le critère relatif exige un second membre non nul.")

    for k in range(max_iter + 1):
        rr = np.linalg.norm(b - A @ x) / nb
        if not np.isfinite(rr):
            raise RuntimeError("Jacobi : résidu non fini")
        if rr <= tol:
            return x, k, rr
        if k == max_iter:
            break
        # Toutes les composantes utilisent l'itéré précédent x.
        x = (b - R @ x) / D

        # Forme équivalente, fondée sur le résidu :
        # x = x + (b - A @ x) / D
    raise RuntimeError("Jacobi : convergence non atteinte")


def gauss_seidel(A, b, x0, tol=1e-12, max_iter=500):
    x = np.array(x0, dtype=float, copy=True)
    nb = np.linalg.norm(b)
    if nb == 0.0:
        raise ValueError("Le critère relatif exige un second membre non nul.")

    for k in range(max_iter + 1):
        rr = np.linalg.norm(b - A @ x) / nb
        if not np.isfinite(rr):
            raise RuntimeError("Gauss-Seidel : résidu non fini")
        if rr <= tol:
            return x, k, rr
        if k == max_iter:
            break
        for i in range(len(b)):
            # À gauche : valeurs nouvelles ; à droite : valeurs anciennes.
            gauche = A[i, :i] @ x[:i]
            droite = A[i, i+1:] @ x[i+1:]
            x[i] = (b[i] - gauche - droite) / A[i, i]
    raise RuntimeError("Gauss-Seidel : convergence non atteinte")


A = np.array([[4., 1., 0.],
              [1., 3., 1.],
              [0., 1., 2.]])
b = np.array([1., 2., 0.])
x0 = np.zeros(3)

for nom, methode in (("Jacobi", jacobi), ("Gauss-Seidel", gauss_seidel)):
    x, k, rr = methode(A, b, x0)
    print(f"{nom:13s}: k = {k:2d}, résidu relatif = {rr:.2e}")
    print(f"  x = {x}")
