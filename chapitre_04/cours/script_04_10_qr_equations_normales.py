# Chapitre 4 – Script 4.10

import numpy as np
from scipy import linalg

epsilon = 1e-8
A = np.array([[1., 1.], [epsilon, 0.], [0., epsilon]])
x_ref = np.array([1., 2.])
b = A @ x_ref

# QR travaille directement sur les colonnes de A.
Q, R = linalg.qr(A, mode="economic")
x_qr = linalg.solve_triangular(R, Q.T @ b)
print(f"cond_2(A) = {np.linalg.cond(A):.3e}")
print(f"x_QR = {x_qr}")
print(f"erreur relative QR = {np.linalg.norm(x_qr-x_ref)/np.linalg.norm(x_ref):.3e}")

# La formation du produit perd ici les termes epsilon**2.
G = A.T @ A
print(f"diagonale de A^T A calculée = {np.diag(G)}")
try:
    x_ne = np.linalg.solve(G, A.T @ b)
except np.linalg.LinAlgError:
    print("Équations normales : matrice calculée singulière")
