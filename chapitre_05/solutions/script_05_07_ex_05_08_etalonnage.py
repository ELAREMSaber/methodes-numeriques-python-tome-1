# Chapitre 5 – Script 5.7 – Solution 5.8

import numpy as np
from scipy.interpolate import BarycentricInterpolator

x = np.arange(-2, 3, dtype=float)
y = np.array([-4, -2, 0.20, 2, 4])
A = np.column_stack((x, np.ones_like(x)))
a, b = np.linalg.lstsq(A, y, rcond=None)[0]
p = BarycentricInterpolator(x, y, rng=0)
print(f"{a*0.5+b:.6f} N, {p(0.5):.6f} N")  # 1.040000 N, 1.140625 N
