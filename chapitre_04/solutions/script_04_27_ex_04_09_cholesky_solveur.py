# Chapitre 4 – Script 4.27 – Solution 4.9

import numpy as np
from scipy import linalg
from time import perf_counter

def diagnostics(A, b, x_hat):
    r = b - A @ x_hat
    rr = np.linalg.norm(r, 2) / np.linalg.norm(b, 2)
    eta = np.linalg.norm(r, 2) / (np.linalg.norm(A, 2) * np.linalg.norm(x_hat, 2) + np.linalg.norm(b, 2))
    return float(rr), float(eta)

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    n = 200
    B = rng.standard_normal((n - 1, n))
    b = rng.standard_normal(n)

    for alpha in [1e0, 1e-3, 1e-6]:
        # B possède moins de lignes que de colonnes : alpha relève le mode nul.
        A = B.T @ B + alpha * np.eye(n)

        t0 = perf_counter()
        c, lower = linalg.cho_factor(A, lower=True, check_finite=False)
        x_ch = linalg.cho_solve((c, lower), b, check_finite=False)
        t_ch = perf_counter() - t0

        t0 = perf_counter()
        x_gen = linalg.solve(A, b, assume_a="gen", check_finite=False)
        t_gen = perf_counter() - t0

        # Comparer les mêmes diagnostics après les deux résolutions.
        rr_ch, eta_ch = diagnostics(A, b, x_ch)
        rr_ge, eta_ge = diagnostics(A, b, x_gen)

        kappa = float(np.linalg.cond(A, 2))

        print(f"alpha={alpha:.0e}  cond_2={kappa:.3e}")
        print(f"  Cholesky : temps={t_ch:.3e} s, "
              f"rr={rr_ch:.3e}, eta_A,b={eta_ch:.3e}")
        print(f"  général  : temps={t_gen:.3e} s, "
              f"rr={rr_ge:.3e}, eta_A,b={eta_ge:.3e}")
