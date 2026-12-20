# Chapitre 7 – Script 7.6

import numpy as np
from scipy.optimize import root


def resoudre_pas(G, x0, tol_f=1e-12, xtol=1e-8, maxfev=200):
    sol = root(G, x0, method="hybr",
               options={"xtol": xtol, "maxfev": maxfev})
    r = np.asarray(G(sol.x))       # contrôle indépendant du statut
    if not (np.all(np.isfinite(sol.x)) and np.all(np.isfinite(r))):
        raise RuntimeError("Pas implicite : valeur non finie.")
    if not sol.success:
        raise RuntimeError(f"Pas implicite : {sol.message}")
    if np.linalg.norm(r, np.inf) > tol_f:
        raise RuntimeError("Pas implicite : résidu trop grand.")
    return sol.x


def euler_implicite(f, t, y0, params=None, tol_f=1e-12):
    y = np.empty((len(t), len(y0)))
    y[0] = y0
    for n in range(len(t)-1):
        h, yn = t[n+1]-t[n], y[n].copy()
        # Résoudre G(x) = 0 à partir de l'état connu.
        G = lambda x: x - yn - h*f(t[n+1], x, params)
        y[n+1] = resoudre_pas(G, yn, tol_f)
    return y


def crank_nicolson(f, t, y0, params=None, tol_f=1e-12):
    y = np.empty((len(t), len(y0)))
    y[0] = y0
    for n in range(len(t)-1):
        h, yn = t[n+1]-t[n], y[n].copy()
        fn = f(t[n], yn, params)
        G = lambda x: x - yn - h*(fn + f(t[n+1], x, params))/2
        y[n+1] = resoudre_pas(G, yn, tol_f)
    return y
