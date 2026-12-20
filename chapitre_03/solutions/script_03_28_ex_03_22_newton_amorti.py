# Chapitre 3 – Script 3.28 – Solution 3.22

import numpy as np

def newton_amorti(x0, tol_f=1e-12, max_iter=40):
    x = x0

    for k in range(max_iter + 1):
        fx = np.arctan(x)
        if abs(fx) <= tol_f:
            return x, k
        if k == max_iter:
            break

        s = -(1.0 + x*x) * fx       # pas de Newton
        phi = 0.5 * fx*fx
        alpha = 1.0

        # Essayer au plus 40 pas, en divisant alpha par deux.
        for recherche in range(40):
            xn = x + alpha*s
            phi_n = 0.5*np.arctan(xn)**2
            if phi_n <= phi - 1e-4*alpha*fx*fx:
                break
            alpha *= 0.5
        else:
            raise RuntimeError("Recherche de pas sans succès.")

        if xn == x:
            raise RuntimeError("Stagnation avant le seuil résiduel.")
        pas = xn - x
        x = xn
        print(f"{k+1}: alpha={alpha:.2f}, pas={pas:.3e}")
        print(f"   |f|={abs(np.arctan(x)):.2e}, phi={phi_n:.2e}")

    raise RuntimeError("Nombre maximal d'itérations atteint.")


x = 1.5
for k in range(8):
    x -= (1.0 + x*x) * np.arctan(x)
print(f"Newton pur, 8 pas : |f|={abs(np.arctan(x)):.2e}, "
      f"phi={0.5*np.arctan(x)**2:.2e}")

x, k = newton_amorti(1.5, max_iter=40)
print(f"convergence en {k} corrections")
