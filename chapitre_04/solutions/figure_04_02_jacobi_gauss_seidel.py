# Chapitre 4 – Figure 4.2

from io import BytesIO
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


DIMENSIONS = {
    "ch4_jacobi_gs_convergence": (451.2087864258, 279.98375),
}


def style(taille, trait_min=1.105841):
    """Polices dimensionnées pour la largeur finale de 88,968 mm."""
    return {
        "font.family": "DejaVu Sans",
        "font.size": taille,
        "axes.labelsize": taille,
        "axes.titlesize": taille,
        "xtick.labelsize": taille,
        "ytick.labelsize": taille,
        "legend.fontsize": taille,
        # Épaisseurs avant réduction à la largeur imprimée de 88,968 mm.
        "axes.linewidth": trait_min,
        "xtick.major.width": trait_min,
        "xtick.minor.width": trait_min,
        "ytick.major.width": trait_min,
        "ytick.minor.width": trait_min,
        "grid.color": "0.85",
        "grid.linewidth": trait_min,
        "lines.markeredgewidth": trait_min,
        "lines.linewidth": max(1.2, trait_min),
        # Conserver la longueur des tirets lors du renforcement des traits.
        "lines.scale_dashes": False,
        "lines.dashed_pattern": (4.44, 1.92),
        "lines.dashdot_pattern": (7.68, 1.92, 1.2, 1.92),
        "pdf.fonttype": 42,
        "savefig.facecolor": "white",
    }


def nouvelle_figure(nom):
    largeur, hauteur = DIMENSIONS[nom]
    return plt.figure(figsize=(largeur / 72.0, hauteur / 72.0))


def enregistrer(fig, nom, dossier):
    # Un recadrage « tight » changerait les dimensions et la pagination.
    # Préparer entièrement le PDF avant de remplacer le fichier existant.
    contenu = BytesIO()
    fig.savefig(contenu, format="pdf", bbox_inches=None)
    plt.close(fig)
    (dossier / f"{nom}.pdf").write_bytes(contenu.getvalue())


def trajectoire(A, b, methode, kmax=40):
    """Calcul de la solution de l'exercice Jacobi/Gauss–Seidel."""
    x = np.zeros_like(b)
    historique = []
    for _ in range(kmax):
        if methode == "jacobi":
            D = np.diag(A)
            x = (b - (A - np.diag(D)) @ x) / D
        else:
            for i in range(len(b)):
                x[i] = (b[i] - A[i, :i] @ x[:i]
                        - A[i, i + 1:] @ x[i + 1:]) / A[i, i]
        historique.append(np.linalg.norm(b - A @ x) / np.linalg.norm(b))
    return np.array(historique)


def donnees_jacobi_gs():
    n = 50
    b = np.ones(n)
    A1 = 4 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
    A2 = np.kron(np.eye(n // 2), np.array([[1., 2.], [2., 1.]]))
    courbes = []
    for nom, A, marqueur in (("A1", A1, "o"), ("A2", A2, "s")):
        for methode, libelle, trait in (
            ("jacobi", "Jacobi", "-"),
            ("gauss_seidel", "Gauss–Seidel", "--"),
        ):
            courbes.append((f"{libelle}, {nom}", trajectoire(A, b, methode),
                            trait, marqueur))
    return np.arange(1, 41), courbes


def figure_jacobi_gs(dossier):
    nom = "ch4_jacobi_gs_convergence"
    with plt.rc_context(style(13.5, trait_min=1.359741)):
        fig = nouvelle_figure(nom)
        ax = fig.add_axes([0.175, 0.175, 0.805, 0.635])
        k, courbes = donnees_jacobi_gs()
        for libelle, residus, trait, marqueur in courbes:
            ax.semilogy(k, residus, color="black", linestyle=trait,
                        marker=marqueur, markevery=5, markersize=4,
                        label=libelle)
        ax.set_xlabel("Itération")
        ax.set_ylabel(r"$\|r_k\|_2/\|b\|_2$")
        ax.set_xticks(np.arange(0, 41, 10))
        ax.set_yticks(10.0 ** np.arange(-13, 23, 5))
        ax.grid(True, which="both")
        handles, labels = ax.get_legend_handles_labels()
        fig.legend(handles, labels, loc="upper center", ncol=2,
                   bbox_to_anchor=(0.565, 0.985), frameon=False,
                   borderaxespad=0, borderpad=0, labelspacing=0.3,
                   handlelength=2.0, columnspacing=1.5)
        enregistrer(fig, nom, dossier)


if __name__ == "__main__":
    dossier = Path(__file__).resolve().parents[2] / "Figures"
    dossier.mkdir(parents=True, exist_ok=True)
    figure_jacobi_gs(dossier)
