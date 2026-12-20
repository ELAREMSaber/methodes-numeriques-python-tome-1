# Chapitre 7 – Script 7.32 – Solution 7.12

import numpy as np
from scipy.integrate import solve_ivp

mu = 50.0

def f(t, y):
    x, v = y
    return np.array([v, mu*(1.0-x**2)*v - x])


for methode in ["RK45", "Radau"]:
    sol = solve_ivp(f, (0.0, 100.0), [2.0, 0.0], method=methode,
                    rtol=1e-6, atol=1e-9)
    if not sol.success:
        raise RuntimeError(sol.message)
    dt = np.diff(sol.t)
    print(f"{methode:5s} nfev={sol.nfev:5d} pas={dt.size:4d} "
          f"dt_min={dt.min():.3e} dt_max={dt.max():.3e}")
