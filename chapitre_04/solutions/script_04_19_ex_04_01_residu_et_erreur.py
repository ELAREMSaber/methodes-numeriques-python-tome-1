# Chapitre 4 – Script 4.19 – Solution 4.1

def norme2(v):
    return float(np.linalg.norm(v, 2))

import numpy as np

def diagnostics(A, b, x_star, x_hat, ordre):
    r = b - A @ x_hat
    nr = norme2(r) if ordre == 2 else float(np.linalg.norm(r, ordre))
    nb = float(np.linalg.norm(b, ordre))
    denom = (np.linalg.norm(A, ordre) * np.linalg.norm(x_hat, ordre)
             + nb)
    erreur_avant = (np.linalg.norm(x_hat - x_star, ordre)
                    / np.linalg.norm(x_star, ordre))
    return erreur_avant, nr / nb, nr / denom

if __name__ == "__main__":
    A = np.array([[1.0, 1.0],
                  [1.0, 1.0 + 1.0e-8]])
    x_star = np.ones(2)
    b = A @ x_star
    # Choisir volontairement une approximation éloignée de la solution de référence.
    x_hat = np.array([2.0, 0.0])

    r = b - A @ x_hat
    # Garder les mêmes normes dans chaque quotient avant de comparer les diagnostics.
    for nom, ordre in (("2", 2), ("inf", np.inf)):
        ea, eta_b, eta_ab = diagnostics(A, b, x_star, x_hat, ordre)
        print(f"norme {nom}: erreur avant={ea:.3e}, "
              f"eta_b={eta_b:.3e}, eta_A,b={eta_ab:.3e}")
    print(f"cond_2(A) = {np.linalg.cond(A, 2):.3e}")
