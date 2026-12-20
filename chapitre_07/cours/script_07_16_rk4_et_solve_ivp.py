# Chapitre 7 – Script 7.16

from ch7_algorithmes import (
    rk4
)

import numpy as np
from scipy.integrate import solve_ivp


def f_osc(t, y, omega):
    return np.array([y[1], -omega**2*y[0]])


omega = 2.0*np.pi
t = np.linspace(0.0, 2.0, 201)
y0 = np.array([1.0, 0.0])

# Référence adaptative très précise.
ref = solve_ivp(
    f_osc, (t[0], t[-1]), y0, args=(omega,), method="DOP853",
    rtol=1e-12, atol=1e-14, dense_output=True,
)
if not ref.success:
    raise RuntimeError(ref.message)

# RK4 à pas fixe sur la même grille de restitution.
y_rk4 = rk4(f_osc, t, y0, params=omega)
y_ref = ref.sol(t).T
err_finale = np.linalg.norm(y_rk4[-1] - y_ref[-1])
y_exact = np.column_stack((np.cos(omega*t), -omega*np.sin(omega*t)))
err_ref = np.max(np.abs(y_ref - y_exact))

print(f"erreur finale RK4 = {err_finale:.3e}")
print(f"coût RK4           = {4*(len(t)-1)} évaluations de f")
print(f"coût DOP853        = {ref.nfev} évaluations de f")
print(f"référence/exact    = {err_ref:.3e}")
