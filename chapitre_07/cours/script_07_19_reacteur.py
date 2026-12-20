# Chapitre 7 – Script 7.19

import numpy as np


def reacteur(k, T, h, implicite=False):
    N = round(T / h)
    A = np.empty(N + 1)
    B = np.empty(N + 1)
    A[0], B[0] = 1.0, 0.0

    for n in range(N):
        if implicite:
            A[n+1] = A[n] / (1.0 + h*k)
        else:
            A[n+1] = A[n] * (1.0 - h*k)
        B[n+1] = A[n] + B[n] - A[n+1]  # conserve A+B
    return A, B


for h in [0.05, 0.25]:
    for nom, implicite in [("explicite", False), ("implicite", True)]:
        A, B = reacteur(k=5.0, T=2.0, h=h, implicite=implicite)
        positif = np.all(A >= 0.0) and np.all(B >= 0.0)
        bilan = np.max(np.abs(A + B - 1.0))
        print(f"h={h:.2f}  {nom:10s}  positif={positif!s:5}  bilan={bilan:.1e}")
