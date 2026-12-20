# Chapitre 1 – Exercice 1.7 (script à corriger)

import matplotlib.pyplot as plt
import numpy as np

t = np.array([0, 20, 40, 60, 80, 120])  # ms
u = np.array([5.02, 3.32, 2.28, 1.78, 0.98, 0.47])  # V

v = 5.0 * np.exp(-t / 0.050)

plt.plot(t, u)
plt.plot(t, v)
plt.show()
