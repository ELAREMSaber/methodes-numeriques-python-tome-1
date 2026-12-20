# Chapitre 4 – Script 4.35 – Solution 4.17

def norme2(v):
    return float(np.linalg.norm(v, 2))

def matrice_poisson_2d(n):
    T = diags([-np.ones(n-1), 2*np.ones(n), -np.ones(n-1)],
              [-1, 0, 1], format="csr")
    I = identity(n, format="csr")
    return kron(I, T, format="csr") + kron(T, I, format="csr")

import numpy as np
from scipy.sparse import diags, kron, identity
from scipy.sparse.linalg import cg
from time import perf_counter

if __name__ == "__main__":
    for n in [20, 40, 80]:
        A = matrice_poisson_2d(n)
        N = A.shape[0]

        b = np.ones(N)
        x0 = np.zeros(N)

        nb = float(norme2(b))  # b est ici un vecteur de 1, donc non nul.

        hist = []
        # Le suivi du résidu ajoute un produit matrice-vecteur au coût mesuré.
        def callback(xk):
            r = b - A @ xk
            hist.append(float(norme2(r) / nb))

        t0 = perf_counter()
        x_hat, info = cg(
            A, b, x0=x0, rtol=1e-10, atol=0.0,
            maxiter=5000, callback=callback
        )
        elapsed = perf_counter() - t0
        rr_final = norme2(b - A @ x_hat) / nb

        print(f"Grille n={n:2d} ; N={N} inconnues ; info={info}  itérations={len(hist):3d}  "
              f"résidu final={rr_final:.3e}  temps={elapsed:.3e} s")
        print(f"      critère recalculé respecté = {rr_final <= 1e-10}")
