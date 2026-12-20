# Chapitre 1 – Script 1.5

import numpy as np

def temperature_modele(x, t_amb, t_src, ell):
    return t_amb + (t_src - t_amb) * np.exp(-x / ell)

position = np.array([0.00, 0.10, 0.20, 0.30, 0.40])  # m
temperature = temperature_modele(position, 22.0, 78.0, 0.16)

print(np.round(temperature, 3))  # Affiche : [78.    51.975 38.044 30.588 26.597]
