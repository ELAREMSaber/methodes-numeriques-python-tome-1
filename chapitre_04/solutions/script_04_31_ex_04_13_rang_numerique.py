# Chapitre 4 – Script 4.31 – Solution 4.13

import numpy as np

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    m = 60

    a1 = rng.standard_normal(m)
    v = rng.standard_normal(m)
    v = v / np.linalg.norm(v, 2)

    eps = 1e-8
    a2 = a1 + eps * v

    A = np.column_stack([a1, a2])
    b = rng.standard_normal(m)

    # Changer le seuil de rang, sans changer A ni b.
    for rcond in [None, 1e-10, 1e-8]:
        x_hat, _, rang, s = np.linalg.lstsq(A, b, rcond=rcond)
        print(f"rcond={rcond}, rang={rang}, "
              f"s_min/s_max={s[-1] / s[0]:.3e}, "
              f"paramètres={x_hat}")
