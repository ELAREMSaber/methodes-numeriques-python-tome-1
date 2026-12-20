# Chapitre 3 – Script 3.2

import math

def fausse_position(f, a, b, tol_f=1e-12, max_iter=100):
    if not (a < b and math.isfinite(a) and math.isfinite(b)
            and 0 < tol_f < math.inf):
        raise ValueError("Exiger des bornes finies, a < b et une tolérance valide.")
    fa, fb = f(a), f(b)
    if not (math.isfinite(fa) and math.isfinite(fb)):
        raise ValueError("Évaluations initiales non finies.")
    if abs(fa) <= tol_f:
        return a, 0
    if abs(fb) <= tol_f:
        return b, 0
    if (fa < 0.0) == (fb < 0.0):
        raise ValueError("Signes initiaux non opposés.")
    for k in range(1, max_iter + 1):
        c = (a * fb - b * fa) / (fb - fa)
        if not math.isfinite(c):
            raise ValueError("Abscisse non finie dans la fausse position.")
        if not a < c < b:
            raise RuntimeError("Interpolation non intérieure : arrondi ou débordement.")
        fc = f(c)
        if not math.isfinite(fc):
            raise ValueError("Évaluation non finie.")
        if abs(fc) <= tol_f:
            return c, k
        if (fa < 0.0) != (fc < 0.0):
            b, fb = c, fc
        else:
            a, fa = c, fc
    raise RuntimeError("Nombre maximal d'itérations atteint.")

def illinois(f, a, b, tol_f=1e-12, max_iter=100):
    if not (a < b and math.isfinite(a) and math.isfinite(b)
            and 0 < tol_f < math.inf):
        raise ValueError("Exiger des bornes finies, a < b et une tolérance valide.")
    fa, fb = f(a), f(b)      # vraies valeurs : signes et résidu
    if not (math.isfinite(fa) and math.isfinite(fb)):
        raise ValueError("Évaluations initiales non finies.")
    if abs(fa) <= tol_f:
        return a, 0
    if abs(fb) <= tol_f:
        return b, 0
    if (fa < 0.0) == (fb < 0.0):
        raise ValueError("Signes initiaux non opposés.")
    wa, wb = fa, fb          # valeurs utilisées par la corde
    cote = 0                # +1 : b conservé ; -1 : a conservé
    for k in range(1, max_iter + 1):
        c = (a * wb - b * wa) / (wb - wa)
        if not math.isfinite(c):
            raise ValueError("Abscisse non finie dans Illinois.")
        if not a < c < b:
            raise RuntimeError("Interpolation non intérieure : arrondi ou débordement.")
        fc = f(c)
        if not math.isfinite(fc):
            raise ValueError("Évaluation non finie.")
        if abs(fc) <= tol_f:
            return c, k
        if (fa < 0.0) != (fc < 0.0):  # a est conservé
            b, fb, wb = c, fc, fc
            if cote == -1:
                wa *= 0.5
            cote = -1
        else:                       # b est conservé
            a, fa, wa = c, fc, fc
            if cote == 1:
                wb *= 0.5
            cote = 1
    raise RuntimeError("Nombre maximal d'itérations atteint.")



def f(x):
    return x**2 - 25.0

x1, n1 = fausse_position(f, 0.0, 10.0)
x2, n2 = illinois(f, 0.0, 10.0)
print(f"Fausse position : x = {x1:.12f} ; itérations = {n1}")
print(f"Illinois         : x = {x2:.12f} ; itérations = {n2}")
