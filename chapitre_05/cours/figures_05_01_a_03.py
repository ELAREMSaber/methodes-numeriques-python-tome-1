# Chapitre 5 – Figures 5.1 à 5.3

"""Reproduire les trois figures sur l'interpolation et l'approximation.

Les fichiers PDF sont placés dans Figures/ à la racine du dossier de
ressources. L'option --dossier permet de choisir une autre destination.
"""
import argparse
from io import BytesIO
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter, NullLocator
import numpy as np
from scipy.interpolate import BarycentricInterpolator, CubicSpline


# Épaisseur minimale de 0,76 point après mise à l'échelle par pdfLaTeX.
TRAIT_MIN = round(0.76 / 1.00005, 6)
STYLE = {
    "font.family": "DejaVu Sans",
    "font.size": 7.5,
    "mathtext.fontset": "dejavusans",
    "pdf.fonttype": 42,
    "axes.linewidth": TRAIT_MIN,
    "axes.labelpad": 2.5,
    "axes.axisbelow": True,
    "grid.linewidth": TRAIT_MIN,
    "grid.color": "0.86",
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "xtick.major.width": TRAIT_MIN,
    "ytick.major.width": TRAIT_MIN,
    "xtick.major.pad": 2.4,
    "ytick.major.pad": 2.4,
    "legend.frameon": False,
    "legend.handlelength": 2.7,
    "legend.handletextpad": 0.55,
    "legend.labelspacing": 0.32,
    "legend.columnspacing": 1.2,
    "legend.borderpad": 0.0,
    "legend.borderaxespad": 0.0,
    "lines.linewidth": 0.95,
    "lines.markeredgewidth": TRAIT_MIN,
    "lines.markersize": 3.8,
    "savefig.facecolor": "white",
}


def decimal(x, _):
    return f"{x:g}".replace(".", ",").replace("-", "−")


def cadre(hauteur, sommet, gauche=0.15):
    """Dimensions en mm pour une inclusion à 66 % de la largeur du texte."""
    fig = plt.figure(figsize=(88.968 / 25.4, hauteur / 25.4))
    ax = fig.add_axes([gauche, 0.165, 0.96 - gauche, sommet - 0.165])
    ax.xaxis.set_major_formatter(FuncFormatter(decimal))
    ax.yaxis.set_major_formatter(FuncFormatter(decimal))
    ax.grid(True)
    return fig, ax


def enregistrer(fig, dossier, nom):
    contenu = BytesIO()
    fig.savefig(contenu, format="pdf", bbox_inches=None,
                metadata={"Creator": "Matplotlib", "CreationDate": None})
    plt.close(fig)
    (dossier / f"{nom}.pdf").write_bytes(contenu.getvalue())


def runge(x):
    return 1 / (1 + 25 * x**2)


def interpolants(n, grille):
    """Deux polynômes de degré au plus n et un interpolant affine par morceaux."""
    x = np.linspace(-1, 1, n + 1)
    k = np.arange(n + 1)
    u = np.cos((2*k + 1) * np.pi / (2*n + 2))
    p = BarycentricInterpolator(x, runge(x), rng=0)
    q = BarycentricInterpolator(u, runge(u), rng=0)
    np.testing.assert_allclose(p(x), runge(x), atol=1e-13, rtol=0)
    np.testing.assert_allclose(q(u), runge(u), atol=1e-13, rtol=0)
    return p(grille), q(grille), np.interp(grille, x, runge(x))


def figure_runge(dossier, grille, exact):
    p, q, _ = interpolants(12, grille)
    fig, ax = cadre(73, 0.788)
    ax.plot(grille, exact, color="0.48", lw=1.8, label="Fonction de Runge")
    ax.plot(grille, p, color="black", label="Polynôme, nœuds équidistants")
    ax.plot(grille, q, color="black", ls="--", label="Polynôme, nœuds de Tchebychev")
    ax.set_xlim(-1, 1)
    ax.set_ylim(-3.9, 1.18)
    ax.set_xticks([-1, -0.5, 0, 0.5, 1])
    ax.set_yticks([-3, -2, -1, 0, 1])
    ax.set_xlabel("Abscisse $x$")
    ax.set_ylabel("Valeur de la fonction ou du polynôme")
    fig.legend(loc="upper center", bbox_to_anchor=(0.54, 0.99))

    # L'échelle principale ne sépare guère la courbe de f et celle de q.
    detail = ax.inset_axes([0.235, 0.165, 0.62, 0.30])
    detail.set_title(r"Nœuds de Tchebychev, $P_{12}-f$", fontsize=7.8, pad=2.5,
                     bbox={"facecolor": "white", "edgecolor": "none", "pad": 0.1})
    detail.plot(grille, q - exact, color="black", lw=TRAIT_MIN)
    detail.set_xlim(-1, 1)
    detail.set_ylim(-0.08, 0.08)
    detail.set_xticks([-1, 0, 1])
    detail.set_yticks([-0.06, 0, 0.06])
    detail.yaxis.set_major_formatter(FuncFormatter(decimal))
    detail.tick_params(labelsize=7.5, length=1.7, pad=1.7)
    # Le quadrillage principal ne doit pas traverser les graduations de l'encart.
    for texte in detail.get_xticklabels() + detail.get_yticklabels():
        texte.set_bbox({"facecolor": "white", "edgecolor": "none", "pad": 0.35})
    detail.grid(True)
    enregistrer(fig, dossier, "ch5_runge")


def figure_erreurs(dossier, grille, exact):
    indices = np.arange(4, 33, 4)
    erreurs = []
    for n in indices:
        valeurs = interpolants(n, grille)
        ligne = [np.max(np.abs(v - exact)) for v in valeurs]
        # Borne théorique pour l'interpolation affine de la fonction de Runge.
        assert ligne[2] <= 25 / n**2 + 1e-13
        erreurs.append(ligne)

    fig, ax = cadre(69, 0.793, gauche=0.18)
    # Les symboles pleins s'inscrivent dans les carrés aux points très proches.
    styles = [("o-", "black", "black", 2.6, "Polynôme, nœuds équidistants"),
              ("s--", "black", "white", 6.6, "Polynôme, nœuds de Tchebychev"),
              ("^:", "0.35", "0.35", 3.2, "Affine par morceaux, nœuds équidistants")]
    for e, (trait, couleur, fond, taille, nom) in zip(np.array(erreurs).T, styles):
        ax.semilogy(indices, e, trait, color=couleur, label=nom,
                    mfc=fond, ms=taille, mew=TRAIT_MIN, lw=1.0,
                    zorder=2 if fond == "white" else 3)
    ax.set_xlim(3, 33)
    ax.set_ylim(7e-4, 1.6e4)
    ax.set_xticks(indices)
    ax.yaxis.set_major_locator(FixedLocator(10.0**np.arange(-3, 5)))
    ax.yaxis.set_minor_locator(NullLocator())
    ax.set_xlabel(r"Nombre de nœuds moins un, $n$")
    ax.set_ylabel("Écart absolu maximal observé")
    fig.legend(loc="upper center", bbox_to_anchor=(0.515, 0.99))
    enregistrer(fig, dossier, "ch5_erreurs")


def figure_capteur(dossier):
    # La donnée à 0,18 m est exclue des quatre calculs.
    x = np.array([0.05, 0.10, 0.26, 0.36])
    t = np.array([63.0801, 51.8687, 33.2205, 27.8124])
    z, mesure = 0.18, 40.2759
    ell = 0.160120454

    def matrice(s):
        alpha = np.exp(-s / ell)
        return np.column_stack((1 - alpha, alpha))

    def reference(s):
        return 22 + 56 * np.exp(-s / ell)

    theta, _, rang, _ = np.linalg.lstsq(matrice(x), t, rcond=None)
    assert rang == 2
    p = BarycentricInterpolator(x, t, rng=0)
    spline = CubicSpline(x, t, bc_type="natural", extrapolate=False)
    g = np.unique(np.r_[np.linspace(x[0], x[-1], 1001), x, z])
    valeurs = [np.interp(g, x, t), p(g), spline(g), matrice(g) @ theta]
    for v in valeurs[:3]:
        np.testing.assert_allclose(v[np.searchsorted(g, x)], t, rtol=0, atol=1e-12)
    np.testing.assert_allclose([v[np.searchsorted(g, z)] for v in valeurs],
                               [42.5446, 39.9943, 39.8057, 40.2082],
                               rtol=0, atol=5e-5)

    fig, ax = cadre(73, 0.79, gauche=0.16)
    # Vers 0,30 m, les tirets gris et les points noirs restent discernables.
    styles = [("Affine par morceaux", {"color": "black"}),
              ("Polynôme cubique", {"color": "0.38", "ls": (0, (4.4, 3.2))}),
              ("Spline naturelle", {"color": "black", "ls": (0, (0.25, 2.45)),
                                    "lw": 1.12, "dash_capstyle": "round"}),
              ("Profil ajusté", {"color": "0.35", "ls": "-."})]
    for v, (nom, style) in zip(valeurs, styles):
        ax.plot(g, v - reference(g), label=nom, **style)
    ax.plot(x, t - reference(x), "o", color="black", ms=4, mew=TRAIT_MIN,
            mec="white", label="Données utilisées", clip_on=False, zorder=5)
    ax.plot(z, mesure - reference(z), "D", color="black", ms=4.8, mew=1.0,
            mfc="white", label="Donnée retirée", zorder=5)
    ax.set_xlim(x[0], x[-1])
    ax.set_xticks([x[0], x[1], z, x[2], x[3]])
    ax.xaxis.set_major_formatter(FuncFormatter(lambda u, _: f"{u:.2f}".replace(".", ",")))
    ax.set_ylim(-0.61, 2.57)
    ax.set_yticks(np.arange(-0.5, 2.6, 0.5))
    ax.set_xlabel("Position $x$ (m)")
    ax.set_ylabel(r"Écart à $T_{\mathrm{ref}}$ (K)")
    fig.legend(loc="upper center", bbox_to_anchor=(0.505, 0.99), ncol=2)
    enregistrer(fig, dossier, "ch5_capteur")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dossier", type=Path,
                        default=Path(__file__).resolve().parents[2] / "Figures")
    dossier = parser.parse_args().dossier
    dossier.mkdir(parents=True, exist_ok=True)
    grille = np.linspace(-1, 1, 20001)
    with plt.rc_context(STYLE):
        figure_runge(dossier, grille, runge(grille))
        figure_erreurs(dossier, grille, runge(grille))
        figure_capteur(dossier)


if __name__ == "__main__":
    main()
