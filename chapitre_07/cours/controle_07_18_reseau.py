# Chapitre 7 – Contrôle du script 7.18

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm


C1, C2 = 1.0, 200.0
R12, R1, R2 = 0.01, 1.0, 1.0
T_inf = 293.0
# Début (s), fin (s) et puissance constante (W) sur chaque intervalle.
intervalles = [(0.0, 5.0, 0.0), (5.0, 50.0, 200.0)]


def derivee(t, y, P):
    T1, T2 = y
    flux = (T1 - T2) / R12
    return [(-flux - (T1 - T_inf) / R1 + P) / C1,
            (flux - (T2 - T_inf) / R2) / C2]


def integrer(methode, rtol, atol):
    y = [T_inf, T_inf]
    for debut, fin, P in intervalles:
        sol = solve_ivp(derivee, (debut, fin), y, args=(P,),
                        method=methode, rtol=rtol, atol=atol)
        if not sol.success:
            raise RuntimeError(sol.message)
        y = sol.y[:, -1]
    return y


def par_exponentielle():
    # Après soustraction de T_inf, theta' = A theta + (P/C1, 0).
    A = np.array([[-(1/R12 + 1/R1) / C1, 1/(R12*C1)],
                  [1/(R12*C2), -(1/R12 + 1/R2) / C2]])
    theta = np.zeros(2)
    for debut, fin, P in intervalles:
        equilibre = np.linalg.solve(A, [-P / C1, 0.0])
        theta = equilibre + expm((fin - debut) * A) @ (theta - equilibre)
    return T_inf + theta


def main():
    rtol, atol = 1e-6, 1e-9
    rk45 = integrer("RK45", rtol, atol)[0]
    bdf = integrer("BDF", rtol, atol)[0]
    radau = integrer("Radau", 1e-9, 1e-12)
    reference = integrer("Radau", 1e-11, 1e-14)
    direct = par_exponentielle()
    ecart = abs(radau[0] - reference[0])
    echelle = atol + rtol * abs(bdf)

    print("Température T1 à 50 s")
    print(f"Radau (1e-9, 1e-12)    {radau[0]:.12f} K")
    print(f"Radau (1e-11, 1e-14)   {reference[0]:.12f} K")
    print(f"Exponentielle          {direct[0]:.12f} K")
    print(f"Variation entre les deux calculs Radau   {ecart:.3e} K")
    print(f"Écart entre RK45 et BDF                 {abs(rk45 - bdf):.3e} K")
    for nom, T1 in [("RK45", rk45), ("BDF", bdf)]:
        print(f"{nom:4s}   {T1:.6f} K   écart à Radau   {abs(T1 - reference[0]):.3e} K")
    print(f"Échelle locale finale de BDF pour T1    {echelle:.3e} K")

    # Comparer les deux températures sans tolérance relative sur les kelvins.
    np.testing.assert_allclose(reference, direct, rtol=0, atol=1e-9)
    if ecart >= 1e-9:
        raise ArithmeticError("La variation de T1 avec Radau atteint 1e-9 K.")


if __name__ == "__main__":
    main()
