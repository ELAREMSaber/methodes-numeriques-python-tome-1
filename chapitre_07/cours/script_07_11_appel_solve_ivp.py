# Chapitre 7 – Script 7.11

from ch7_algorithmes import (
    derivee_oscillateur_amorti
)

import numpy as np
from scipy.integrate import solve_ivp

sol = solve_ivp(
    derivee_oscillateur_amorti,
    (0.0, 5.0),
    [1.0, 0.0],
    args=(1.0, 0.4, 4.0),
    method="RK45",
    rtol=1e-8,
    atol=1e-10,
)
if not sol.success:
    raise RuntimeError(sol.message)

print(f"success = {sol.success}")
print(f"nfev    = {sol.nfev}")
print(f"u(5 s)  = {sol.y[0,-1]:+.6f}")
print(f"v(5 s)  = {sol.y[1,-1]:+.6f}")
