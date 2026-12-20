# Chapitre 2 – Script 2.11

import numpy as np

def modele(x, amb, src, ell):
    return amb + (src - amb) * np.exp(-x / ell)

donnees = np.array([0.30, 22.0, 78.0, 0.160], dtype=np.float64)
x, amb, src, ell = donnees
B_amb, B_src, B_ell = 0.2, 0.3, 0.005

a = np.exp(-x / ell)
contributions = np.array([
    (1.0 - a) * B_amb,
    a * B_src,
    (src - amb) * a * x / ell**2 * B_ell,
])

T0 = modele(x, amb, src, ell)
Tmin = modele(x, amb-B_amb, src-B_src, ell-B_ell)
Tmax = modele(x, amb+B_amb, src+B_src, ell+B_ell)

x32, amb32, src32, ell32 = donnees.astype(np.float32)
T32 = modele(x32, amb32, src32, ell32)
ecart = abs(T0 - np.float64(T32))

print(f"T0 = {T0:.4f} °C")
print(f"contribution de Tamb = {contributions[0]:.4f} °C")
print(f"contribution de Tsrc = {contributions[1]:.4f} °C")
print(f"contribution de ell  = {contributions[2]:.4f} °C")
print(f"U_lin = {contributions.sum():.4f} °C")
print(f"intervalle = [{Tmin:.4f}, {Tmax:.4f}] °C")
print(f"Écart entre formats = {ecart:.3e} K")
