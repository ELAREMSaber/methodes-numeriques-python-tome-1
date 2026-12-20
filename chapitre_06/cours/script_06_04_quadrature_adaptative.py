# Chapitre 6 – Script 6.4

import numpy as np
from scipy.integrate import quad


def f(x):
    return np.exp(-80.0 * (x - 0.35)**2) + 0.2 * np.sin(5.0 * x)


resultat = quad(
    f, 0.0, 1.0,
    epsabs=1e-10, epsrel=1e-10,
    full_output=True,
)
# Un message supplémentaire signale une difficulté de convergence.
if len(resultat) > 3:
    raise RuntimeError(resultat[3])
I, estimation, info = resultat

print(f"intégrale        = {I:.12f}")
print(f"erreur estimée   = {estimation:.3e}")
print(f"évaluations de f = {info['neval']}")

# Sortie de référence :
# intégrale        = 0.226818931523
# erreur estimée   = 3.666e-15
# évaluations de f = 147
