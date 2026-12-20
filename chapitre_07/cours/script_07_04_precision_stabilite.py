# Chapitre 7 – Script 7.4

from ch7_algorithmes import (
    euler_explicite, rk2_heun, rk4
)

import numpy as np


def f_dissipatif(t, y, params=None):
    return -100.0*y


def f_oscillateur(t, y, omega):
    u, v = y
    return np.array([v, -omega**2*u])


methodes = [("Euler", euler_explicite), ("Heun", rk2_heun), ("RK4", rk4)]

print("Cas dissipatif : erreur finale")
for h in [0.025, 0.020, 0.010, 0.005]:
    t = np.linspace(0.0, 0.1, round(0.1/h)+1)
    valeurs = []
    for nom, methode in methodes:
        y = methode(f_dissipatif, t, 1.0)
        valeurs.append(abs(y[-1] - np.exp(-10.0)))
    print(f"h={h:0.3f}  Euler={valeurs[0]:.2e}  Heun={valeurs[1]:.2e}  RK4={valeurs[2]:.2e}")

print("\nOscillateur : erreur en u et dérive relative d'énergie")
omega, T = 20.0, 2.0
for h in [0.050, 0.025]:
    t = np.linspace(0.0, T, round(T/h)+1)
    for nom, methode in methodes:
        y = methode(f_oscillateur, t, np.array([1.0, 0.0]), omega)
        E = 0.5*(y[:,1]**2 + (omega*y[:,0])**2)
        erreur = abs(y[-1,0] - np.cos(omega*T))
        derive = np.max(np.abs(E/E[0] - 1.0))
        print(f"h={h:0.3f}  {nom:5s}  erreur={erreur:.2e}  dérive E={derive:.2e}")
