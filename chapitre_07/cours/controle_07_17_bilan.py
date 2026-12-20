# Chapitre 7 – Contrôle du script 7.17

import numpy as np
from scipy.integrate import cumulative_trapezoid


# m = c = 1, k = 100. L'état initial est (u, v) = (1, 0).
def solution_exacte(t):
    omega_d = np.sqrt(100.0 - 0.25)
    a = np.exp(-t / 2)
    b = np.sin(omega_d * t) / omega_d
    return a * (np.cos(omega_d * t) + b / 2), -100 * a * b


def rk4(t):
    def f(y):
        u, v = y
        return np.array([v, -v - 100 * u])

    etats = np.empty((len(t), 2))
    etats[0] = 1.0, 0.0
    for i, h in enumerate(np.diff(t)):
        y = etats[i]
        k1 = f(y)
        k2 = f(y + h * k1 / 2)
        k3 = f(y + h * k2 / 2)
        k4 = f(y + h * k3)
        etats[i + 1] = y + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    return etats[:, 0], etats[:, 1]


def defaut(t, u, v):
    energie = (v**2 + 100 * u**2) / 2
    dissipation = cumulative_trapezoid(v**2, t, initial=0.0)
    return np.max(np.abs((energie + dissipation) / energie[0] - 1))


def main():
    periode = 2 * np.pi / 10  # Oscillateur non amorti
    defauts = []
    print("Défaut maximal rapporté à l'énergie initiale")
    print("Instants    États exacts        RK4")
    for n in (161, 321, 641):
        t = np.linspace(0.0, 4 * periode, n)
        quadrature = defaut(t, *solution_exacte(t))
        bilan_rk4 = defaut(t, *rk4(t))
        print(f"{n:8d}    {quadrature:.6e}    {bilan_rk4:.6e}")
        defauts.append(bilan_rk4)
        # Pour ces trois grilles, les deux défauts diffèrent de moins de 1 %.
        np.testing.assert_allclose(bilan_rk4, quadrature, rtol=0.01, atol=0)

    rapports = np.array(defauts[:-1]) / defauts[1:]
    print(f"Rapports par division du pas par deux   {rapports[0]:.4f}   {rapports[1]:.4f}")
    np.testing.assert_allclose(rapports, 4.0, rtol=0.01, atol=0)


if __name__ == "__main__":
    main()
