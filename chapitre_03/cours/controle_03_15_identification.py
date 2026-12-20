# Chapitre 3 – Contrôle du script 3.15

import numpy as np
from scipy.optimize import root_scalar

T_amb, T_src, T_mes = 22.0, 78.0, 30.6     # °C
x_mes = 0.30                              # m


def residu(ell):
    return (T_src - T_amb)*np.exp(-x_mes/ell) - (T_mes - T_amb)


def main():
    rapport = (T_mes - T_amb) / (T_src - T_amb)
    ell_ref = -x_mes / np.log(rapport)
    print(f"Référence analytique évaluée en binary64   {ell_ref:.12f} m")
    print("Méthode    xtol (m)      ell (m)       |ell-ell_ref| (m)   |résidu| (K)")

    # Conserver le même intervalle et la même tolérance relative.
    for xtol in (1e-12, 1e-5):
        for methode in ("brentq", "toms748"):
            sol = root_scalar(residu, bracket=(0.05, 0.50), method=methode,
                              xtol=xtol, rtol=1e-12)
            if not sol.converged:
                raise RuntimeError(f"{methode} : {sol.flag}")
            ecart = abs(sol.root - ell_ref)
            print(f"{methode:8s}   {xtol:.0e}     {sol.root:.12f}"
                  f"      {ecart:.3e}        {abs(residu(sol.root)):.3e}")
            # Ce seuil porte sur cet exemple et sur la référence calculée.
            if xtol == 1e-5 and (not np.isfinite(ecart) or ecart >= 4e-8):
                raise ArithmeticError(f"Écart hors du domaine attendu pour {methode}.")


if __name__ == "__main__":
    main()
