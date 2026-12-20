# Chapitre 4 – Script 4.30 – Solution 4.12

import numpy as np
from scipy import linalg

def vandermonde(x, degre):
    x = np.asarray(x, dtype=float)
    return np.column_stack([x**k for k in range(degre + 1)])

if __name__ == "__main__":
    rng = np.random.default_rng(0)

    m = 80
    x = np.linspace(-1.0, 1.0, m)
    p = 18
    A = vandermonde(x, p)

    coeff_vrais = np.zeros(p + 1)
    coeff_vrais[0] = 1.0
    coeff_vrais[1] = -2.0
    coeff_vrais[3] = 0.5

    b0 = A @ coeff_vrais
    b = b0 + 1e-3 * rng.standard_normal(m)

    def resoudre_qr(rhs):
        Q, R = linalg.qr(A, mode="economic")
        return linalg.solve_triangular(R, Q.T @ rhs)

    def resoudre_normales(rhs):
        return np.linalg.solve(A.T @ A, A.T @ rhs)

    x_qr = resoudre_qr(b)
    x_ne = resoudre_normales(b)
    rel_ecart = np.linalg.norm(x_ne - x_qr, 2) / np.linalg.norm(x_qr, 2)
    condA = float(np.linalg.cond(A, 2))
    condATA = float(np.linalg.cond(A.T @ A, 2))
    norme_A = np.linalg.norm(A, 2)
    r_qr = b - A @ x_qr
    r_ne = b - A @ x_ne
    omega_qr = (np.linalg.norm(A.T @ r_qr, 2)
                / (norme_A * np.linalg.norm(r_qr, 2)))
    omega_ne = (np.linalg.norm(A.T @ r_ne, 2)
                / (norme_A * np.linalg.norm(r_ne, 2)))

    # Perturber le même second membre pour tester la sensibilité des deux calculs.
    db = rng.standard_normal(m)
    db *= 1e-10 * np.linalg.norm(b, 2) / np.linalg.norm(db, 2)
    x_qrp = resoudre_qr(b + db)
    x_nep = resoudre_normales(b + db)
    var_qr = np.linalg.norm(x_qrp - x_qr, 2) / np.linalg.norm(x_qr, 2)
    var_ne = np.linalg.norm(x_nep - x_ne, 2) / np.linalg.norm(x_ne, 2)

    print(f"cond_2(A)     = {condA:.3e}")
    print(f"cond_2(A.T A) = {condATA:.3e}")
    print(f"écart relatif = {rel_ecart:.3e}")
    print(f"norme résidu QR = {np.linalg.norm(b - A @ x_qr):.6e}")
    print(f"norme résidu EN = {np.linalg.norm(b - A @ x_ne):.6e}")
    print(f"omega QR = {omega_qr:.3e}")
    print(f"omega EN = {omega_ne:.3e}")
    print(f"variation QR  = {var_qr:.3e}")
    print(f"variation EN  = {var_ne:.3e}")
