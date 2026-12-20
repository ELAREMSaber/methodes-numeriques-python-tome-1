# Chapitre 3 – Script 3.29 – Solution 3.23

import numpy as np

def norme2(v):
    return np.linalg.norm(v)

from scipy import optimize

def F_sans_racine(v):
    return np.array([v[0]**2 + 1.0])


def J_sans_racine(v):
    return np.array([[2.0 * v[0]]])


sol = optimize.root(F_sans_racine, [0.0], jac=J_sans_racine, method="lm")
print(f"{bool(sol.success)} x={sol.x[0]:.1f} "
      f"résidu={norme2(F_sans_racine(sol.x)):.1f}")
