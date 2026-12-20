# Chapitre 4 – Script 4.39 – Solution 4.21

def norme2(v):
    return float(np.linalg.norm(v, 2))

def matrice_poisson_2d(n):
    T = diags([-np.ones(n-1), 2*np.ones(n), -np.ones(n-1)],
              [-1, 0, 1], format="csr")
    I = identity(n, format="csr")
    return kron(I, T, format="csr") + kron(T, I, format="csr")

import numpy as np
from scipy.sparse import diags, kron, identity
from scipy.sparse.linalg import cg

if __name__ == "__main__":
    n = 50
    A = matrice_poisson_2d(n)
    N = A.shape[0]

    b = np.ones(N)
    x0 = np.zeros(N)

    nb = float(np.linalg.norm(b, np.inf))
    nA = float(np.max(np.asarray(np.abs(A).sum(axis=1)).ravel()))

    tau = 1e-10
    hist_rr, hist_eta = [], []

    # Comparer les deux diagnostics en norme infinie sur les mêmes itérés.
    def callback(xk):
        r = b - A @ xk
        nr = float(np.linalg.norm(r, np.inf))
        rr = nr / nb
        eta = nr / (nA * float(np.linalg.norm(xk, np.inf)) + nb)
        hist_rr.append(rr)
        hist_eta.append(eta)

    callback(x0)  # Inclure le diagnostic initial, à k = 0.

    x_hat, info = cg(
        A, b, x0=x0, rtol=1e-14, atol=0.0,
        maxiter=5000, callback=callback
    )

    # Indices de franchissement des seuils (si atteints)
    k_rr = next((k for k, v in enumerate(hist_rr) if v <= tau), None)
    k_eta = next((k for k, v in enumerate(hist_eta) if v <= tau), None)

    r_final = b - A @ x_hat
    nr_final = float(np.linalg.norm(r_final, np.inf))
    rr_final = nr_final / nb
    eta_final = nr_final / (nA * float(np.linalg.norm(x_hat, np.inf)) + nb)

    print(f"Statut SciPy info = {info} (0 : succès déclaré)")
    print(f"résidu relatif final = {rr_final:.3e}")
    print(f"eta_A,b finale       = {eta_final:.3e}")
    print(f"premier k avec résidu relatif <= tau : {k_rr}")
    print(f"premier k avec eta_A,b <= tau        : {k_eta}")
    # CG teste la norme 2 ; la vérifier séparément de nos deux courbes en norme infinie.
    rr2 = norme2(r_final) / norme2(b)
    print(f"résidu relatif final en norme 2 = {rr2:.3e}")
    print(f"critère interne confirmé au recalcul = {rr2 <= 1e-14}")
