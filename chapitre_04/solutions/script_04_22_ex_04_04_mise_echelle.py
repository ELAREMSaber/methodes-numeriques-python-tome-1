# Chapitre 4 – Script 4.22 – Solution 4.4

import numpy as np

if __name__ == "__main__":
    A = np.array([[1.0e6, 2.0, 0.0],
                  [3.0,  1.0e-3, 1.0],
                  [0.0,  4.0, 1.0e2]])
    b = np.array([1.0e6, 1.0, 1.0e2])

    x = np.linalg.solve(A, b)

    # Bornes décimales supérieures des valeurs absolues de x.
    Dx = np.diag([1.0, 1.0e2, 1.0e1])

    A_tilde = A @ Dx
    x_tilde = np.linalg.solve(A_tilde, b)
    # Revenir aux inconnues d'origine avant de contrôler le système initial.
    x_rec = Dx @ x_tilde

    kA = float(np.linalg.cond(A, 2))
    kAt = float(np.linalg.cond(A_tilde, 2))

    def diagnostics(M, z):
        r = b - M @ z
        nr = np.linalg.norm(r, 2)
        rr = nr / np.linalg.norm(b, 2)
        eta = nr / (np.linalg.norm(M, 2) * np.linalg.norm(z, 2)
                    + np.linalg.norm(b, 2))
        return rr, eta

    rr, eta = diagnostics(A, x)
    rr_r, eta_r = diagnostics(A, x_rec)
    rr_t, eta_t = diagnostics(A_tilde, x_tilde)

    print(f"x       = {x}")
    print(f"x_tilde = {x_tilde}")
    print(f"cond_2(A)       = {kA:.3e}")
    print(f"cond_2(A_tilde) = {kAt:.3e}")
    print(f"résolution directe : rr={rr:.3e}, eta_A,b={eta:.3e}")
    print(f"système transformé : rr={rr_t:.3e}, eta_A,b={eta_t:.3e}")
    print(f"après retour à x   : rr={rr_r:.3e}, eta_A,b={eta_r:.3e}")
