# Chapitre 7 – Script 7.7

import numpy as np
from ch7_algorithmes import (
    euler_implicite, crank_nicolson
)

def f_cubique(t, y, params=None):
    return -y**3

t = np.linspace(0.0, 1.0, 21)
print("méthode           erreur finale   max résidu des pas")
for nom, methode, theta in [
    ("Euler implicite", euler_implicite, 1.0),
    ("Crank-Nicolson", crank_nicolson, 0.5),
]:
    y = methode(f_cubique, t, [1.0])[:, 0]
    h = np.diff(t)
    r = y[1:] - y[:-1] + h*((1-theta)*y[:-1]**3 + theta*y[1:]**3)
    erreur = abs(y[-1] - 1.0/np.sqrt(3.0))
    print(f"{nom:16s} {erreur:.3e}       {np.max(np.abs(r)):.2e}")
