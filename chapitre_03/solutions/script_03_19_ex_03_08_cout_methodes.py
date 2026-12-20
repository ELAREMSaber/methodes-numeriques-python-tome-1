# Chapitre 3 – Script 3.19 – Solution 3.8

import math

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

def f_cos(x):
    return math.cos(x) - x

def newton_scalaire(f, df, x0, tol_f=1e-12, max_iter=50):
    if not 0 < tol_f < math.inf:
        raise ValueError("La tolérance doit être positive et finie.")
    x = x0
    for k in range(max_iter + 1):
        if not math.isfinite(x):
            raise ValueError("Abscisse non finie dans Newton.")
        fx = f(x)
        if not math.isfinite(fx):
            raise ValueError("Évaluation non finie.")
        if abs(fx) <= tol_f:
            return x, k
        if k == max_iter:
            break
        dfx = df(x)
        if not math.isfinite(dfx):
            raise ValueError("Dérivée non finie.")
        # Tester une division impossible, pas une convergence.
        if dfx == 0.0:
            raise ZeroDivisionError("Dérivée calculée nulle.")
        x = x - fx / dfx
    raise RuntimeError("Nombre maximal d'itérations atteint.")

from scipy import optimize

def secante(f, x0, x1, tol_f=1e-12, max_iter=100):
    if not 0 < tol_f < math.inf:
        raise ValueError("La tolérance doit être positive et finie.")
    if not (math.isfinite(x0) and math.isfinite(x1)):
        raise ValueError("Abscisses initiales non finies.")
    f0, f1 = f(x0), f(x1)
    if not (math.isfinite(f0) and math.isfinite(f1)):
        raise ValueError("Évaluations initiales non finies.")
    if abs(f0) <= tol_f:
        return x0, 0
    if abs(f1) <= tol_f:
        return x1, 0
    for k in range(1, max_iter + 1):
        # Dénominateur calculé nul : ce n'est pas un critère d'arrêt.
        if f1 == f0:
            raise ZeroDivisionError("Sécante dégénérée.")
        x2 = x1 - f1 * (x1 - x0) / (f1 - f0)
        if not math.isfinite(x2):
            raise ValueError("Abscisse non finie dans la sécante.")
        f2 = f(x2)
        if not math.isfinite(f2):
            raise ValueError("Évaluation non finie.")
        if abs(f2) <= tol_f:
            return x2, k
        x0, f0 = x1, f1
        x1, f1 = x2, f2
    raise RuntimeError("Nombre maximal d'itérations atteint.")

for methode in ("dichotomie", "sécante", "Newton", "Brent"):
    appels = {"f": 0, "df": 0}

    def fc(x):
        appels["f"] += 1
        return f_cos(x)

    def dfc(x):
        appels["df"] += 1
        return df_cos(x)

    if methode == "dichotomie":
        x, _, _ = dichotomie(fc, 0.0, 1.0, tol_x=1e-12, tol_f=1e-12)
    elif methode == "sécante":
        x, _ = secante(fc, 0.0, 1.0, tol_f=1e-12)
    elif methode == "Newton":
        x, _ = newton_scalaire(fc, dfc, 0.5, tol_f=1e-12)
    else:
        sol = optimize.root_scalar(
            fc, bracket=(0.0, 1.0), method="brentq",
            xtol=1e-12, rtol=1e-12)
        if not sol.converged:
            raise RuntimeError(sol.flag)
        x = sol.root

    print(f"{methode:10s} f={appels['f']:2d} "
          f"f'={appels['df']:2d} |f(x)|={abs(f_cos(x)):.2e}")
