# Chapitre 6 – Script 6.5

import numpy as np


def point_milieu(f, a, b, N):
    h = (b - a) / N
    x = a + (np.arange(N) + 0.5) * h
    return h * np.sum(f(x))


def trapezes(f, a, b, N):
    h = (b - a) / N
    x = np.linspace(a, b, N + 1)
    y = f(x)
    return h * (0.5*y[0] + np.sum(y[1:-1]) + 0.5*y[-1])


def simpson(f, a, b, N):
    if N < 2 or N % 2 != 0:
        raise ValueError("N doit être un entier positif pair.")
    h = (b - a) / N
    x = np.linspace(a, b, N + 1)
    y = f(x)
    return (h / 3.0) * (
        y[0] + y[-1]
        + 4.0*np.sum(y[1:-1:2])
        + 2.0*np.sum(y[2:-1:2]))

# Ce fichier définit les trois quadratures composites ; il n'affiche aucune sortie.
