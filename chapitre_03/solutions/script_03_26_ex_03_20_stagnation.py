# Chapitre 3 – Script 3.26 – Solution 3.20

import numpy as np

c_small = np.spacing(1.0) / 10
x = np.float64(1.0)
fx = (x - 1.0) + c_small
correction = -fx
xn = x + correction
print(f"résidu={fx:.3e}; correction={correction:.3e}")
print(f"incrément={xn - x:.3e}")
