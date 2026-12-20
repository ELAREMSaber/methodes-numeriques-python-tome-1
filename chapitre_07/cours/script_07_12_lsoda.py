# Chapitre 7 – Script 7.12

from ch7_algorithmes import (
    derivee_oscillateur_amorti
)

import warnings
import numpy as np
from scipy.integrate import odeint, ODEintWarning, solve_ivp

t = np.linspace(0.0, 5.0, 101)
with warnings.catch_warnings():
    warnings.simplefilter("error", ODEintWarning)
    y, info = odeint(
        derivee_oscillateur_amorti, [1.0, 0.0], t,
        args=(1.0, 0.4, 4.0), tfirst=True, full_output=True,
        rtol=1e-8, atol=1e-10,
    )
if info["message"] != "Integration successful.":
    raise RuntimeError(info["message"])

sol = solve_ivp(
    derivee_oscillateur_amorti, (t[0], t[-1]), [1.0, 0.0],
    args=(1.0, 0.4, 4.0), method="LSODA", t_eval=t,
    rtol=1e-8, atol=1e-10,
)
if not sol.success:
    raise RuntimeError(sol.message)
print(f"forme odeint = {y.shape}")
print(f"u(5 s) = {y[-1,0]:+.6f} m")
print(f"v(5 s) = {y[-1,1]:+.6f} m/s")
print(f"écart max u = {np.max(np.abs(y[:,0]-sol.y[0])):.2e} m")
print(f"écart max v = {np.max(np.abs(y[:,1]-sol.y[1])):.2e} m/s")
