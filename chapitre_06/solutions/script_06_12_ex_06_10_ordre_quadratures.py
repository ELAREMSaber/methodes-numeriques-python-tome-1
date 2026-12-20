# Chapitre 6 – Script 6.12 – Solution 6.10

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

import matplotlib.pyplot as plt

N_values = 2**np.arange(3, 10)
h_values = 1.0 / N_values
for nom, methode, style in [
    ("point milieu", point_milieu, "ko-"),
    ("trapèzes", trapezes, "ks--"),
    ("Simpson", simpson, "k^-."),
]:
    erreurs = np.array([abs(methode(np.exp, 0.0, 1.0, N)
                           - (np.e - 1.0)) for N in N_values])
    retenus = erreurs > 1e-13
    pente, _ = np.polyfit(np.log(h_values[retenus]),
                          np.log(erreurs[retenus]), 1)
    print(f"{nom:12s} : ordre = {pente:.3f}")
    plt.loglog(h_values, erreurs, style, label=nom)
plt.xlabel("Pas h")
plt.ylabel("Erreur absolue")
plt.legend()
plt.grid(True, alpha=0.25)
plt.show()

# Sortie de référence :
# point milieu : ordre = 2.000
# trapèzes     : ordre = 2.000
# Simpson      : ordre = 4.000
