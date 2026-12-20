# Chapitre 4 – Script 4.15

import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import gmres

n = 200
A = diags([-np.ones(n-1), 2*np.ones(n), -0.5*np.ones(n-1)],
          [-1, 0, 1], format="csr")
b = np.ones(n)
historique = []

# Avec callback_type="pr_norm", le callback reçoit une norme relative estimée.
def callback(pr_norm):
    historique.append(float(pr_norm))

x, info = gmres(A, b, restart=50, maxiter=200,
                rtol=1e-10, atol=0.0,
                callback=callback, callback_type="pr_norm")
rr = np.linalg.norm(b - A @ x) / np.linalg.norm(b)
print(f"info = {info}, itérations internes = {len(historique)}")
print(f"résidu relatif recalculé = {rr:.3e}")
print(f"critère recalculé respecté = {rr <= 1e-10}")
