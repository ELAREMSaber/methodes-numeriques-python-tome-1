# Chapitre 5 – Script 5.5

import numpy as np

def ajuster(t, y, z, m):
    A = np.vander(t, m + 1, increasing=True)
    if np.linalg.matrix_rank(A) < m + 1:
        raise ValueError("Rang numérique insuffisant")
    Q, R = np.linalg.qr(A, mode="reduced")
    c = np.linalg.solve(R, Q.T @ y)
    r = y - A @ c
    p = np.polynomial.polynomial.polyval(z, c)
    return np.linalg.cond(A), np.linalg.norm(r), p

x = np.linspace(20, 22, 9)
t = x - 21
y = np.exp(t) + 0.01*(-1.)**np.arange(x.size)
z = np.linspace(-1, 1, 1001)
for m in (1, 2, 4, 6, 8):
    k, r, p = ajuster(t, y, z, m)
    e = np.max(np.abs(p - np.exp(z)))
    print(f"{m}  {k:.3e}  {r:.3e}  {e:.3e}")
    if m == 4:
        kx, rx, px = ajuster(x, y, z + 21, m)
        print(f"{kx:.3e}  {np.max(np.abs(p-px)):.3e}")
# 4  1.682e+01  2.683e-02  8.727e-03
# 6  1.166e+02  2.257e-02  1.177e-02
