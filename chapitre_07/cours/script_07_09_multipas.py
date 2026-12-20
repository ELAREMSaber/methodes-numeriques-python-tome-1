# Chapitre 7 – Script 7.9

import numpy as np


def demarrage_rk4(a, y, h):
    k1 = a*y
    k2 = a*(y + h*k1/2)
    k3 = a*(y + h*k2/2)
    k4 = a*(y + h*k3)
    return y + h*(k1 + 2*k2 + 2*k3 + k4)/6


def ab2(a, t, y0):
    h = t[1] - t[0]
    y = np.empty(len(t)); y[0] = y0
    y[1] = demarrage_rk4(a, y0, h)
    for n in range(1, len(t)-1):
        y[n+1] = y[n] + h*(3*a*y[n] - a*y[n-1])/2
    return y


def ab2_am2(a, t, y0):
    h = t[1] - t[0]
    y = np.empty(len(t)); y[0] = y0
    y[1] = demarrage_rk4(a, y0, h)
    for n in range(1, len(t)-1):
        # Prédiction AB2 à partir des deux derniers états.
        pred = y[n] + h*(3*a*y[n] - a*y[n-1])/2
        # Une seule correction ne résout pas l'équation AM2.
        y[n+1] = y[n] + h*(a*y[n] + a*pred)/2
    return y


def bdf2(a, t, y0):
    h = t[1] - t[0]
    y = np.empty(len(t)); y[0] = y0
    y[1] = y0/(1.0 - h*a)       # amorçage Euler implicite
    for n in range(1, len(t)-1):
        # Résolution algébrique propre au cas linéaire y'=a*y.
        y[n+1] = (4*y[n] - y[n-1])/(3.0 - 2*h*a)
    return y


for a, T, h in [(-1.0, 10.0, 0.1), (-100.0, 0.1, 0.025),
                 (-100.0, 0.1, 0.00625)]:
    t = np.linspace(0.0, T, round(T/h)+1)
    exact = np.exp(a*T)
    print(f"a={a:6.1f}, h={h:g}")
    for nom, methode in [("AB2", ab2), ("AB2-AM2", ab2_am2), ("BDF2", bdf2)]:
        y = methode(a, t, 1.0)
        print(f"  {nom:8s} erreur finale = {abs(y[-1]-exact):.3e}")
