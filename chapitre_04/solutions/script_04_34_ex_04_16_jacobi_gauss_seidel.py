# Chapitre 4 – Script 4.34 – Solution 4.16

import numpy as np
import matplotlib.pyplot as plt


def trajectoire(A, b, methode, kmax=40):
    x = np.zeros_like(b)
    h = []
    for _ in range(kmax):
        if methode == "jacobi":
            D = np.diag(A)
            x = (b - (A - np.diag(D)) @ x) / D
        else:
            for i in range(len(b)):
                x[i] = (b[i] - A[i, :i] @ x[:i]
                        - A[i, i+1:] @ x[i+1:]) / A[i, i]
        h.append(np.linalg.norm(b - A @ x) / np.linalg.norm(b))
    return np.array(h)


def rayons_spectraux(A):
    D = np.diag(np.diag(A))
    L, U = -np.tril(A, -1), -np.triu(A, 1)
    G_j = np.linalg.solve(D, L + U)
    G_gs = np.linalg.solve(D - L, U)
    return max(abs(np.linalg.eigvals(G_j))), max(abs(np.linalg.eigvals(G_gs)))


n = 50
b = np.ones(n)
A1 = 4*np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
A2 = np.kron(np.eye(n//2), np.array([[1., 2.], [2., 1.]]))

fig, ax = plt.subplots(figsize=(6.4, 4.0))
for nom, A, marqueur in (("A1", A1, "o"), ("A2", A2, "s")):
    hj = trajectoire(A, b, "jacobi")
    hgs = trajectoire(A, b, "gauss_seidel")
    rho_j, rho_gs = rayons_spectraux(A)
    print(f"{nom}: rho_J={rho_j:.3f}, rho_GS={rho_gs:.3f}, "
          f"r_J={hj[-1]:.3e}, r_GS={hgs[-1]:.3e}")
    k = np.arange(1, len(hj) + 1)
    ax.semilogy(k, hj, color="black", linestyle="-", marker=marqueur,
                markevery=5, markersize=3, label=f"Jacobi, {nom}")
    ax.semilogy(k, hgs, color="black", linestyle="--", marker=marqueur,
                markevery=5, markersize=3, label=f"Gauss-Seidel, {nom}")

ax.set_xlabel("Itération")
ax.set_ylabel(r"$\|r_k\|_2/\|b\|_2$")
ax.grid(True, which="both", color="0.85", linewidth=0.5)
ax.legend(fontsize=8)
fig.tight_layout()
plt.show()
