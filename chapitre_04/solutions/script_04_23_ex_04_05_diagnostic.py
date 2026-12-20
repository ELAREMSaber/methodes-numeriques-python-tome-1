# Chapitre 4 – Script 4.23 – Solution 4.5

def tableau_reel(x):
    return np.asarray(x, dtype=float)

def verifier_systeme(A, b, carree=True):
    A, b = tableau_reel(A), tableau_reel(b)
    if A.ndim != 2 or b.shape != (A.shape[0],):
        raise ValueError("Dimensions incompatibles")
    if carree and A.shape[0] != A.shape[1]:
        raise ValueError("Matrice carrée requise")
    return A, b

import numpy as np


def diagnostiquer(A, b, x_hat, norme="2"):
    """Valide les données avant de former les indicateurs."""
    if norme not in ("2", "inf"):
        raise ValueError("Choisir la norme '2' ou 'inf'")
    if any(np.iscomplexobj(v) for v in (A, b, x_hat)):
        raise ValueError("Données réelles requises")
    A, b = verifier_systeme(A, b)
    x_hat = tableau_reel(x_hat)
    if A.shape[0] == 0 or x_hat.shape != (A.shape[1],):
        raise ValueError("Dimensions incompatibles ou système vide")
    if not all(np.all(np.isfinite(v)) for v in (A, b, x_hat)):
        raise ValueError("Données non finies")

    p = 2 if norme == "2" else np.inf
    with np.errstate(over="raise", invalid="raise", divide="raise"):
        r = b - A @ x_hat
        valeurs = [np.linalg.norm(v, p) for v in (r, A, x_hat, b)]
        if not np.all(np.isfinite(valeurs)):
            raise FloatingPointError("Norme non finie")
        for v, nv in zip((r, A, x_hat, b), valeurs):
            if nv == 0.0 and np.any(v != 0.0):
                raise FloatingPointError("Sous-flux dans une norme")
        nr, nA, nx, nb = valeurs
        produit = nA * nx
        if produit == 0.0 and nA > 0.0 and nx > 0.0:
            raise FloatingPointError("Sous-flux dans le dénominateur")
        denom = produit + nb
        if not np.isfinite(denom):
            raise FloatingPointError("Dénominateur non fini")
        rr = nr / nb if nb > 0.0 else np.nan
        eta = nr / denom if denom > 0.0 else 0.0
    return dict(residu=r, norme_residu=nr, residu_relatif=rr, eta=eta)

if __name__ == "__main__":
    A = np.array([[2.0, 1.0], [1.0, 3.0]])
    b = np.array([1.0, 2.0])
    x = np.linalg.solve(A, b)

    d2 = diagnostiquer(A, b, x, norme="2")
    dinf = diagnostiquer(A, b, x, norme="inf")

    A_diag = np.diag([1.0, 2.0, 4.0])
    b_diag = np.ones(3)
    x_diag = np.array([1.0, 0.5, 0.25])
    ddiag = diagnostiquer(A_diag, b_diag, x_diag, norme="2")
    assert np.allclose(ddiag["residu"], 0.0, rtol=0.0, atol=1e-15)

    # Pour b nul, vérifier explicitement la convention NaN du résidu relatif.
    dzero = diagnostiquer(
        np.zeros((2, 2)), np.zeros(2), np.zeros(2), norme="2"
    )
    assert np.array_equal(dzero["residu"], np.zeros(2))
    assert np.isnan(dzero["residu_relatif"])
    assert dzero["eta"] == 0.0

    print(f"norme 2   : ||r||={d2['norme_residu']:.3e}, "
          f"rr={d2['residu_relatif']:.3e}, eta_A,b={d2['eta']:.3e}")

    print(f"norme inf : ||r||={dinf['norme_residu']:.3e}, "
          f"rr={dinf['residu_relatif']:.3e}, eta_A,b={dinf['eta']:.3e}")
