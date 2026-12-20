# Chapitre 1 – Script 1.10

import numpy as np

def temperature_modele(x, t_amb, t_src, ell):
    return t_amb + (t_src - t_amb) * np.exp(-x / ell)

assert temperature_modele(0.0, 22.0, 78.0, 0.16) == 78.0
reference = 22.0 + 56.0 / np.e
assert abs(temperature_modele(0.16, 22.0, 78.0, 0.16) - reference) < 1e-12
