# Chapitre 7 – Script 7.5

import numpy as np
from newton_chapitre3 import newton_systeme

h = 0.1
y_n = np.array([1.0])

def G(x):
    return x + h*x**3 - y_n

def JG(x):
    return np.diag(1.0 + 3.0*h*x**2)

x, diagnostic = newton_systeme(G, JG, y_n, tol_f=1e-12)
if diagnostic["status"] != "résidu":
    raise RuntimeError("Le pas implicite n'a pas convergé.")
print(f"y_n+1 = {x[0]:.9f}")
print(f"corrections = {diagnostic['n_iter']}")
print(f"résidu = {np.linalg.norm(G(x), np.inf):.2e}")
print(f"statut = {diagnostic['status']}")
