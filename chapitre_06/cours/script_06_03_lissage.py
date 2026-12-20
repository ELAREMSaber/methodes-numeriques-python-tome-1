# Chapitre 6 – Script 6.3

import numpy as np
from scipy.signal import savgol_filter
from scipy.interpolate import make_smoothing_spline

rng = np.random.default_rng(0)
t = np.linspace(0.0, 10.0, 400)
h = t[1] - t[0]
y = np.sin(t) + 0.05 * rng.standard_normal(t.size)
exact = np.cos(t)

# Différence centrée à l'intérieur ; différences décentrées aux bords.
dy_fd = np.gradient(y, h, edge_order=1)

# Lissage local polynomial puis dérivation.
dy_sg = savgol_filter(y, 21, 3, deriv=1, delta=h, mode="interp")

# Spline de lissage puis dérivation analytique de la spline.
spline = make_smoothing_spline(t, y, lam=None)
dy_sp = spline.derivative()(t)


def reqm(erreur):
    return np.sqrt(np.mean(erreur**2))


print("méthode               REQM")
print(f"différences finies   {reqm(dy_fd - exact):.4f}")
print(f"Savitzky-Golay       {reqm(dy_sg - exact):.4f}")
print(f"spline de lissage    {reqm(dy_sp - exact):.4f}")

# Sortie de référence :
# méthode               REQM
# différences finies   1.4151
# Savitzky-Golay       0.1956
# spline de lissage    0.0226
