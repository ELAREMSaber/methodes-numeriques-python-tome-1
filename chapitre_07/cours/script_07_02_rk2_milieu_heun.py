# Chapitre 7 – Script 7.2

import numpy as np


def rk2_point_milieu(f, t, y0, params=None):
    y = np.empty((len(t),) + np.shape(y0), dtype=float)
    y[0] = y0
    for n in range(len(t)-1):
        h, tn, yn = t[n+1]-t[n], t[n], y[n]
        k1 = f(tn, yn, params)
        # Prédire l'état au milieu du pas, puis y évaluer la pente.
        k2 = f(tn+h/2, yn+h*k1/2, params)
        # La pente k2 donne l'incrément h*k2.
        y[n+1] = yn + h*k2
    return y


def rk2_heun(f, t, y0, params=None):
    y = np.empty((len(t),) + np.shape(y0), dtype=float)
    y[0] = y0
    for n in range(len(t)-1):
        h, tn, yn = t[n+1]-t[n], t[n], y[n]
        k1 = f(tn, yn, params)
        # La seconde pente utilise une prédiction d'Euler en fin de pas.
        k2 = f(tn+h, yn+h*k1, params)
        # Avancer avec la moyenne des deux pentes.
        y[n+1] = yn + h*(k1+k2)/2
    return y
