# Chapitre 3 – Script 3.30 – Solution 3.24

import numpy as np

def F_cercle(v):
    x, y = v
    return np.array([x*x + y*y - 1.0, x - y])

def J_cercle(v):
    x, y = v
    return np.array([[2*x, 2*y],
                     [1.0, -1.0]])

def newton_journal(F, J, x0, max_iter=20):
    x = np.array(x0, dtype=float)
    journal = []

    for k in range(max_iter + 1):
        if not np.isfinite(x).all():
            raise ValueError("Point non fini.")
        r = F(x)
        if not np.isfinite(r).all():
            raise ValueError("Résidu non fini.")
        res = np.linalg.norm(r, ord=np.inf)
        journal.append((k, res))

        if res <= 1e-12:
            return x, journal, "résidu"
        if k == max_iter:
            return x, journal, "max_iter"

        A = J(x)
        if not np.isfinite(A).all():
            raise ValueError("Jacobienne non finie.")
        try:
            s = np.linalg.solve(A, -r)
        except np.linalg.LinAlgError:
            return x, journal, "jacobienne_singulière"

        x = x + s

for start, budget in (([0.8, 0.6], 20), ([0.5, -0.5], 20),
                      ([0.8, 0.6], 1)):
    x, journal, status = newton_journal(
        F_cercle, J_cercle, start, max_iter=budget)
    k, res = journal[-1]
    assert res == np.linalg.norm(F_cercle(x), np.inf)
    print(f"{status} : k={k}, ||F||inf={res:.2e}")
