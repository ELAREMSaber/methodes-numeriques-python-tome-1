# Chapitre 7 – Script 7.5, méthode de Newton du script 3.11

import numpy as np

def norme2(v):
    return np.linalg.norm(v)


def newton_systeme(F, J, x0, tol_f=1e-12, max_iter=30):
    x = np.array(x0, dtype=float)
    for k in range(max_iter + 1):
        if not np.isfinite(x).all():
            raise ValueError("Point non fini.")
        r = F(x)
        if not np.isfinite(r).all():
            raise ValueError("Résidu non fini.")
        # 1) Vérifier le résidu courant.
        res = np.linalg.norm(r, ord=np.inf)
        if res <= tol_f:
            return x, {"status": "résidu", "res": res, "n_iter": k}
        if k == max_iter:
            break
        # 2) Calculer le pas de Newton : J(x) s = -F(x).
        A = J(x)
        if not np.isfinite(A).all():
            raise ValueError("Jacobienne non finie.")
        s = np.linalg.solve(A, -r)
        # 3) Mettre à jour l'itéré.
        x = x + s
    return x, {"status": "max_iter", "res": res, "n_iter": max_iter}
