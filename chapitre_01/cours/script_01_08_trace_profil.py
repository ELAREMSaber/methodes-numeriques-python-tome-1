# Chapitre 1 – Script 1.8

import matplotlib.pyplot as plt
import numpy as np

position = np.linspace(0.0, 0.40, 9)  # m
temperature = np.array([
    78.2, 62.7, 52.4, 42.9, 38.2, 33.6, 31.1, 28.0, 26.7
])  # degC

figure, axe = plt.subplots()
axe.plot(position, temperature, "o-", color="black")
axe.set_xlabel(r"Position $x$ (m)")
axe.set_ylabel(r"Température $T$ (°C)")
axe.grid(True, linestyle=":")
figure.tight_layout()
plt.show()
