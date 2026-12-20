# Chapitre 4 – Script 4.29 – Solution 4.11

import numpy as np

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    m = 50
    t = np.linspace(0.0, 1.0, m)

    a_vrai, b_vrai = 1.0, -2.0
    sigma = 1e-2
    y = a_vrai + b_vrai * t + sigma * rng.standard_normal(m)

    # La première colonne porte l'ordonnée à l'origine, la seconde la pente.
    A = np.column_stack([np.ones(m), t])
    x_hat, _, rang, s = np.linalg.lstsq(A, y, rcond=None)

    r = y - A @ x_hat
    norme_r = float(np.linalg.norm(r, 2))
    # Contrôler l'orthogonalité du résidu aux colonnes de A.
    omega = (np.linalg.norm(A.T @ r, 2)
             / (np.linalg.norm(A, 2) * norme_r))

    print(f"Paramètres [ordonnée, pente] = {x_hat}")
    print(f"rang = {rang}")
    print(f"valeurs singulières = {s}")
    print(f"||r||_2 = {norme_r:.6e}")
    print(f"REQM résidu = {norme_r / np.sqrt(m):.6e}")
    print(f"sigma estimé = {norme_r / np.sqrt(m - 2):.6e}")
    print(f"omega = {omega:.3e}")
