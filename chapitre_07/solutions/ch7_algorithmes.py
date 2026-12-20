# Chapitre 7 – Fonctions des scripts 7.1 à 7.3, 7.6, 7.10, 7.22 et 7.27

import numpy as np
from scipy.optimize import root


def euler_explicite(f, t, y0, params=None):
    y = np.empty((len(t),) + np.shape(y0), dtype=float)
    y[0] = y0
    for n in range(len(t)-1):
        h = t[n+1] - t[n]
        # Prolonger sur le pas la pente calculée au départ.
        y[n+1] = y[n] + h*f(t[n], y[n], params)
    return y


def rk2_point_milieu(f, t, y0, params=None):
    y = np.empty((len(t),) + np.shape(y0), dtype=float)
    y[0] = y0
    for n in range(len(t)-1):
        h, tn, yn = t[n+1]-t[n], t[n], y[n]
        k1 = f(tn, yn, params)
        # Prédire l'état au milieu du pas, puis y évaluer la pente.
        k2 = f(tn+h/2, yn+h*k1/2, params)
        # La pente k2 donne l'incrément h*k2.
        y[n+1] = yn + h*k2
    return y


def rk2_heun(f, t, y0, params=None):
    y = np.empty((len(t),) + np.shape(y0), dtype=float)
    y[0] = y0
    for n in range(len(t)-1):
        h, tn, yn = t[n+1]-t[n], t[n], y[n]
        k1 = f(tn, yn, params)
        # La seconde pente utilise une prédiction d'Euler en fin de pas.
        k2 = f(tn+h, yn+h*k1, params)
        # Avancer avec la moyenne des deux pentes.
        y[n+1] = yn + h*(k1+k2)/2
    return y


def rk4(f, t, y0, params=None):
    y = np.empty((len(t),) + np.shape(y0), dtype=float)
    y[0] = y0
    for n in range(len(t)-1):
        h, tn, yn = t[n+1]-t[n], t[n], y[n]
        k1 = f(tn,       yn,          params)
        # Au milieu du pas, on évalue la pente en deux états distincts.
        k2 = f(tn+h/2,   yn+h*k1/2,   params)
        k3 = f(tn+h/2,   yn+h*k2/2,   params)
        k4 = f(tn+h,     yn+h*k3,     params)
        # Combiner les pentes, puis multiplier par h pour avancer.
        y[n+1] = yn + h*(k1 + 2*k2 + 2*k3 + k4)/6
    return y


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


def derivee_oscillateur_amorti(t, y, m, c, k):
    u, v = y
    return np.array([
        v,
        -(c*v + k*u) / m,
    ])


def f_ordre(t, y, params=None):
    return -2.0*y + np.sin(t)


def y_exacte(t):
    return 1.2*np.exp(-2*t) + 0.2*(2*np.sin(t)-np.cos(t))


def solution_exacte(t):
    return 1.0/np.sqrt(1.0+2.0*t)
