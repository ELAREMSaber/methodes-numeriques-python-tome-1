# Chapitre 4 – Script 4.21 – Solution 4.3

import numpy as np

def orthogonale_aleatoire(n, rng):
    """
    Construit une matrice orthogonale via QR.
    """
    M = rng.standard_normal((n, n))
    Q, _ = np.linalg.qr(M)
    return Q

if __name__ == "__main__":
    rng = np.random.default_rng(0)
    n = 12

    U = orthogonale_aleatoire(n, rng)
    V = orthogonale_aleatoire(n, rng)

    sigma = np.geomspace(1.0, 1.0e-12, num=n)
    # Fixer les valeurs singulières en combinant deux matrices orthogonales.
    A = U @ np.diag(sigma) @ V.T

    b = U[:, -1]
    x = np.linalg.solve(A, b)

    # Perturbation dans la direction singulière la plus sensible.
    dA = sigma[-1] * np.outer(U[:, -1], V[:, -1])

    # La perturbation double la plus petite valeur singulière en arithmétique exacte.
    A2 = A + dA
    x2 = np.linalg.solve(A2, b)

    r1 = b - A @ x
    r2 = b - A2 @ x2

    rel_x = np.linalg.norm(x2 - x, 2) / np.linalg.norm(x, 2)
    rel_r1 = np.linalg.norm(r1, 2) / np.linalg.norm(b, 2)
    rel_r2 = np.linalg.norm(r2, 2) / np.linalg.norm(b, 2)
    eta1 = np.linalg.norm(r1, 2) / (
        np.linalg.norm(A, 2) * np.linalg.norm(x, 2)
        + np.linalg.norm(b, 2)
    )
    eta2 = np.linalg.norm(r2, 2) / (
        np.linalg.norm(A2, 2) * np.linalg.norm(x2, 2)
        + np.linalg.norm(b, 2)
    )

    print(f"cond_2(A) = {np.linalg.cond(A, 2):.3e}")
    print(f"variation relative de x = {rel_x:.3e}")
    ecart_demi = np.linalg.norm(x2 - 0.5*x) / np.linalg.norm(0.5*x)
    print(f"écart relatif à x/2     = {ecart_demi:.3e}")
    print(f"résidu relatif avant    = {rel_r1:.3e}")
    print(f"résidu relatif après    = {rel_r2:.3e}")
    print(f"eta_A,b avant           = {eta1:.3e}")
    print(f"eta_A,b après           = {eta2:.3e}")
