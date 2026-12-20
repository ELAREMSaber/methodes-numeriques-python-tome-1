# Chapitre 7 – Script 7.13

from ch7_algorithmes import (
    derivee_oscillateur_amorti
)

import numpy as np
from scipy.integrate import solve_ivp

# Échelles caractéristiques : déplacement et vitesse.
echelles = np.array([1.0, 2.0])
atol = 1e-9 * echelles

sol = solve_ivp(
    derivee_oscillateur_amorti, (0.0, 5.0), [1.0, 0.0],
    args=(1.0, 0.4, 4.0), rtol=1e-7, atol=atol,
    max_step=0.05,
)
if not sol.success:
    raise RuntimeError(sol.message)

print(f"atol = {atol}")
print(f"nfev = {sol.nfev}")
