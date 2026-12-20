# Chapitre 3 – Script 3.1

import math

def f_cos(x):
    return math.cos(x) - x

def df_cos(x):
    return -math.sin(x) - 1.0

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


f = f_cos
tol_x, tol_f = 1e-10, 1e-12
x, borne, k = dichotomie(f, 0.0, 1.0, tol_x=tol_x, tol_f=tol_f)
print(f"x = {x:.12f}")
print(f"borne sur |x-x*| = {borne:.2e}")
print(f"itérations = {k}, |f(x)| = {abs(f(x)):.2e}")
print(f"cible sur x atteinte = {borne <= tol_x}")
print(f"cible sur f atteinte = {abs(f(x)) <= tol_f}")
