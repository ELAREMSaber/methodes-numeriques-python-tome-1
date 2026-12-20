# Chapitre 1 – Script 1.9

import numpy as np

position = np.array([0.0, 0.1, 0.2, 0.3])       # m
temperature = np.array([78.0, 52.0, 38.0, 30.6])  # degC

if position.ndim != 1 or temperature.ndim != 1 or position.size == 0:
    raise ValueError("Deux séries à un axe, non vides, sont attendues.")
if position.shape != temperature.shape:
    raise ValueError("Positions et températures incompatibles.")
if not np.all(np.isfinite(position)) or not np.all(np.isfinite(temperature)):
    raise ValueError("Les données doivent être finies.")
if not np.all(np.diff(position) > 0.0):
    raise ValueError("Les positions doivent être strictement croissantes.")
