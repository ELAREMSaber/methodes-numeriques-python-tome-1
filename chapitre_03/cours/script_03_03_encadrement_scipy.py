# Chapitre 3 – Script 3.3

import math

def f_cos(x):
    return math.cos(x) - x

from scipy import optimize
from scipy.optimize import root_scalar

# Reprendre le problème cos(x) - x = 0.
f = f_cos

for methode in ("bisect", "brentq", "toms748"):
    sol = root_scalar(
        f, bracket=(0.0, 1.0), method=methode,
        xtol=1e-12, rtol=1e-12)
    if not sol.converged:
        raise RuntimeError(f"{methode} : {sol.flag}")
    print(f"{methode:7s}  appels={sol.function_calls:2d}  "
          f"|f|={abs(f(sol.root)):.2e}")
