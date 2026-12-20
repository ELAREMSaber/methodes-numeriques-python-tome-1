# Chapitre 3 – Script 3.27 – Solution 3.21

import numpy as np

def F_cercle(v):
    x, y = v
    return np.array([x*x + y*y - 1.0, x - y])

def J_cercle(v):
    x, y = v
    return np.array([[2*x, 2*y],
                     [1.0, -1.0]])

def jacobienne_df(F, x, h=1e-6):
    x = np.array(x, dtype=float)
    if not (0 < h < np.inf):
        raise ValueError("Le pas doit être positif et fini.")
    F0 = F(x)
    n = x.size
    J = np.zeros((n, n))

    for j in range(n):
        xp = x.copy()
        xp[j] += h
        if xp[j] == x[j]:
            raise ValueError("Perturbation non représentable.")
        pas = xp[j] - x[j]  # incrément effectivement représenté
        J[:, j] = (F(xp) - F0) / pas

    return J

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

for h in (None, 1e-4, 1e-8, 1e-12):
    calls = {"F": 0}

    def counted(v):
        calls["F"] += 1
        return F_cercle(v)

    if h is None:
        jac = J_cercle
        erreur_J = 0.0
    else:
        jac = lambda v, h=h: jacobienne_df(counted, v, h=h)
        erreur_J = np.linalg.norm(
            jac([1.0, 0.0])
            - J_cercle([1.0, 0.0]), ord=np.inf)

    controle = calls["F"]
    x, info = newton_systeme(counted, jac, [1.0, 0.0])
    print(f"h={h!s:>7}  F={calls['F'] - controle:2d}  "
          f"contrôle={controle}  err(J)={erreur_J:.2e}")
    print(f"  statut={info['status']}, ||F||inf={info['res']:.2e}")
