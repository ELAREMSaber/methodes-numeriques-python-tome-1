# Chapitre 7 – Script 7.33 – Solution 7.13

from ch7_algorithmes import (
    euler_explicite, rk4
)

import numpy as np


def f_osc(t, y, omega):
    return np.array([y[1], -omega**2*y[0]])


def cn_lineaire(t, y0, omega):
    A = np.array([[0.0, 1.0], [-omega**2, 0.0]])
    y = np.empty((len(t), 2)); y[0] = y0
    for n in range(len(t)-1):
        h = t[n+1]-t[n]
        y[n+1] = np.linalg.solve(np.eye(2)-h*A/2, (np.eye(2)+h*A/2)@y[n])
    return y


def derive_energie(y, omega):
    E = 0.5*y[:,1]**2 + 0.5*(omega*y[:,0])**2
    return np.max(np.abs(E/E[0]-1.0))


omega, T = 2.0, 50.0
y0 = np.array([1.0, 0.0])
for h in [0.20, 0.10, 0.05]:
    t = np.linspace(0.0, T, round(T/h)+1)
    yE = euler_explicite(f_osc, t, y0, omega)
    y4 = rk4(f_osc, t, y0, omega)
    yC = cn_lineaire(t, y0, omega)
    print(f"h={h:.2f}  Euler={derive_energie(yE,omega):.3e}  "
          f"RK4={derive_energie(y4,omega):.3e}  CN={derive_energie(yC,omega):.3e}")
