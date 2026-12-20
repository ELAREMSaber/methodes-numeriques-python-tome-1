# Chapitre 3 – Script 3.14

import numpy as np

def F_cercle(v):
    x, y = v
    return np.array([x*x + y*y - 1.0, x - y])

def J_cercle(v):
    x, y = v
    return np.array([[2*x, 2*y],
                     [1.0, -1.0]])

def norme2(v):
    return np.linalg.norm(v)

from scipy import optimize

sol = optimize.root(
    F_cercle, [0.2, 0.9], jac=J_cercle,
    method="hybr", options={"xtol": 1e-10})

r = F_cercle(sol.x)
correction = np.linalg.solve(J_cercle(sol.x), -r)

print(f"success = {sol.success}")
print(f"x = {np.round(sol.x, 8)}")
print(f"||F(x)||2 = {norme2(r):.2e}")
print(f"||correction||2 = {norme2(correction):.2e}")
