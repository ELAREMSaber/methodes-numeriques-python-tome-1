# Chapitre 7 – Script 7.3

import numpy as np


def rk4(f, t, y0, params=None):
    y = np.empty((len(t),) + np.shape(y0), dtype=float)
    y[0] = y0
    for n in range(len(t)-1):
        h, tn, yn = t[n+1]-t[n], t[n], y[n]
        k1 = f(tn,       yn,          params)
        # Au milieu du pas, on évalue la pente en deux états distincts.
        k2 = f(tn+h/2,   yn+h*k1/2,   params)
        k3 = f(tn+h/2,   yn+h*k2/2,   params)
        k4 = f(tn+h,     yn+h*k3,     params)
        # Combiner les pentes, puis multiplier par h pour avancer.
        y[n+1] = yn + h*(k1 + 2*k2 + 2*k3 + k4)/6
    return y
