# Chapitre 7 – Script 7.18

import numpy as np
from scipy.integrate import solve_ivp


def derivee_thermique(t, y, P, appels):
    appels["f"] += 1
    C1, C2 = 1.0, 200.0
    R12, R1, R2, T_inf = 0.01, 1.0, 1.0, 293.0
    T1, T2 = y
    return np.array([
        (-(T1-T2)/R12 - (T1-T_inf)/R1 + P) / C1,
        ((T1-T2)/R12 - (T2-T_inf)/R2) / C2,
    ])


y0 = [293.0, 293.0]
for methode in ["RK45", "BDF"]:
    appels = {"f": 0}
    s1 = solve_ivp(derivee_thermique, (0.0, 5.0), y0,
                   args=(0.0, appels), method=methode,
                   rtol=1e-6, atol=1e-9)
    if not s1.success:
        raise RuntimeError(s1.message)
    s2 = solve_ivp(derivee_thermique, (5.0, 50.0), s1.y[:, -1],
                   args=(200.0, appels), method=methode,
                   rtol=1e-6, atol=1e-9)
    if not s2.success:
        raise RuntimeError(s2.message)
    print(f"{methode:4s} appels={appels['f']:4d} "
          f"nfev={s1.nfev+s2.nfev:4d} njev={s1.njev+s2.njev} "
          f"nlu={s1.nlu+s2.nlu:2d} T1={s2.y[0,-1]:.6f} K")
