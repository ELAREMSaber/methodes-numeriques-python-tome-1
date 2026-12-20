# Chapitre 4 – Script 4.20 – Solution 4.2

import numpy as np

def hilbert(n):
    i = np.arange(1, n + 1, dtype=float)
    j = i[:, None]
    return 1.0 / (i + j - 1.0)

def perturbation_relative(v, rel, rng):
    """
    Construit une perturbation dv telle que ||dv||_2 / ||v||_2 = rel.
    """
    v = np.asarray(v, dtype=float)
    dv = rng.standard_normal(v.size)
    dv = dv / np.linalg.norm(dv, 2)
    dv = dv * (rel * np.linalg.norm(v, 2))
    return dv

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    for n in [4, 6, 8, 10]:
        H = hilbert(n)
        b = np.ones(n)
        x_ref = np.linalg.solve(H, b)

        db = perturbation_relative(b, rel=1e-12, rng=rng)
        b_tilde = b + db
        # Mesurer la perturbation après l'addition en machine, pas seulement celle demandée.
        db_effectif = b_tilde - b
        x_tilde = np.linalg.solve(H, b_tilde)

        # Les deux solutions sont calculées : leur différence n'est pas une erreur exacte.
        dx = x_tilde - x_ref
        rel_db = np.linalg.norm(db_effectif, 2) / np.linalg.norm(b, 2)
        rel_dx = np.linalg.norm(dx, 2) / np.linalg.norm(x_ref, 2)

        kappa = float(np.linalg.cond(H, 2))
        borne = kappa * rel_db

        print(f"n={n:2d}  cond_2={kappa:.3e}  rel_db={rel_db:.1e}")
        print(f"      rel_dx={rel_dx:.3e}  borne={borne:.3e}")
