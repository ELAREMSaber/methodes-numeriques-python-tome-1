# Chapitre 7 – Script 7.37 – Solution 7.18

import numpy as np
from scipy.integrate import solve_ivp


def f_thermique(t, y, params, P):
    C1, C2, R12, R1, R2, T_inf = params
    T1, T2 = y
    return np.array([
        (-(T1-T2)/R12 - (T1-T_inf)/R1 + P)/C1,
        ((T1-T2)/R12 - (T2-T_inf)/R2)/C2,
    ])


def cout(params, methode):
    y0 = [293.0, 293.0]
    s1 = solve_ivp(f_thermique, (0.0, 5.0), y0,
                   args=(params,0.0), method=methode, rtol=1e-6, atol=1e-9)
    if not s1.success:
        raise RuntimeError(s1.message)
    s2 = solve_ivp(f_thermique, (5.0,50.0), s1.y[:,-1],
                   args=(params,200.0), method=methode, rtol=1e-6, atol=1e-9)
    if not s2.success:
        raise RuntimeError(s2.message)
    return s1.nfev+s2.nfev, s2.y[0,-1]


cas = {
    "raide": (1.0, 200.0, 0.01, 1.0, 1.0, 293.0),
    "non raide": (50.0, 80.0, 1.0, 2.0, 2.0, 293.0),
}
for nom, params in cas.items():
    n_rk, T_rk = cout(params, "RK45")
    n_bdf, T_bdf = cout(params, "BDF")
    print(f"{nom:9s}  RK45={n_rk:5d}  BDF={n_bdf:4d}  "
          f"T1={T_rk:.6f}/{T_bdf:.6f} K")
