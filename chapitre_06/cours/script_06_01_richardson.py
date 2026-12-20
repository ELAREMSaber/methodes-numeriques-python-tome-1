# Chapitre 6 – Script 6.1

import numpy as np


def diff_avant(f, x, h):
    return (f(x + h) - f(x)) / h


def diff_centree(f, x, h):
    return (f(x + h) - f(x - h)) / (2.0 * h)


def diff_centree_4(f, x, h):
    return (-f(x + 2*h) + 8*f(x + h)
            - 8*f(x - h) + f(x - 2*h)) / (12.0 * h)


def richardson_centree(f, x, h):
    # La différence centrée est d'ordre 2 : 2**2 - 1 = 3.
    D_h = diff_centree(f, x, h)
    D_h2 = diff_centree(f, x, h / 2.0)
    return D_h2 + (D_h2 - D_h) / 3.0


f = np.exp
x, h = 1.0, 0.1
exact = np.exp(x)

for nom, methode in [
    ("avant", diff_avant),
    ("centrée", diff_centree),
    ("centrée ordre 4", diff_centree_4),
    ("Richardson", richardson_centree),
]:
    valeur = methode(f, x, h)
    print(f"{nom:16s} erreur = {abs(valeur - exact):.3e}")

# Sortie de référence :
# avant            erreur = 1.406e-01
# centrée          erreur = 4.533e-03
# centrée ordre 4  erreur = 9.072e-06
# Richardson       erreur = 5.665e-07
