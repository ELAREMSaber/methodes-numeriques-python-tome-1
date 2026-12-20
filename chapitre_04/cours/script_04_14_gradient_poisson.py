# Chapitre 4 – Script 4.14

import numpy as np
from scipy.sparse import diags, kron, identity
from scipy.sparse.linalg import cg


def matrice_poisson_2d(n):
    T = diags([-np.ones(n-1), 2*np.ones(n), -np.ones(n-1)],
              [-1, 0, 1], format="csr")
    I = identity(n, format="csr")
    return kron(I, T, format="csr") + kron(T, I, format="csr")


A = matrice_poisson_2d(40)
b = np.ones(A.shape[0])
historique = []

# Le callback recalcule le résidu original pour suivre la convergence.
def callback(xk):
    historique.append(np.linalg.norm(b - A @ xk) / np.linalg.norm(b))

x, info = cg(A, b, rtol=1e-10, atol=0.0,
             maxiter=2000, callback=callback)
rr = np.linalg.norm(b - A @ x) / np.linalg.norm(b)
print(f"info = {info}, itérations = {len(historique)}")
print(f"résidu relatif recalculé = {rr:.3e}")
print(f"critère recalculé respecté = {rr <= 1e-10}")
