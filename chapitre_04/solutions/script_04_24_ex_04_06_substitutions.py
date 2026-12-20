# Chapitre 4 – Script 4.24 – Solution 4.6

def substitution_avant(L, b):
    n = len(b)
    x = np.zeros(n)
    for i in range(n):
        # Les composantes d'indice j < i sont déjà connues.
        somme = 0.0
        for j in range(i):
            somme += L[i, j] * x[j]
        x[i] = (b[i] - somme) / L[i, i]
    return x

def substitution_arriere(U, b):
    n = len(b)
    x = np.zeros(n)
    for i in range(n - 1, -1, -1):
        # Les composantes d'indice j > i sont déjà connues.
        somme = 0.0
        for j in range(i + 1, n):
            somme += U[i, j] * x[j]
        x[i] = (b[i] - somme) / U[i, i]
    return x

import numpy as np
from scipy.linalg import solve_triangular

L = np.array([[2., 0., 0.], [1., 3., 0.], [4., -2., 1.]])
b = np.array([2., 4., 3.])
x1 = substitution_avant(L, b)
x2 = solve_triangular(L, b, lower=True)

U = np.array([[2., 1., -1.], [0., 3., 2.], [0., 0., 1.]])
bu = np.array([-2., 5., 1.])
y1 = substitution_arriere(U, bu)
y2 = solve_triangular(U, bu, lower=False)

print(f"avant   : résidu={np.linalg.norm(b-L@x1)/np.linalg.norm(b):.2e}, "
      f"écart SciPy={np.linalg.norm(x1-x2):.2e}")
print(f"arrière : résidu={np.linalg.norm(bu-U@y1)/np.linalg.norm(bu):.2e}, "
      f"écart SciPy={np.linalg.norm(y1-y2):.2e}")

# Cas diagonaux puis triangulaires aléatoires, avec une solution connue.
from time import perf_counter

rng = np.random.default_rng(7)
n = 80
D = np.diag(np.linspace(2.0, 3.0, n))
L = D + 0.02 * np.tril(rng.standard_normal((n, n)), -1)
U = D + 0.02 * np.triu(rng.standard_normal((n, n)), 1)
x_ref = rng.standard_normal(n)
cas = [("diagonale avant", D, substitution_avant, True),
       ("diagonale arrière", D, substitution_arriere, False),
       ("inférieure", L, substitution_avant, True),
       ("supérieure", U, substitution_arriere, False)]
for nom, T, methode, inferieure in cas:
    b = T @ x_ref
    # Répéter pour réduire l'effet d'une mesure isolée ; conserver la médiane.
    temps_python, temps_scipy = [], []
    for _ in range(5):
        debut = perf_counter()
        x_python = methode(T, b)
        temps_python.append(perf_counter() - debut)
        debut = perf_counter()
        x_scipy = solve_triangular(T, b, lower=inferieure)
        temps_scipy.append(perf_counter() - debut)
    rr_python = np.linalg.norm(b - T @ x_python) / np.linalg.norm(b)
    rr_scipy = np.linalg.norm(b - T @ x_scipy) / np.linalg.norm(b)
    assert np.allclose(x_python, x_ref, rtol=1e-12, atol=1e-14)
    assert np.allclose(x_python, x_scipy, rtol=1e-12, atol=1e-14)
    print(f"{nom}: rr_Python={rr_python:.2e}, rr_SciPy={rr_scipy:.2e}")
    print(f"  Python={np.median(temps_python):.3e} s, "
          f"SciPy={np.median(temps_scipy):.3e} s")
