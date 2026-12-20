# Chapitre 7 – Script 7.15

import numpy as np
from scipy.integrate import solve_ivp


def f_osc(t, y, omega):
    return np.array([y[1], -omega**2*y[0]])


def f_rapide(t, y):
    return -100.0*y


def comparer(nom_cas, fun, y0, exact, args=()):
    grille = np.linspace(0.0, 2.0, 1001)
    for methode in ["RK45", "DOP853", "Radau", "BDF"]:
        sol = solve_ivp(fun, (0.0, 2.0), y0, args=args,
                        method=methode, rtol=1e-7, atol=1e-10,
                        dense_output=True)
        if not sol.success:
            raise RuntimeError(sol.message)
        erreur = np.max(np.abs(sol.sol(grille)[0] - exact(grille)))
        print(f"{nom_cas:9s} {methode:6s}  nfev={sol.nfev:4d}  err={erreur:.2e}")


comparer("oscillant", f_osc, [1.0, 0.0],
         lambda t: np.cos(2*np.pi*t), args=(2*np.pi,))
comparer("rapide", f_rapide, [1.0], lambda t: np.exp(-100.0*t))
