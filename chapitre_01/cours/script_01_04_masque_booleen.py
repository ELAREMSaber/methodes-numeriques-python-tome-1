# Chapitre 1 – Script 1.4

import numpy as np

ecarts = np.array([0.2, -0.3, 0.4, -1.0, 0.2])  # degC
hors_tolerance = np.abs(ecarts) > 0.8

print(hors_tolerance)  # Affiche : [False False False  True False]
print(ecarts[2:5])  # Affiche : [ 0.4 -1.   0.2]
print(np.flatnonzero(hors_tolerance))  # Affiche : [3]
print(ecarts[hors_tolerance])  # Affiche : [-1.]
