# Chapitre 7 – Script 7.31 – Solution 7.10

import numpy as np
from scipy.integrate import solve_ivp

A = np.array([[-1001.0, 1000.0], [0.0, -1.0]])

def f(t, y):
    return A @ y


def euler_lineaire(y0, T, h, implicite=False):
    N = round(T/h)
    y = np.empty((N+1, 2)); y[0] = y0
    M = np.eye(2) - h*A
    for n in range(N):
        if implicite:
            y[n+1] = np.linalg.solve(M, y[n])
        else:
            y[n+1] = y[n] + h*A@y[n]
    return y


y0, T = np.array([0.0, 1.0]), 1.0
for h in [1e-3, 2e-3, 5e-3, 1e-2]:
    yE = euler_lineaire(y0, T, h)
    yI = euler_lineaire(y0, T, h, implicite=True)
    print(f"h={h:.0e}  max||y_E||={np.max(np.linalg.norm(yE,axis=1)):.3e}  "
          f"||y_I(T)||={np.linalg.norm(yI[-1]):.3e}")

exact = np.array([np.exp(-1)-np.exp(-1001), np.exp(-1)])
for methode in ["RK45", "BDF"]:
    sol = solve_ivp(f, (0.0, T), y0, method=methode, rtol=1e-6, atol=1e-9)
    if not sol.success:
        raise RuntimeError(sol.message)
    erreur = np.linalg.norm(sol.y[:,-1]-exact)
    # Sans t_eval ni événement : compter les pas acceptés.
    pas = sol.t.size - 1
    print(f"{methode:4s}  pas={pas:3d}  nfev={sol.nfev:4d}  "
          f"njev={sol.njev:2d}  nlu={sol.nlu:2d}")
    print(f"      erreur(T)={erreur:.3e}")
