# Annexe B – Script B.4

import numpy as np
from scipy.integrate import solve_ivp

def rhs(t, y):
    return -2.0 * y

sol = solve_ivp(rhs, (0.0, 1.0), [1.0], method="RK45",
                rtol=1e-9, atol=1e-12)
if not sol.success:
    raise RuntimeError(sol.message)
y1 = sol.y[0, -1]
print(f"y(1) = {y1:.12f}")
print(f"erreur = {abs(y1 - np.exp(-2.0)):.2e}, nfev = {sol.nfev}")

# Sortie de référence (Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0) :
# y(1) = 0.135335283295
# erreur = 5.82e-11, nfev = 212
