# Chapitre 7 – Script 7.20

import numpy as np
from scipy.integrate import solve_ivp


def derivee_couplee(t, y, params):
    omega0, gamma, alpha, beta, delta, T_inf = params
    u, v, T = y
    return np.array([
        v,
        -omega0**2*u - gamma*v + alpha*(T-T_inf),
        -beta*(T-T_inf) + delta*v**2,
    ])


def integrer(params):
    sol = solve_ivp(
        derivee_couplee, (0.0, 10.0), [1.0, 0.0, params[-1]],
        args=(params,), rtol=1e-9,
        atol=np.array([1e-9, 1e-8, 1e-7]), dense_output=True,
    )
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol


def sensibilite(params, indice, eps=1e-2):
    p0 = params[indice]
    dp = eps * abs(p0)
    if not (np.isfinite(dp) and dp > 0.0):
        raise ValueError("La perturbation relative doit être non nulle.")
    p_plus, p_moins = params.copy(), params.copy()
    p_plus[indice] += dp
    p_moins[indice] -= dp

    theta0 = integrer(params).sol(10.0)[2] - params[-1]
    if not (np.isfinite(theta0) and abs(theta0) > 0.0):
        raise ValueError("La sensibilité relative exige un excès non nul.")
    theta_p = integrer(p_plus).sol(10.0)[2] - p_plus[-1]
    theta_m = integrer(p_moins).sol(10.0)[2] - p_moins[-1]
    dtheta_dp = (theta_p - theta_m) / (2.0*dp)
    return dtheta_dp * p0 / theta0


params = np.array([2*np.pi, 0.10, 0.50, 0.30, 0.20, 20.0])
sol = integrer(params)
print(f"T(10 s) = {sol.sol(10.0)[2]:.6f} °C")
print(f"S_alpha = {sensibilite(params, 2):+.3e}")
print(f"S_delta = {sensibilite(params, 4):+.3e}")
