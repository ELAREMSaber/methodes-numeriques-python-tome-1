# Chapitre 6 – Figures 6.1 à 6.3

from io import BytesIO
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import LogLocator, NullLocator
import numpy as np
from scipy.interpolate import make_smoothing_spline
from scipy.signal import savgol_filter


DIMENSIONS = {
    "ch6_derivation_convergence": (366.9594990282, 230.15952),
    "ch6_derivation_donnees_bruitees": (366.95952, 388.55952),
    "ch6_quadrature_convergence": (366.95952, 230.15952),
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


def donnees_derivation():
    # Grille du PDF d'origine ; l'ordre des opérations de Richardson est
    # conservé, car il influe sur la courbe près de la limite d'arrondi.
    h = np.logspace(-15.0, -0.7, 260)
    d_h = (np.exp(1.0 + h) - np.exp(1.0 - h)) / (2.0 * h)
    d_h2 = (np.exp(1.0 + h / 2.0) - np.exp(1.0 - h / 2.0)) / h
    d_richardson = d_h2 + (d_h2 - d_h) / 3.0
    reference = np.exp(1.0)
    return h, np.abs(d_h - reference), np.abs(d_richardson - reference)


def decimal(valeur, chiffres):
    """Virgule décimale et signe moins typographique pour les graphiques."""
    return f"{valeur:.{chiffres}f}".replace(".", ",").replace("-", "−")


def pente(h, erreur, masque):
    return np.polyfit(np.log(h[masque]), np.log(erreur[masque]), 1)[0]


def figure_derivation(dossier):
    nom = "ch6_derivation_convergence"
    with plt.rc_context(style(11)):
        fig = nouvelle_figure(nom)
        ax = fig.add_axes([0.185, 0.205, 0.79, 0.61])
        h, e_centree, e_richardson = donnees_derivation()
        p_centree = pente(h, e_centree, (h >= 1e-4) & (h <= 1e-1))
        p_richardson = pente(h, e_richardson, (h >= 1e-2) & (h <= 1e-1))
        ax.loglog(h, e_centree, color="black", linestyle="-",
                  label=f"Différence centrée (pente ≈ {decimal(p_centree, 2)})")
        ax.loglog(h, e_richardson, color="black", linestyle="--",
                  label=f"Richardson (pente ≈ {decimal(p_richardson, 2)})")
        ax.set_xlabel("Pas h")
        ax.set_ylabel("Écart à la référence flottante")
        ax.set_xticks(10.0 ** np.arange(-14, 1, 2))
        ax.set_yticks(10.0 ** np.arange(-13, 0, 2))
        ax.xaxis.set_minor_locator(NullLocator())
        ax.grid(True, which="major")
        handles, labels = ax.get_legend_handles_labels()
        fig.legend(handles, labels, loc="upper center",
                   bbox_to_anchor=(0.58, 0.985), frameon=False,
                   borderaxespad=0, borderpad=0, labelspacing=0.3,
                   handlelength=2.0)
        enregistrer(fig, nom, dossier)


def donnees_bruitees():
    rng = np.random.default_rng(0)
    t = np.linspace(0.0, 10.0, 400)
    h = t[1] - t[0]
    y = np.sin(t) + 0.05 * rng.standard_normal(t.size)
    exact = np.cos(t)
    differences = np.gradient(y, h, edge_order=1)
    savgol = savgol_filter(y, 21, 3, deriv=1, delta=h, mode="interp")
    spline = make_smoothing_spline(t, y, lam=None).derivative()(t)
    return t, exact, [differences, savgol, spline]


def figure_donnees_bruitees(dossier):
    nom = "ch6_derivation_donnees_bruitees"
    largeur, hauteur = DIMENSIONS[nom]
    with plt.rc_context(style(11)):
        fig = nouvelle_figure(nom)
        t, exact, courbes = donnees_bruitees()
        axes = []
        titres = ["Différences finies", "Savitzky–Golay", "Spline de lissage"]
        for bas, titre, derivee in zip([268, 154, 40], titres, courbes):
            ax = fig.add_axes([58 / largeur, bas / hauteur,
                               (largeur - 66) / largeur, 78 / hauteur],
                              sharex=axes[0] if axes else None,
                              sharey=axes[0] if axes else None)
            axes.append(ax)
            ax.plot(t, derivee, color="0.35", linewidth=plt.rcParams["axes.linewidth"],
                    label="Dérivée calculée")
            ax.plot(t, exact, color="black", linestyle="--", linewidth=1.2,
                    label="cos(t)")
            reqm = np.sqrt(np.mean((derivee - exact) ** 2))
            ax.set_title(f"{titre} : REQM = {reqm:.4f}", loc="left", pad=6)
            ax.set_ylabel("Dérivée")
            # Même échelle dans les trois panneaux. La borne 5,6 montre
            # aussi le maximum 5,3495 de la différence finie, auparavant
            # coupé par la limite 5,1 du PDF d'origine.
            ax.set_ylim(-5.6, 5.6)
            ax.set_yticks([-5.0, -2.5, 0.0, 2.5, 5.0])
            ax.set_xticks(np.arange(0, 11, 2))
            ax.grid(True)
        # Les valeurs de REQM gardent le point de la sortie Python.
        axes[0].yaxis.set_major_formatter(lambda y, pos: decimal(y, 1))
        for ax in axes[:-1]:
            ax.tick_params(labelbottom=False)
        axes[-1].set_xlabel("t (sans dimension)")
        # La légende commune reste hors des tracés, sans masquer de données.
        handles, labels = axes[0].get_legend_handles_labels()
        fig.legend(handles, labels, loc="upper center", ncol=2,
                   bbox_to_anchor=(0.56, 0.985), frameon=False,
                   borderaxespad=0, borderpad=0, handlelength=2.0,
                   columnspacing=1.5)
        enregistrer(fig, nom, dossier)


def point_milieu(f, a, b, N):
    h = (b - a) / N
    x = a + (np.arange(N) + 0.5) * h
    return h * np.sum(f(x))


def trapezes(f, a, b, N):
    h = (b - a) / N
    x = np.linspace(a, b, N + 1)
    y = f(x)
    return h * (0.5 * y[0] + np.sum(y[1:-1]) + 0.5 * y[-1])


def simpson(f, a, b, N):
    if N < 2 or N % 2 != 0:
        raise ValueError("N doit etre un entier positif pair.")
    h = (b - a) / N
    x = np.linspace(a, b, N + 1)
    y = f(x)
    return (h / 3.0) * (y[0] + y[-1] + 4.0 * np.sum(y[1:-1:2])
                        + 2.0 * np.sum(y[2:-1:2]))


def donnees_quadrature():
    N = 2 ** np.arange(3, 10)
    h = 1.0 / N
    courbes = []
    for libelle, methode, trait, marqueur in (
        ("Point milieu", point_milieu, "-", "o"),
        ("Trapèzes", trapezes, "--", "s"),
        ("Simpson", simpson, "-.", "^"),
    ):
        erreur = np.array([abs(methode(np.exp, 0, 1, int(n)) - (np.e - 1))
                           for n in N])
        courbes.append((libelle, erreur, trait, marqueur))
    return h, courbes


def figure_quadrature(dossier):
    nom = "ch6_quadrature_convergence"
    with plt.rc_context(style(11)):
        fig = nouvelle_figure(nom)
        ax = fig.add_axes([0.185, 0.205, 0.79, 0.55])
        h, courbes = donnees_quadrature()
        for libelle, erreur, trait, marqueur in courbes:
            p = pente(h, erreur, erreur > 1e-13)
            ax.loglog(h, erreur, color="black", linestyle=trait,
                      marker=marqueur, markerfacecolor="white", markersize=4,
                      label=f"{libelle} (pente ≈ {decimal(p, 2)})")
        ax.set_xlabel("Pas h = 1/N")
        ax.set_ylabel("Erreur absolue")
        ax.xaxis.set_major_locator(LogLocator(base=10, numticks=4))
        ax.set_yticks(10.0 ** np.arange(-12, -3, 2))
        ax.grid(True, which="major")
        handles, labels = ax.get_legend_handles_labels()
        fig.legend(handles, labels, loc="upper center",
                   bbox_to_anchor=(0.58, 0.985), frameon=False,
                   borderaxespad=0, borderpad=0, labelspacing=0.3,
                   handlelength=2.0)
        enregistrer(fig, nom, dossier)


if __name__ == "__main__":
    dossier = Path(__file__).resolve().parents[2] / "Figures"
    dossier.mkdir(parents=True, exist_ok=True)
    figure_derivation(dossier)
    figure_donnees_bruitees(dossier)
    figure_quadrature(dossier)
