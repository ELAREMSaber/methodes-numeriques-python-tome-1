# Chapitre 4 – Script 4.26 – Solution 4.8

import numpy as np
from scipy import linalg
from time import perf_counter

def perturbation_relative(v, rel, rng):
    dv = rng.standard_normal(v.size)
    dv = dv / np.linalg.norm(dv, 2)
    return dv * (rel * np.linalg.norm(v, 2))

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    for n in [50, 100, 200]:
        A = 0.01 * rng.standard_normal((n, n))
        A[np.diag_indices(n)] += np.sum(np.abs(A), axis=1) + 1.0
        B = rng.standard_normal((n, 50))
        nA = np.linalg.norm(A, 2)
        kappa = np.linalg.cond(A, 2)

        t0 = perf_counter()
        # Factoriser une fois ; réutiliser ces facteurs pour chaque groupe de seconds membres.
        lu, piv = linalg.lu_factor(A)
        t_factor = perf_counter() - t0

        print(f"n={n:3d}, cond_2={kappa:.3e}, "
              f"factorisation={t_factor:.3e} s")
        for q in [1, 10, 50]:
            Bq = B[:, :q]
            t0 = perf_counter()
            X_direct = np.linalg.solve(A, Bq)
            t_direct = perf_counter() - t0

            t0 = perf_counter()
            X_lu = linalg.lu_solve((lu, piv), Bq)
            t_solve_lu = perf_counter() - t0

            R = Bq - A @ X_lu
            # Un résidu par colonne ; retenir le maximum sur les q résolutions.
            nr = np.linalg.norm(R, axis=0)
            nb = np.linalg.norm(Bq, axis=0)
            nx = np.linalg.norm(X_lu, axis=0)
            rr_max = np.max(nr / nb)
            eta_max = np.max(nr / (nA * nx + nb))
            assert np.allclose(
                X_direct, X_lu, rtol=1e-12, atol=1e-14
            )
            print(f"  q={q:2d}: direct={t_direct:.3e} s, "
                  f"solve_LU={t_solve_lu:.3e} s, "
                  f"max_rr={rr_max:.3e}, max_eta={eta_max:.3e}")

        b = B[:, 0]
        # La perturbation demandée sert au repère de sensibilité, non au chronométrage.
        db = perturbation_relative(b, rel=1e-12, rng=rng)
        x = linalg.lu_solve((lu, piv), b)
        bp = b + db
        xp = linalg.lu_solve((lu, piv), bp)
        rel_db = np.linalg.norm(bp - b, 2) / np.linalg.norm(b, 2)
        rel_dx = np.linalg.norm(xp - x, 2) / np.linalg.norm(x, 2)
        print(f"  rel_db={rel_db:.3e}, rel_dx={rel_dx:.3e}, "
              f"borne={kappa * rel_db:.3e}")
