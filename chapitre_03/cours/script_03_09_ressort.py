# Chapitre 3 – Script 3.9

import math

def newton_encadre(f, df, a, b, tol_x=1e-12, tol_f=1e-12,
                   theta=0.25, max_iter=100):
    if not (a < b and math.isfinite(b - a) and 0 < theta < 0.5):
        raise ValueError("Exiger un intervalle fini et 0 < theta < 1/2.")
    if not (0 < tol_x < math.inf and 0 < tol_f < math.inf):
        raise ValueError("Les tolérances doivent être positives et finies.")
    fa, fb = f(a), f(b)
    if not (math.isfinite(fa) and math.isfinite(fb)):
        raise ValueError("Évaluations initiales non finies.")
    if not (fa < 0.0 < fb or fb < 0.0 < fa):
        raise ValueError("Exiger un changement strict de signe aux bornes.")
    for k in range(max_iter + 1):
        m = a + (b - a) / 2.0
        borne = max(m - a, b - m)
        if borne <= tol_x:
            return m, borne, k
        if k == max_iter:
            break
        # Égalité des flottants : le milieu n'est plus intérieur.
        if m == a or m == b:
            raise RuntimeError("Stagnation avant la tolérance sur x.")
        fm = f(m)
        if not math.isfinite(fm):
            raise ValueError("Évaluation non finie.")
        if abs(fm) <= tol_f:
            return m, borne, k + 1
        # Tenter Newton depuis le milieu, sinon conserver ce milieu.
        x, fx = m, fm
        d = df(m)
        if math.isfinite(d) and d != 0.0:  # division possible
            xn = m - fm / d
            if a + theta*(b-a) <= xn <= b - theta*(b-a):
                x, fx = xn, f(xn)
        if not math.isfinite(fx):
            raise ValueError("Évaluation non finie.")
        if abs(fx) <= tol_f:
            return x, max(x - a, b - x), k + 1
        if (fa < 0.0) != (fx < 0.0):
            b = x
        else:
            a, fa = x, fx
    raise RuntimeError("Nombre maximal d'itérations atteint.")

k, alpha, P = 1.0e3, 1.0e6, 104.0  # N/m, N/m^3, N
u_ref = P / k                       # m
beta = alpha * P**2 / k**3

def force_reduite(xi):
    return xi + beta*xi**3 - 1.0

def raideur_reduite(xi):
    return 1.0 + 3.0*beta*xi**2

tol_u = 1e-9  # m
xi, borne_xi, n_iter = newton_encadre(
    force_reduite, raideur_reduite, 0.0, 1.0,
    tol_x=tol_u/u_ref)

u = u_ref * xi
residu = k*u + alpha*u**3 - P

print(f"u = {u:.10f} m")
print(f"borne = {u_ref*borne_xi:.2e} m")
print(f"|résidu| = {abs(residu):.2e} N")
print(f"cible sur u atteinte = {u_ref*borne_xi <= tol_u}")
