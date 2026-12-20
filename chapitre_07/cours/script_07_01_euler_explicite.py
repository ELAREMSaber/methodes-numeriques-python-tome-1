# Chapitre 7 – Script 7.1

import numpy as np


def euler_explicite(f, t, y0, params=None):
    y = np.empty((len(t),) + np.shape(y0), dtype=float)
    y[0] = y0
    for n in range(len(t)-1):
        h = t[n+1] - t[n]
        # Prolonger sur le pas la pente calculée au départ.
        y[n+1] = y[n] + h*f(t[n], y[n], params)
    return y
