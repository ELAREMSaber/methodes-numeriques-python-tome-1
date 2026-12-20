# Chapitre 7 – Script 7.17

from ch7_algorithmes import (
    euler_explicite, rk4, euler_implicite
)

import numpy as np
from scipy.integrate import cumulative_trapezoid


def derivee_oscillateur(t, y, params):
    m, c, k = params
    u, v = y
    return np.array([v, -(c*v + k*u)/m])


def energie(y, params):
    m, _, k = params
    return 0.5*m*y[:, 1]**2 + 0.5*k*y[:, 0]**2


params = (1.0, 1.0, 100.0)
periode = 2.0*np.pi / 10.0
t = np.linspace(0.0, 4.0*periode, 161)
y0 = np.array([1.0, 0.0])

methodes = [
    ("Euler", euler_explicite),
    ("RK4", rk4),
    ("Euler implicite", euler_implicite),
]
for nom, methode in methodes:
    y = methode(derivee_oscillateur, t, y0, params=params)
    E = energie(y, params)
    D = cumulative_trapezoid(params[1]*y[:, 1]**2, t, initial=0.0)
    defaut = np.max(np.abs((E + D)/E[0] - 1.0))
    monotone = np.all(np.diff(E) <= 1e-12)
    print(f"{nom:15s}  monotone={monotone!s:5}  défaut={defaut:.3e}")
