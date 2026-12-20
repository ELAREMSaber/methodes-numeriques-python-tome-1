# Chapitre 2 – Script 2.19 – Solution 2.9

import numpy as np
import matplotlib.pyplot as plt

x = np.logspace(-12, -2, 401)
direct = (1.0 - np.cos(x)) / x**2
stable = 0.5 * (np.sin(x / 2.0) / (x / 2.0))**2
ecart_direct = np.abs(direct - 0.5)
ecart_stable = np.abs(stable - 0.5)

figure, axe = plt.subplots()
masque = ecart_direct > 0.0
axe.loglog(x[masque], ecart_direct[masque], "k-", label="Directe")
masque = ecart_stable > 0.0
axe.loglog(x[masque], ecart_stable[masque], "k--", label="Stable")
axe.loglog(x, x**2 / 24.0, "k:", label=r"$x^2/24$")
axe.set_xlabel(r"$x$")
axe.set_ylabel(r"Écart à la limite $1/2$")
axe.legend()
axe.grid(True, which="both", linestyle=":")
figure.tight_layout()
plt.show()
