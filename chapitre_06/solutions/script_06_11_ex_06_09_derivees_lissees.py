# Chapitre 6 – Script 6.11 – Solution 6.9

import numpy as np
from scipy.interpolate import make_smoothing_spline
from scipy.signal import savgol_filter

rng = np.random.default_rng(0)
t = np.linspace(0.0, 10.0, 800)
h = t[1] - t[0]
y = np.sin(t) + 0.05 * rng.standard_normal(t.size)
exact = np.cos(t)
window = 75
margin = (window - 1) // 2
inside = slice(margin, -margin)


def reqm(v):
    return np.sqrt(np.mean(v**2))


def afficher(nom, dy):
    e = dy - exact
    # Les deux bandes de bord ont chacune margin points.
    bords = np.concatenate((e[:margin], e[-margin:]))
    print(f"{nom:16s} {reqm(e):8.4f} {reqm(e[inside]):10.4f}"
          f" {reqm(bords):10.4f}")


print("méthode          globale  intérieur      bords")
dy_sg = savgol_filter(y, window, 3, deriv=1, delta=h, mode="interp")
afficher("Savitzky-Golay", dy_sg)

spline = make_smoothing_spline(t, y, lam=None)
afficher("spline auto", spline.derivative()(t))
for lam in [1e-4, 1e-2, 1.0]:
    spline = make_smoothing_spline(t, y, lam=lam)
    afficher(f"lambda={lam:g}", spline.derivative()(t))

# Sortie de référence :
# méthode          globale  intérieur      bords
# Savitzky-Golay     0.0544     0.0483     0.0955
# spline auto        0.0233     0.0145     0.0616
# lambda=0.0001      0.2810     0.2800     0.2911
# lambda=0.01        0.0501     0.0455     0.0829
# lambda=1           0.0299     0.0156     0.0852
