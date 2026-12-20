# Annexe B – Script B.2

import numpy as np
from scipy import optimize

def f(x):
    return np.cos(x) - x

sol = optimize.root_scalar(f, bracket=(0.0, 1.0), method="brentq",
                           xtol=2e-12, rtol=1e-14, maxiter=100)
if not sol.converged:
    raise RuntimeError(sol.flag)
print(f"x = {sol.root:.12f}")
print(f"convergence = {sol.converged}, |f(x)| = {abs(f(sol.root)):.2e}")

# Sortie de référence (Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0) :
# x = 0.739085133215
# convergence = True, |f(x)| = 7.99e-15
