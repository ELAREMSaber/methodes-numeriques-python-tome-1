# Chapitre 2 – Script 2.3

import numpy as np

info = np.finfo(float)
print(f"eps = {info.eps:.3e}")
print(f"tiny = {info.tiny:.3e}")
print(f"min_sub = {np.nextafter(0.0, 1.0):.3e}")
print(f"ulp(1) = {np.spacing(1.0):.3e}")
print(f"ulp(1e16) = {np.spacing(1.0e16):.1f}")
