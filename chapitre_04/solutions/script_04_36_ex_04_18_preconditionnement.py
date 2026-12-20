# Chapitre 4 – Script 4.36 – Solution 4.18

def norme2(v):
    return float(np.linalg.norm(v, 2))

def matrice_poisson_2d(n):
    T = diags([-np.ones(n-1), 2*np.ones(n), -np.ones(n-1)],
              [-1, 0, 1], format="csr")
    I = identity(n, format="csr")
    return kron(I, T, format="csr") + kron(T, I, format="csr")

import numpy as np
from scipy.sparse import diags, kron, identity
from scipy.sparse.linalg import LinearOperator, cg


if __name__ == "__main__":
    n = 20
    K = matrice_poisson_2d(n)
    N = K.shape[0]

    scales = np.logspace(-1.0, 1.0, N)
    D = diags(scales, offsets=0, format="csr")
    A = D @ K @ D
    b = np.ones(N)
    x0 = np.zeros(N)
    norme_b = norme2(b)

    def run(preconditioner):
        history = []

        def callback(xk):
            r = b - A @ xk
            history.append(norme2(r) / norme_b)

        x_hat, info = cg(
            A, b, x0=x0, M=preconditioner,
            rtol=1e-8, atol=0.0, maxiter=5000,
            callback=callback,
        )
        if info != 0:
            raise RuntimeError(f"CG n'a pas convergé : info={info}")
        rr = norme2(b - A @ x_hat) / norme_b
        return x_hat, history, rr

    _, hist0, rr0 = run(None)

    diag_A = A.diagonal()
    # Appliquer l'inverse de la diagonale par division, sans matrice inverse dense.
    M_inv = LinearOperator(
        A.shape,
        matvec=lambda v: v / diag_A,
        dtype=float,
    )
    _, hist1, rr1 = run(M_inv)

    print(f"Itérations sans préconditionnement : {len(hist0)}")
    print(f"Itérations avec Jacobi : {len(hist1)}")
    print(f"résidu final sans Jacobi : {rr0:.3e}")
    print(f"résidu final avec Jacobi : {rr1:.3e}")
    print(f"critères recalculés respectés = {rr0 <= 1e-8}, {rr1 <= 1e-8}")
