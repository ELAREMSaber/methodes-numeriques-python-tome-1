# Chapitre 1 – Script 1.3

import numpy as np

position = np.linspace(0.0, 0.40, 9)  # m

print(f"shape = {position.shape}")  # Affiche : shape = (9,)
print(f"size  = {position.size}")  # Affiche : size  = 9
print(f"ndim  = {position.ndim}")  # Affiche : ndim  = 1
print(f"dtype = {position.dtype}")  # Affiche : dtype = float64
