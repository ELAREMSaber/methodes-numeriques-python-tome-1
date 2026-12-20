# Chapitre 4 – Script 4.37 – Solution 4.19

def norme2(v):
    return float(np.linalg.norm(v, 2))

import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import gmres
from time import perf_counter

def diffusion_convection_1d(n, nu=1.0, beta=10.0):
    """
    Discrétisation simple sur (0,1) avec différences finies.
    Pour n >= 2, matrice non symétrique si beta != 0.
    """
    if (isinstance(n, (bool, np.bool_))
            or not isinstance(n, (int, np.integer)) or n < 1
            or not np.isfinite([nu, beta]).all() or nu <= 0.0):
        raise ValueError("Taille ou coefficients invalides.")
    h = 1.0 / (n + 1)
    main = (2.0 * nu / h**2) * np.ones(n)
    off1 = (-nu / h**2 - beta / (2.0 * h)) * np.ones(n - 1)
    off2 = (-nu / h**2 + beta / (2.0 * h)) * np.ones(n - 1)
    if not all(np.isfinite(v).all() for v in (main, off1, off2)):
        raise FloatingPointError("Coefficients non représentables.")
    return diags([off1, main, off2], offsets=[-1, 0, 1], format="csr")

if __name__ == "__main__":
    n = 800
    A = diffusion_convection_1d(n, nu=1.0, beta=50.0)
    b = np.ones(n)

    for restart in [20, 50, 100]:
        hist = []
        def callback(pr_norm):
            hist.append(float(pr_norm))

        t0 = perf_counter()
        x_hat, info = gmres(
            A, b, restart=restart, maxiter=500,
            rtol=1e-10, atol=0.0,
            callback=callback, callback_type="pr_norm"
        )
        elapsed = perf_counter() - t0
        rr = norme2(b - A @ x_hat) / norme2(b)
        # Estimer seulement le stockage Arnoldi, pas toute la mémoire du processus.
        memoire_mib = (
            8.0 * ((restart + 1) * n + restart * (restart + 1))
            / 2**20
        )

        print(f"restart={restart:3d}  info={info}  itérations internes={len(hist):4d}  "
              f"résidu original={rr:.3e}  temps={elapsed:.3e} s")
        print(f"  mémoire Arnoldi estimée = {memoire_mib:.3f} Mio")
        print(f"  critère recalculé respecté = {rr <= 1e-10}")
