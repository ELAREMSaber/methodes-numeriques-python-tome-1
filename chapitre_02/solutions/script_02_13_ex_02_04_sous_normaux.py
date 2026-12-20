# Chapitre 2 – Script 2.13 – Solution 2.4

import numpy as np

tiny = np.finfo(float).tiny
submin = np.nextafter(0.0, 1.0)

print(f"tiny = {tiny:.17e}")
print(f"submin = {submin:.17e}")

x = 1.0
for k in range(1, 2000):
    x *= 0.5
    if x == 0.0:
        print(f"passage à zéro : k = {k}")
        break
