# Chapitre 3 – Script 3.15

import numpy as np

from scipy import optimize

T_amb, T_src = 22.0, 78.0       # degC
T_mes, x_mes = 30.6, 0.30       # degC, m
T_ctrl, x_ctrl = 38.244269, 0.20

def residu_thermique(ell):
    return ((T_src - T_amb) * np.exp(-x_mes / ell)
            - (T_mes - T_amb))

# Référence analytique du modèle.
ratio = (T_mes - T_amb) / (T_src - T_amb)
ell_ref = -x_mes / np.log(ratio)

for methode in ("brentq", "toms748"):
    sol = optimize.root_scalar(
        residu_thermique, bracket=(0.05, 0.50),
        method=methode, xtol=1e-12, rtol=1e-12)
    if not sol.converged:
        raise RuntimeError(f"{methode} : {sol.flag}")

    print(f"{methode:7s} ell={sol.root:.9f} m")
    print(f"         |résidu|={abs(residu_thermique(sol.root)):.2e} K, "
          f"écart réf.={abs(sol.root - ell_ref):.2e} m")
    T_pred = T_amb + (T_src - T_amb)*np.exp(-x_ctrl / sol.root)
    print(f"         écart au contrôle={T_ctrl - T_pred:+.4f} K")

# Sortie de référence
# brentq  ell=0.160120454 m
#          |résidu|=3.98e-12 K, écart réf.=3.96e-14 m
#          écart au contrôle=+0.1849 K
# toms748 ell=0.160120454 m
#          |résidu|=0.00e+00 K, écart réf.=0.00e+00 m
#          écart au contrôle=+0.1849 K
