# Chapitre 4 – Script 4.5

import numpy as np

# Données du même exemple de Cholesky.
A = np.array([[4., 2., 2.], [2., 5., 3.], [2., 3., 6.]])
b = np.array([14., 21., 26.])

from scipy import linalg

# Conserver ce couple si plusieurs seconds membres sont à traiter.
facteurs = linalg.cho_factor(A, lower=True)
x_scipy = linalg.cho_solve(facteurs, b)
print(f"x = {x_scipy}")
