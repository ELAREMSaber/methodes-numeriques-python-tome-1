# Chapitre 1 – Exercice 1.1

import numpy as np

a = np.array([
    [1.0, 7.0, 3.0],
    [5.0, 2.0, 8.0]
])

b = a[:, 1]
masque = a > 3.0
c = a[masque]

b[0] = -7.0
c[0] = 99.0
