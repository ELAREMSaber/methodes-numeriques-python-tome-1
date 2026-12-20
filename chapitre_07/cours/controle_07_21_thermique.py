# Chapitre 7 – Contrôle du script 7.21

import numpy as np
from scipy.integrate import solve_ivp, trapezoid
from scipy.optimize import brentq

C1, C2 = 100.0, 500.0       # J/K
G12, Ga = 10.0, 2.0         # W/K
P = 80.0                    # W
T_amb, seuil = 22.0, 50.0   # °C


def derivee(t, y):
    T1, T2 = y
    return [(P - G12*(T1-T2)) / C1, (G12*(T1-T2) - Ga*(T2-T_amb)) / C2]


def franchissement(t, y):
    return y[1] - seuil


franchissement.direction = 1


def T2_ref(t):
    """Solution analytique en °C pour les deux températures initiales égales à T_amb."""
    a = G12/C1 + (G12+Ga)/C2
    b = G12*Ga/(C1*C2)
    d = np.sqrt(a*a - 4*b)
    rf, rs = (a+d)/2, 2*b/(a+d)
    return T_amb + (P/Ga)*(1-(rf*np.exp(-rs*t)-rs*np.exp(-rf*t))/(rf-rs))


def essai(t, date_ref, rtol, atol):
    sol = solve_ivp(
        derivee, (t[0], t[-1]), [T_amb, T_amb], method="BDF",
        rtol=rtol, atol=atol, events=franchissement, dense_output=True,
    )
    if not sol.success:
        raise RuntimeError(sol.message)
    if sol.t_events[0].size != 1:
        raise RuntimeError("Un seul franchissement ascendant est attendu.")
    T1, T2 = sol.sol(t)
    energie = C1*(T1-T_amb) + C2*(T2-T_amb)
    chaleur = trapezoid(P - Ga*(T2-T_amb), x=t)
    bilan = energie[-1] - energie[0] - chaleur
    ecart_T2 = np.max(np.abs(T2 - T2_ref(t)))
    ecart_date = abs(sol.t_events[0][0] - date_ref)
    print(f"rtol = {rtol:.0e}, atol = {atol:.0e} K")
    print(f"  Écart maximal sur T2   = {ecart_T2:.3e} K")
    print(f"  Écart sur la date      = {ecart_date:.3e} s")
    print(f"  Défaut du bilan        = {bilan:+.3e} J")
    return ecart_T2, ecart_date


def main():
    t = np.linspace(0.0, 1000.0, 4001)
    date_ref = brentq(lambda s: T2_ref(s) - seuil, t[0], t[-1])
    print(f"Franchissement de référence à {date_ref:.9f} s")
    e1, d1 = essai(t, date_ref, 1e-8, 1e-9)
    e2, d2 = essai(t, date_ref, 1e-10, 1e-11)
    # La quadrature du bilan conserve le même pas dans les deux essais.
    if not (e2 < e1 and d2 < d1):
        raise ArithmeticError("Les deux écarts à la référence devraient ici diminuer.")


if __name__ == "__main__":
    main()
