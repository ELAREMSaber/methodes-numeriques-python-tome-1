# Chapitre 4 – Script 4.33 – Solution 4.15

import numpy as np

ell = 0.160120454
T_amb = 22.0
T_src = 78.0
# La même perturbation est réutilisée pour comparer les deux placements.
noise = np.array([0.10, -0.12, 0.08, 0.18, -0.10])



def design_matrix(x, ell):
    alpha = np.exp(-x / ell)
    return np.column_stack((1.0 - alpha, alpha))


def analyse_plan(x):
    A = design_matrix(x, ell)
    theta_ref = np.array([T_amb, T_src])
    t = A @ theta_ref + noise
    theta_hat, _, rank, s = np.linalg.lstsq(A, t, rcond=None)
    r = t - A @ theta_hat
    norme_r = np.linalg.norm(r, 2)
    omega = np.linalg.norm(A.T @ r, 2) / (s[0] * norme_r)
    return rank, s, np.linalg.cond(A, 2), theta_hat, norme_r, omega


P1 = np.array([0.05, 0.10, 0.18, 0.26, 0.36])
P2 = np.array([0.30, 0.31, 0.32, 0.33, 0.34])

for name, plan in (("P1", P1), ("P2", P2)):
    rank, s, cond_A, theta, norme_r, omega = analyse_plan(plan)
    print(name)
    print(f"  rang = {rank}")
    print(f"  valeurs singulières = {s}")
    print(f"  cond_2(A) = {cond_A:.3f}")
    print(f"  [T_amb, T_src] (°C) = {theta}")
    print(f"  ||r||_2 = {norme_r:.6e}")
    print(f"  omega = {omega:.3e}")
