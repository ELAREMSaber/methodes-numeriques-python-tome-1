# Chapitre 5 – Script 5.2

import numpy as np

def differences(x, y):
    x = np.asarray(x, dtype=float)
    c = np.array(y, dtype=float, copy=True)
    if x.ndim != 1 or x.size == 0 or x.shape != c.shape:
        raise ValueError("Dimensions incompatibles")
    if not (np.isfinite(x).all() and np.isfinite(c).all()):
        raise ValueError("Donnée non finie")
    if np.unique(x).size != x.size:
        raise ValueError("Deux nœuds sont confondus")
    for k in range(1, x.size):
        for j in range(x.size - 1, k - 1, -1):
            c[j] = (c[j] - c[j-1]) / (x[j] - x[j-k])
    return c

def newton(x, c, z):
    p = c[-1]
    for j in range(len(c) - 2, -1, -1):
        p = c[j] + (z - x[j])*p
    return p

x = np.array([0., 1., 3.])
y = np.array([1., 3., 13.])
c = differences(x, y)
np.testing.assert_allclose(newton(x, c, x), y, rtol=0, atol=1e-14)
print(f"{newton(x, c, 2.):.1f}")  # 7.0
