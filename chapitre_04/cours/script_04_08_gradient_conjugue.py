# Chapitre 4 – Script 4.8

import numpy as np


def gradient_conjugue(A, b, x0, rtol=1e-10, atol=0.0, max_iter=100):
    x = np.array(x0, dtype=float, copy=True)
    r = b - A @ x
    p = r.copy()
    rr = r @ r
    seuil = max(atol, rtol * np.linalg.norm(b))

    for k in range(max_iter + 1):
        # 1. Contrôler le résidu, y compris au point initial.
        if not np.isfinite(rr):
            raise RuntimeError("Résidu non fini")
        if np.sqrt(rr) <= seuil:
            nr = np.linalg.norm(b - A @ x)
            if nr <= seuil:
                return x, k, nr
            raise RuntimeError("Tolérance non confirmée au recalcul")
        if k == max_iter:
            break

        # 2. Avancer dans la direction p ; A SDP assure p^T A p > 0.
        q = A @ p
        denom = p @ q
        if denom <= 0.0 or not np.isfinite(denom):
            raise RuntimeError("Direction invalide pour le gradient conjugué")
        alpha = rr / denom
        x += alpha * p
        r -= alpha * q

        # 3. Construire la direction suivante.
        rr_nouveau = r @ r
        p = r + (rr_nouveau / rr) * p
        rr = rr_nouveau
    raise RuntimeError("Budget atteint sans convergence confirmée")


A = np.array([[4., 1.], [1., 3.]])
b = np.array([1., 2.])
x, k, nr = gradient_conjugue(A, b, np.zeros(2))
print(f"x = {x}, itérations = {k}")
print(f"résidu recalculé = {nr:.3e}")
