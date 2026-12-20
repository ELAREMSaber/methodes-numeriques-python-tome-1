# Chapitre 4 – Script 4.38 – Solution 4.20

def norme2(v):
    return float(np.linalg.norm(v, 2))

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

import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import gmres, spilu, LinearOperator
from time import perf_counter

if __name__ == "__main__":
    n = 1500
    A = diffusion_convection_1d(n, nu=1.0, beta=50.0).tocsc()
    b = np.ones(n)

    # Régler le seuil de rejet et le remplissage autorisé.
    t0 = perf_counter()
    ilu = spilu(A, drop_tol=1e-4, fill_factor=10.0)
    t_build = perf_counter() - t0
    # Appliquer les deux substitutions et les permutations de l'ILU.
    M = LinearOperator(A.shape, matvec=ilu.solve, dtype=float)

    def run(preconditioner):
        hist = []
        def callback(pr_norm):
            hist.append(float(pr_norm))
        t0 = perf_counter()
        x, info = gmres(
            A, b, restart=50, maxiter=300,
            rtol=1e-10, atol=0.0, M=preconditioner,
            callback=callback, callback_type="pr_norm"
        )
        elapsed = perf_counter() - t0
        rr = norme2(b - A @ x) / norme2(b)
        return info, len(hist), rr, elapsed

    # Séparer construction ILU et résolution pour ne pas masquer le coût initial.
    info0, it0, rr0, time0 = run(None)
    info1, it1, rr1, time1 = run(M)

    print(f"sans ILU : info={info0}, itérations={it0}, "
          f"rr={rr0:.3e}, temps={time0:.3e} s")
    print(f"avec ILU : info={info1}, itérations={it1}, "
          f"rr={rr1:.3e}, construction={t_build:.3e} s, "
          f"résolution={time1:.3e} s")
    print(f"critères recalculés respectés = {rr0 <= 1e-10}, {rr1 <= 1e-10}")
    print(f"coefficients stockés : A={A.nnz}, L+U={ilu.L.nnz + ilu.U.nnz}")
