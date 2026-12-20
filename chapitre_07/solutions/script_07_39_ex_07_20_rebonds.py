# Chapitre 7 – Script 7.39 – Solution 7.20

import numpy as np
from scipy.integrate import solve_ivp

g, e = 9.81, 0.80


def f(t, y):
    return np.array([y[1], -g])


def impact(t, y):
    return y[0]

impact.terminal = True
impact.direction = -1.0


def simuler(max_step, T=5.0):
    t0, y0 = 0.0, np.array([2.0, 0.0])
    t_acc = np.sqrt(2*y0[0]/g)*(1+e)/(1-e)
    if not (0.0 < T < t_acc):
        raise ValueError("Horizon requis : 0 < T < temps d'accumulation.")
    impacts = []
    while t0 < T:
        if len(impacts) >= 1000:
            raise RuntimeError("Budget d'impacts épuisé.")
        t_precedent = t0
        sol = solve_ivp(f, (t0,T), y0, events=impact,
                        rtol=1e-9, atol=1e-12, max_step=max_step)
        if not sol.success:
            raise RuntimeError(sol.message)
        if sol.t_events[0].size == 0:
            break
        t0 = sol.t_events[0][0]
        if t0 <= t_precedent:
            raise RuntimeError("Le temps n'avance plus entre deux impacts.")
        v_moins = sol.y_events[0][0,1]
        impacts.append(t0)
        y0 = np.array([0.0, -e*v_moins])
    return impacts


print(f"premier impact exact = {np.sqrt(4/g):.12f} s")
for hmax in [0.20, 0.05, 0.01]:
    imp = simuler(hmax)
    print(f"max_step={hmax:.2f}  n={len(imp)}  t1={imp[0]:.12f}  t3={imp[2]:.12f}")
