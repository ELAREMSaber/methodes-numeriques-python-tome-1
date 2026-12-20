# Chapitre 7 – Script 7.29 – Solution 7.8

import numpy as np

h = 0.05
a = np.array([1.0, 10.0])
y_n = np.array([0.8, 0.6])


def G(x):
    return x + h*a*x**3 - y_n


def J_exacte(x):
    return np.diag(1.0 + 3.0*h*a*x**2)


def J_centree(x, eps):
    if not (np.isfinite(eps) and eps > 0.0):
        raise ValueError("eps doit être strictement positif et fini.")
    J = np.empty((2, 2))
    for j in range(2):
        dx = eps*max(1.0, abs(x[j]))
        xp, xm = x.copy(), x.copy()
        xp[j] += dx; xm[j] -= dx
        inc = xp[j] - xm[j]       # écart effectivement représenté
        if not (np.isfinite(inc) and xm[j] < x[j] < xp[j]):
            raise ValueError("Les deux points doivent encadrer x[j].")
        J[:,j] = (G(xp)-G(xm))/inc
    return J


def newton(J, x0):
    x = x0.copy()
    for k in range(21):
        r = G(x)
        if np.linalg.norm(r, np.inf) <= 1e-12:
            return x, k
        if k == 20:
            break
        x += np.linalg.solve(J(x), -r)
    raise RuntimeError("Newton n'a pas convergé")


x, k = newton(J_exacte, y_n)
print(f"analytique  itérations={k}  y=({x[0]:.9f}, {x[1]:.9f})")
for eps in [1e-6, 1e-10, 1e-14, 1e-16]:
    x, k = newton(lambda z: J_centree(z, eps), y_n)
    print(f"DF eps={eps:.0e}  itérations={k:2d}  y=({x[0]:.9f}, {x[1]:.9f})")
