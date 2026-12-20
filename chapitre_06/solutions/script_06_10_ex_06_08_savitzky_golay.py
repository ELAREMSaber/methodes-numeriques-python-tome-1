# Chapitre 6 – Script 6.10 – Solution 6.8

import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import savgol_filter

rng = np.random.default_rng(0)
t = np.linspace(0.0, 10.0, 800)
h = t[1] - t[0]
y = np.sin(t) + 0.05 * rng.standard_normal(t.size)
exact = np.cos(t)
windows = np.arange(7, 242, 2)

for degree, style, marker in [(3, "k-", "o"), (4, "k--", "s")]:
    errors = []
    for window in windows:
        dy = savgol_filter(y, window, degree,
                           deriv=1, delta=h, mode="interp")
        errors.append(np.sqrt(np.mean((dy - exact)**2)))
    plt.semilogy(windows, errors, style, label=f"degré {degree}")
    i = np.argmin(errors)
    plt.plot(windows[i], errors[i], marker, color="black", mfc="white")
    print(f"degré {degree} : fenêtre = {windows[i]}, REQM = {errors[i]:.4f}")

plt.xlabel("Nombre de points de la fenêtre")
plt.ylabel("REQM de la dérivée")
plt.legend()
plt.grid(True, alpha=0.25)
plt.show()

# Sortie de référence :
# degré 3 : fenêtre = 161, REQM = 0.0201
# degré 4 : fenêtre = 221, REQM = 0.0126
