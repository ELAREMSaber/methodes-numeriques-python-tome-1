# Chapitre 2 – Script 2.2

import numpy as np

x0 = 1.0
h = np.logspace(-16, -1, 401)
derivee = (np.sin(x0 + h) - np.sin(x0)) / h
ecart = np.abs(derivee - np.cos(x0))

i = np.argmin(ecart)
print(f"h_min = {h[i]:.3e} ; écart = {ecart[i]:.3e}")
# Affiche : h_min = 8.913e-09 ; écart = 3.117e-10
