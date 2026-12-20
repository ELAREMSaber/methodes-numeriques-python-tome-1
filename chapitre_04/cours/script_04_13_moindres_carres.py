# Chapitre 4 – Script 4.13

import numpy as np

rng = np.random.default_rng(1)
x = np.linspace(0.0, 1.0, 30)
y = 1.0 - 2.0*x + 1e-2 * rng.standard_normal(x.size)
A = np.column_stack([np.ones(x.size), x])

# lstsq retourne le minimiseur, le rang numérique et les valeurs singulières.
theta, _, rang, sigma = np.linalg.lstsq(A, y, rcond=None)
r = y - A @ theta
denom = sigma[0] * np.linalg.norm(r)
omega = np.linalg.norm(A.T @ r) / denom if denom != 0.0 else 0.0

print(f"paramètres = {theta}")
print(f"rang = {rang}, ||r||_2 = {np.linalg.norm(r):.6e}")
print(f"omega = {omega:.3e}")
