# Annexe B – Script B.1

import numpy as np

A = np.array([[3.0, 1.0], [1.0, 2.0]])
b = np.array([5.0, 5.0])

x = np.linalg.solve(A, b)
residu = np.linalg.norm(b - A @ x) / np.linalg.norm(b)
print(f"x = {x}")
print(f"résidu relatif = {residu:.2e}")

# Sortie de référence (Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0) :
# x = [1. 2.]
# résidu relatif = 0.00e+00
