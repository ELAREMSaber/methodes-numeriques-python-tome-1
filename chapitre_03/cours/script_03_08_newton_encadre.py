# Chapitre 3 – Script 3.8

def df_cycle(x):
    return 3.0*x**2 - 2.0

import math

def dichotomie(f, a, b, tol_x=1e-10, tol_f=1e-12, max_iter=100):
    """Retourner x, le rayon du dernier encadrement et le compteur."""
    if not (a < b and math.isfinite(b - a)):
        raise ValueError("Exiger un intervalle fini avec a < b.")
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
            return m, borne, k + 1  # Le rayon peut dépasser tol_x.
        # Comparer les signes sans multiplier les valeurs.
        if (fa < 0.0) != (fm < 0.0):
            b = m
        else:
            a, fa = m, fm
    raise RuntimeError("Nombre maximal d'itérations atteint.")

def f_cycle(x):
    return x**3 - 2.0*x + 2.0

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


tol_x, tol_f = 1e-12, 1e-12
x, borne, k = newton_encadre(
    f_cycle, df_cycle, -2.0, -1.0, tol_x=tol_x, tol_f=tol_f)
print(f"x = {x:.12f}")
print(f"borne = {borne:.2e}, |f(x)| = {abs(f_cycle(x)):.2e}")
print(f"itérations = {k}")
print(f"cible sur x atteinte = {borne <= tol_x}")
print(f"cible sur f atteinte = {abs(f_cycle(x)) <= tol_f}")

if borne > tol_x:
    x, borne, k = dichotomie(f_cycle, -2.0, -1.0, tol_x=tol_x, tol_f=tol_f)
    print(f"Dichotomie : x = {x:.12f}, rayon = {borne:.2e}")
    print(f"cible sur x atteinte = {borne <= tol_x}")
