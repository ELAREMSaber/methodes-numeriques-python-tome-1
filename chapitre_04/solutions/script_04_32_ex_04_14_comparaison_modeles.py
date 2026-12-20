# Chapitre 4 – Script 4.32 – Solution 4.14

import numpy as np

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    m = 50
    t = np.linspace(0.0, 1.0, m)

    a_vrai, b_vrai = 1.0, -2.0
    sigma = 1e-2
    y = a_vrai + b_vrai * t + sigma * rng.standard_normal(m)

    # Modèle affine
    A1 = np.column_stack([np.ones(m), t])
    x1, _, _, _ = np.linalg.lstsq(A1, y, rcond=None)
    r1 = y - A1 @ x1

    # Le modèle constant ne peut pas représenter la tendance linéaire des données.
    A0 = np.ones((m, 1))
    x0, _, _, _ = np.linalg.lstsq(A0, y, rcond=None)
    r0 = y - A0 @ x0

    print(f"||r||_2, modèle affine   = {np.linalg.norm(r1, 2):.6e}")
    print(f"REQM, modèle affine      = {np.linalg.norm(r1, 2) / np.sqrt(m):.6e}")
    print(f"||r||_2, modèle constant = {np.linalg.norm(r0, 2):.6e}")
    print(f"REQM, modèle constant    = {np.linalg.norm(r0, 2) / np.sqrt(m):.6e}")
