# Chapitre 3 – Script 3.22 – Solution 3.16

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

def norme2(v):
    return np.linalg.norm(v)

def F_sphere(v):
    x, y, z = v
    return np.array([x*x + y*y + z*z - 1, x - y, y - z])


def J_sphere(v):
    x, y, z = v
    return np.array([[2*x, 2*y, 2*z],
                     [1.0, -1.0, 0.0], [0.0, 1.0, -1.0]])


for sign in (1, -1):
    x, info = newton_systeme(
        F_sphere, J_sphere, sign * np.array([0.8, 0.7, 0.6]))
    reference = sign * np.ones(3) / np.sqrt(3)
    print(f"{info['status']} {info['n_iter']} "
          f"res={info['res']:.2e} "
          f"écart={norme2(x - reference):.2e}")
