# Chapitre 7 – Script 7.38 – Solution 7.19

import numpy as np
from scipy.integrate import solve_ivp


def f_couple(t, y, p):
    w, gamma, alpha, beta, delta, T_inf = p
    u, v, T = y
    return np.array([v, -w**2*u-gamma*v+alpha*(T-T_inf),
                     -beta*(T-T_inf)+delta*v**2])


def observable(p, rtol, points, max_step=np.inf):
    sol = solve_ivp(f_couple, (0.0,50.0), [1.0,0.0,p[-1]], args=(p,),
                    rtol=rtol, atol=rtol*1e-3, dense_output=True,
                    max_step=max_step)
    if not sol.success:
        raise RuntimeError(sol.message)
    t = np.linspace(0.0,50.0,points)
    return np.max(sol.sol(t)[2]-p[-1])


def sensibilite(p, indice, rel_dp, rtol, points, max_step=np.inf):
    dp = rel_dp*abs(p[indice])
    if not (np.isfinite(dp) and dp > 0.0):
        raise ValueError("La perturbation relative doit être non nulle.")
    pp, pm = p.copy(), p.copy()
    pp[indice] += dp; pm[indice] -= dp
    g0 = observable(p, rtol, points, max_step)
    if not (np.isfinite(g0) and abs(g0) > 0.0):
        raise ValueError("La sensibilité relative exige une observable non nulle.")
    gp = observable(pp, rtol, points, max_step)
    gm = observable(pm, rtol, points, max_step)
    dg = (gp-gm)/(2*dp)
    return dg*p[indice]/g0, g0


p = np.array([2.0,0.1,0.5,0.05,0.02,293.0])
for rtol, points, dp in [(1e-8,2001,1e-2), (1e-10,2001,1e-2),
                         (1e-10,8001,1e-2), (1e-10,8001,5e-3)]:
    S, g = sensibilite(p, 2, dp, rtol, points)
    print(f"rtol={rtol:.0e}  points={points}  dp={dp:g}  "
          f"g={g:.6f} K  S_alpha={S:.6e}")

# Reprendre le dernier calcul en bornant le pas interne.
S, g = sensibilite(p, 2, 5e-3, 1e-10, 8001, max_step=0.005)
print(f"max_step=0.005  g={g:.6f} K  S_alpha={S:.6e}")
