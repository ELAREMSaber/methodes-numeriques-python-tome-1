# Chapitre 3 – Script 3.23 – Solution 3.17

import numpy as np

def F_sphere(v):
    x, y, z = v
    return np.array([x*x + y*y + z*z - 1, x - y, y - z])

def J_sphere(v):
    x, y, z = v
    return np.array([[2*x, 2*y, 2*z],
                     [1.0, -1.0, 0.0], [0.0, 1.0, -1.0]])

def norme2(v):
    return np.linalg.norm(v)

from scipy import optimize

for method in ("hybr", "lm"):
    sol = optimize.root(F_sphere, [0.8, 0.7, 0.6], jac=J_sphere,
                        method=method, tol=1e-10)
    r = F_sphere(sol.x)
    if not (np.isfinite(sol.x).all() and np.isfinite(r).all()):
        raise RuntimeError("Point ou résidu non fini.")
    correction = np.linalg.solve(J_sphere(sol.x), -r)
    print(f"{method} {bool(sol.success)} {sol.nfev} "
          f"res={norme2(r):.2e} "
          f"correction={norme2(correction):.2e}")
