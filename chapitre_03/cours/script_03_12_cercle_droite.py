# Chapitre 3 – Script 3.12

import numpy as np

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

def F_cercle(v):
    x, y = v
    return np.array([x*x + y*y - 1.0, x - y])


def J_cercle(v):
    x, y = v
    return np.array([[2*x, 2*y],
                     [1.0, -1.0]])


for start in ([0.8, 0.6], [-0.8, -0.6]):
    x, info = newton_systeme(F_cercle, J_cercle, start)
    print(f"x = {np.round(x, 8)}")
    print(f"itérations = {info['n_iter']}, "
          f"||F||inf = {info['res']:.2e}")
