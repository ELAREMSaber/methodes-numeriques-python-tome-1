# Chapitre 2 – Script 2.12 – Solution 2.3

import numpy as np

eps = np.finfo(float).eps
u = eps / 2.0

print(f"eps = {eps:.17e}")
print(f"u   = {u:.17e}")
print(1.0 + eps > 1.0)
print(1.0 + u == 1.0)
