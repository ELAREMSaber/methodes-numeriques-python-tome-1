# Chapitre 5 – Script 5.4

import numpy as np
from scipy.interpolate import CubicSpline

x = np.array([0.05, 0.10, 0.26, 0.36])
y = np.array([63.0801, 51.8687, 33.2205, 27.8124])
h = np.diff(x)
d = np.diff(y) / h
A = np.diag(2*(h[:-1] + h[1:]))
A += np.diag(h[1:-1], 1) + np.diag(h[1:-1], -1)
M = np.zeros_like(x)
M[1:-1] = np.linalg.solve(A, 6*np.diff(d))

S = CubicSpline(x, y, bc_type="natural", extrapolate=False)
np.testing.assert_allclose(S(x), y, rtol=0, atol=1e-12)
np.testing.assert_allclose(S(x, 2), M, rtol=1e-12, atol=1e-10)
debut = d - h*(2*M[:-1] + M[1:])/6
fin = d + h*(M[:-1] + 2*M[1:])/6
np.testing.assert_allclose(fin[:-1], debut[1:], atol=1e-10, rtol=0)
print(f"{S(0.18):.4f}")  # 39.8057
