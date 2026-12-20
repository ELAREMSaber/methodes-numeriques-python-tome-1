# Chapitre 2 – Script 2.14 – Solution 2.5

import numpy as np

for x in (1.0, 1e4, 1e8, 1e12, 1e16):
    print(f"x={x:.1e} ; ulp={np.spacing(x):.6e}")

x = 1.0e16
print(x + 1.0 == x)
