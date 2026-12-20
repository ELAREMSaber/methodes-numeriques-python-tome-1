# Chapitre 2 – Script 2.24 – Solution 2.14

import numpy as np


def babylone(rtol):
    x = 1.0
    for k in range(1, 20):
        x_new = 0.5 * (x + 2.0 / x)
        dx = abs(x_new - x)
        # Identifier d'abord une mise à jour qui ne change plus x.
        if x_new == x:
            return x_new, k, dx, "stagnation"
        if dx <= rtol * abs(x_new):
            return x_new, k, dx, "tolérance"
        x = x_new
    raise RuntimeError("Aucun critère atteint en 19 étapes.")


for rtol in (1e-18, 1e-10):
    x, k, dx, motif = babylone(rtol)
    print(f"rtol={rtol:.0e} ; k={k} ; arrêt={motif}")
    print(f"dx={dx:.3e} ; ulp={np.spacing(x):.3e}")
