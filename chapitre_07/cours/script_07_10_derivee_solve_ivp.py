# Chapitre 7 – Script 7.10

import numpy as np


def derivee_oscillateur_amorti(t, y, m, c, k):
    u, v = y
    return np.array([
        v,
        -(c*v + k*u) / m,
    ])
