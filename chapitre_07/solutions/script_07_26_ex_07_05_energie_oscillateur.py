# Chapitre 7 – Script 7.26 – Solution 7.5

from ch7_algorithmes import (
    euler_explicite, rk4
)

import numpy as np


def f_osc(t, y, omega):
    return np.array([y[1], -omega**2*y[0]])


def energie(y, omega):
    return 0.5*y[:,1]**2 + 0.5*(omega*y[:,0])**2


omega, T = 2.0, 50.0
y0 = np.array([1.0, 0.0])
for h in [0.20, 0.10, 0.05]:
    t = np.linspace(0.0, T, round(T/h)+1)
    for nom, methode in [("Euler", euler_explicite), ("RK4", rk4)]:
        y = methode(f_osc, t, y0, omega)
        E = energie(y, omega)
        derive = np.max(np.abs(E/E[0]-1.0))
        print(f"h={h:.2f} {nom:5s} dérive E={derive:.3e} u(T)={y[-1,0]:+.6f}")
