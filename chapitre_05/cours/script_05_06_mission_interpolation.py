# Chapitre 5 – Script 5.6

import numpy as np
from scipy.interpolate import BarycentricInterpolator, CubicSpline

def estimer(x, y, z, ell):
    if not (np.all(np.diff(x) > 0) and x[0] <= z <= x[-1]
            and ell > 0):
        raise ValueError("Vérifier les positions et la longueur")
    I = np.eye(len(x))
    a = np.array([np.interp(z, x, e) for e in I])
    P = BarycentricInterpolator(x, I, rng=0)
    S = CubicSpline(x, I, bc_type="natural", extrapolate=False)

    alpha = np.exp(-x/ell)
    A = np.column_stack((1 - alpha, alpha))
    u = np.exp(-z/ell)
    b = np.array([1 - u, u])
    H, _, rang, _ = np.linalg.lstsq(A, I, rcond=None)
    if rang != 2:
        raise ValueError("Rang insuffisant")
    W = np.vstack((a, P(z), S(z), b @ H))
    np.testing.assert_allclose(W.sum(axis=1), 1, atol=1e-12, rtol=0)
    np.testing.assert_allclose(W[:3] @ x, z, atol=1e-12, rtol=0)
    np.testing.assert_allclose(W[3] @ alpha, u, atol=1e-12, rtol=0)
    return W @ y, W

x = np.array([0.05, 0.10, 0.18, 0.26, 0.36])  # m
y = np.array([63.0801, 51.8687, 40.2759, 33.2205, 27.8124])
ell = 0.160120454  # m
noms = ("Affine", "Polynôme", "Spline", "Profil")
for j in range(1, len(x) - 1):
    garder = np.arange(len(x)) != j
    pred, W = estimer(x[garder], y[garder], x[j], ell)
    gain = np.abs(W).sum(axis=1)
    if j == 2:
        print(np.round(W, 4))
    ref = 22 + 56*np.exp(-x[j]/ell)
    print(f"x = {x[j]:.2f} m")
    for nom, v, g in zip(noms, pred, gain):
        print(f"{nom:9s} {v:7.4f}  {y[j]-v:+.4f}  "
              f"{v-ref:+.4f}  {g:.4f}")
# x = 0.18 m
# Affine    42.5446  -2.2687  +2.3487  1.0000
# Polynôme  39.9943  +0.2816  -0.2016  1.9143
# Spline    39.8057  +0.4702  -0.3902  1.9759
# Profil    40.2082  +0.0677  +0.0123  1.0000

for T in (30.4, 30.8):
    ell_test = -0.30/np.log((T - 22)/56)
    for j in range(1, len(x) - 1):
        garder = np.arange(len(x)) != j
        v, _ = estimer(x[garder], y[garder], x[j], ell_test)
        ref = 22 + 56*np.exp(-x[j]/ell)
        print(f"{ell_test:.6f}  {x[j]:.2f}  {v[3]-ref:+.4f}")
