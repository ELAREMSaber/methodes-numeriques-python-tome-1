# Chapitre 6 – Script 6.15 – Solution 6.13

import numpy as np
from scipy.integrate import quad


def f(x):
    return np.exp(-80.0 * (x - 0.35)**2) + 0.2 * np.sin(5.0 * x)


print("tol       valeur            estimation    évaluations")
for tol in [1e-6, 1e-9, 1e-12]:
    resultat = quad(
        f, 0.0, 1.0,
        epsabs=tol, epsrel=tol,
        full_output=True,
    )
    if len(resultat) > 3:
        raise RuntimeError(resultat[3])
    value, estimate, info = resultat
    print(f"{tol:1.0e}  {value:.12f}   {estimate:.2e}      {info['neval']:3d}")

# Sortie de référence :
# tol       valeur            estimation    évaluations
# 1e-06  0.226818931523   9.52e-08       63
# 1e-09  0.226818931523   3.55e-10      105
# 1e-12  0.226818931523   3.67e-15      147
