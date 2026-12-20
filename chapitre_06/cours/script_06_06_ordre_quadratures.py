# Chapitre 6 – Script 6.6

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


f = np.exp
I_exact = np.e - 1.0

print("méthode          Q_32             erreur       ordre")
for nom, methode in [
    ("point milieu", point_milieu),
    ("trapèzes", trapezes),
    ("Simpson", simpson),
]:
    e16 = abs(methode(f, 0.0, 1.0, 16) - I_exact)
    q32 = methode(f, 0.0, 1.0, 32)
    e32 = abs(q32 - I_exact)
    p = np.log2(e16 / e32)
    print(f"{nom:13s} {q32:.12f}   {e32:.3e}   {p:.3f}")

# Sortie de référence :
# méthode          Q_32             erreur       ordre
# point milieu  1.718211913384   6.992e-05   2.000
# trapèzes      1.718421660316   1.398e-04   2.000
# Simpson       1.718281837562   9.103e-09   3.999
