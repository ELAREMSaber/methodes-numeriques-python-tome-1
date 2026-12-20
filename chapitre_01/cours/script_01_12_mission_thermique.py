# Chapitre 1 – Script 1.12

import numpy as np

def temperature_modele(x, t_amb, t_src, ell):
    return t_amb + (t_src - t_amb) * np.exp(-x / ell)

position = np.linspace(0.0, 0.40, 9)  # m
temperature_mesuree = np.array([
    78.200000, 62.670475, 52.374640, 42.929915, 38.244269,
    33.638238, 31.087878, 27.983026, 26.696760
])  # degC

for ell in [0.160, 0.155]:  # m
    temperature_calculee = temperature_modele(position, 22.0, 78.0, ell)
    ecarts = temperature_mesuree - temperature_calculee
    reqm = np.sqrt(np.mean(ecarts**2))
    i = int(np.argmax(np.abs(ecarts)))
    indices = np.flatnonzero(np.abs(ecarts) > 0.8)

    print(f"ell = {ell:.3f} m, REQM = {reqm:.3f} °C")
    print(f"Maximum absolu = {abs(ecarts[i]):.3f} °C "
          f"en x = {position[i]:.2f} m")
    print(f"Indices hors tolérance = {indices}")
