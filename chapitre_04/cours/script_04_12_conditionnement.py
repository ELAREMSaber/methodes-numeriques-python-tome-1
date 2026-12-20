# Chapitre 4 – Script 4.12

import numpy as np


def afficher_diagnostic(nom, A, b):
    x = np.linalg.solve(A, b)
    rr = np.linalg.norm(b - A @ x) / np.linalg.norm(b)
    kappa = np.linalg.cond(A)
    print(f"{nom:11s}: cond_2 = {kappa:.3e}, "
          f"rr = {rr:.3e}, cond*rr = {kappa*rr:.3e}")
    return x


A1 = np.array([[3., 1.], [1., 2.]])
afficher_diagnostic("matrice 2x2", A1, np.array([1., 0.]))

i = np.arange(8, dtype=np.int64)
D = i[:, None] + i + 1  # dénominateurs pour des indices de 0 à 7
x_exact = np.array([-8, 504, -7560, 46200, -138600, 216216,
                    -168168, 51480], dtype=np.int64)
m = 360360
assert np.all((m // D) @ x_exact == m)

H = 1.0 / D
x = afficher_diagnostic("Hilbert(8)", H, np.ones(8))
erreur = np.linalg.norm(x - x_exact) / np.linalg.norm(x_exact)
print(f"Erreur relative pour Hilbert(8) = {erreur:.3e}")
