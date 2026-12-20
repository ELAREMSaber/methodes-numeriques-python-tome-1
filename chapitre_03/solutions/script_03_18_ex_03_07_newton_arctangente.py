# Chapitre 3 – Script 3.18 – Solution 3.7

import numpy as np

x = 1.5
for j in range(2):
    x -= (1 + x*x) * np.arctan(x)
    print(f"{j + 1} {x:.8f}")
