# Chapitre 7 – Contrôle du script 7.20

import numpy as np
from scipy.integrate import solve_ivp

omega0, gamma, beta = 2*np.pi, 0.10, 0.30
T_inf = 20.0                         # °C


def derivee(t, y, alpha, delta):
    u, v, T = y
    return [v, -omega0**2*u - gamma*v + alpha*(T-T_inf),
            -beta*(T-T_inf) + delta*v**2]


def essai(rtol, atol, eps):
    """Calculer g en K et les sensibilités pour un pas relatif eps."""
    def g(alpha, delta):
        sol = solve_ivp(
            derivee, (0.0, 10.0), [1.0, 0.0, T_inf], args=(alpha, delta),
            method="RK45", rtol=rtol, atol=atol, dense_output=True,
        )
        if not sol.success:
            raise RuntimeError(sol.message)
        return sol.sol(10.0)[2] - T_inf

    alpha, delta = 0.50, 0.20
    g0 = g(alpha, delta)
    # Les deux paramètres sont positifs, donc p/(2*dp) = 1/(2*eps).
    da, dd = eps*alpha, eps*delta
    s_alpha = (g(alpha+da, delta) - g(alpha-da, delta)) / (2*eps*g0)
    s_delta = (g(alpha, delta+dd) - g(alpha, delta-dd)) / (2*eps*g0)
    return g0, s_alpha, s_delta


def main():
    rtol = 1e-9
    atol = np.array([1e-9, 1e-8, 1e-7])
    essais = [
        ("Script 7.20", rtol, atol, 0.01),
        ("atol scalaire", rtol, 1e-9, 0.01),
        ("Tolérances / 100", rtol/100, atol/100, 0.01),
        ("Puis pas / 2", rtol/100, atol/100, 0.005),
    ]
    print("Essai                    g (K)    |g-g_initial| (K)     S_alpha     S_delta")
    for i, (nom, r, a, eps) in enumerate(essais):
        g, sa, sd = essai(r, a, eps)
        chiffres = f"{sa:+.3e}  {sd:+.3e}"
        if i == 0:
            g_initial, chiffres_initiaux = g, chiffres
        print(f"{nom:17} {g:13.10f} {abs(g-g_initial):17.2e}    {chiffres}")
        if chiffres != chiffres_initiaux:
            raise ArithmeticError(f"Sensibilités modifiées à la précision affichée ({nom}).")


if __name__ == "__main__":
    main()
