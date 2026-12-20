# Chapitre 4 – Script 4.16

import numpy as np

# Cas exact : identité.
A = np.eye(5)
b = np.arange(1.0, 6.0)
x = np.linalg.solve(A, b)
assert np.allclose(x, b)

# Cas exact : système diagonal.
A = np.diag([1., 2., 4., 8.])
b = np.ones(4)
x = np.linalg.solve(A, b)
assert np.allclose(x, [1., 0.5, 0.25, 0.125])

# Moindres carrés : le résidu optimal est orthogonal aux colonnes de A.
t = np.linspace(0.0, 1.0, 20)
A = np.column_stack([np.ones(t.size), t])
b = 1.0 - 2.0*t
x, _, _, _ = np.linalg.lstsq(A, b, rcond=None)
r = b - A @ x
assert np.linalg.norm(A.T @ r) <= 1e-12

print("Cas identité, diagonal et moindres carrés : tests réussis.")
# Affiche : Cas identité, diagonal et moindres carrés : tests réussis.
