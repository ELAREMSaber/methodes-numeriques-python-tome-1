# Chapitre 7 – Script 7.36 – Solution 7.17

import numpy as np


def calcul(facteur, k, T, h):
    N = round(T/h)
    A = np.empty(N+1); B = np.empty(N+1)
    A[0], B[0] = 1.0, 0.0
    for n in range(N):
        A[n+1] = facteur(A[n], k, h)
        B[n+1] = A[n] + B[n] - A[n+1]
    return A, B


facteurs = {
    "Explicite": lambda A,k,h: A*(1-h*k),
    "Implicite": lambda A,k,h: A/(1+h*k),
    "Exact":     lambda A,k,h: A*np.exp(-h*k),
}

for h in [0.02, 0.0625]:
    for nom, facteur in facteurs.items():
        A, B = calcul(facteur, k=20.0, T=1.0, h=h)
        positif = np.all(A >= 0.0) and np.all(B >= 0.0)
        bilan = np.max(np.abs(A+B-1.0))
        print(f"{nom:9s} h={h:.4f}  pos={positif}  bilan={bilan:.1e}  A_min={A.min():+.3e}")
