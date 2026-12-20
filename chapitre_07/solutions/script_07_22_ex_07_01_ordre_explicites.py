# Chapitre 7 – Script 7.22 – Solution 7.1

from ch7_algorithmes import (
    euler_explicite, rk2_heun, rk4
)

import numpy as np


def f_ordre(t, y, params=None):
    return -2.0*y + np.sin(t)


def y_exacte(t):
    return 1.2*np.exp(-2*t) + 0.2*(2*np.sin(t)-np.cos(t))


hs = [0.5/(2**k) for k in range(7)]
erreurs = {"Euler": [], "RK2": [], "RK4": []}
methodes = [("Euler", euler_explicite), ("RK2", rk2_heun), ("RK4", rk4)]

for h in hs:
    t = np.linspace(0.0, 5.0, round(5.0/h)+1)
    for nom, methode in methodes:
        y = methode(f_ordre, t, 1.0)
        erreurs[nom].append(abs(y[-1]-y_exacte(5.0)))

print("méthode  ordres observés")
for nom in ["Euler", "RK2", "RK4"]:
    e = np.array(erreurs[nom])
    p = np.log2(e[:-1]/e[1:])
    print(f"{nom:6s}  {np.array2string(p, precision=3)}")
