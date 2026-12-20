# Chapitre 1 – Figures 1.2 et 1.3

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter, NullLocator

DESTINATION = Path(__file__).resolve().parents[2] / "Figures"
LARGEUR_COMPOSEE_PT = 252.0
DIMENSIONS_PT = {
    "ch1_profil_thermique_diagnostic": (461.196875, 394.5393438031),
    "ch1_figure_temperature_mesuree": (395.666875, 250.9436529608),
}


# Largeurs minimales des traits dans les fichiers vectoriels, en points.
# Après réduction dans le livre, elles correspondent à 0,76 point.
TRAIT_MIN_PT = {
    "ch1_profil_thermique_diagnostic": 1.389829,
    "ch1_figure_temperature_mesuree": 1.192344,
}


def graduation(decimales):
    def formater(valeur, position):
        return f"{valeur:.{decimales}f}".replace(".", ",").replace("-", "−")
    return FuncFormatter(formater)


def preparer_traits(fig, minimum):
    """Préserver les traits fins et la cadence des pointillés après réduction."""
    for axe in fig.axes:
        axe.tick_params(width=minimum)
        for bord in axe.spines.values():
            bord.set_linewidth(minimum)
        for objet in axe.patches:
            objet.set_linewidth(minimum)
        for ligne in axe.get_xgridlines() + axe.get_ygridlines():
            if ligne.get_visible():
                rapport = ligne.get_linewidth() / minimum
                motif = plt.rcParams["lines.dotted_pattern"]
                ligne.set_linewidth(minimum)
                ligne.set_linestyle((0, tuple(rapport * x for x in motif)))
        lignes = list(axe.lines)
        legende = axe.get_legend()
        if legende is not None:
            legende.get_frame().set_linewidth(minimum)
            lignes.extend(legende.get_lines())
        for ligne in lignes:
            if 0 < ligne.get_linewidth() < minimum:
                ligne.set_linewidth(minimum)
            if 0 < ligne.get_markeredgewidth() < minimum:
                ligne.set_markeredgewidth(minimum)


def initialiser(nom, *, nrows=1, height_ratios=None):
    largeur, hauteur = DIMENSIONS_PT[nom]
    corps = 7.5 * largeur / LARGEUR_COMPOSEE_PT
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": corps,
        "mathtext.fontset": "dejavusans", "axes.labelsize": corps,
        "xtick.labelsize": corps, "ytick.labelsize": corps,
        "legend.fontsize": corps, "axes.linewidth": 0.8,
        "lines.linewidth": 1.45, "pdf.fonttype": 42,
        "axes.unicode_minus": True, "savefig.bbox": None,
    })
    fig, axes = plt.subplots(
        nrows=nrows, figsize=(largeur / 72, hauteur / 72),
        gridspec_kw={"height_ratios": height_ratios} if height_ratios else None,
    )
    return fig, axes, corps


def enregistrer(fig, nom):
    if nom in TRAIT_MIN_PT:
        preparer_traits(fig, TRAIT_MIN_PT[nom])
    DESTINATION.mkdir(parents=True, exist_ok=True)
    fig.savefig(DESTINATION / f"{nom}.pdf", bbox_inches=None, metadata={
        "Title": nom.replace("_", " "),
        "Author": "Saber EL AREM",
        "Subject": "Méthodes numériques avec Python",
        "Creator": "Matplotlib", "CreationDate": None, "ModDate": None,
    })
    plt.close(fig)


def grille(axe):
    axe.grid(True, which="major", color="0.80", linestyle=":", linewidth=0.65)
    axe.set_axisbelow(True)


def limites_lineaires(valeurs, marge=0.05):
    minimum, maximum = np.min(valeurs), np.max(valeurs)
    delta = marge * (maximum - minimum)
    return minimum - delta, maximum + delta


def thermique_profil():
    nom = "ch1_profil_thermique_diagnostic"
    x = np.linspace(0, 0.4, 9)
    modele = 22 + 56 * np.exp(-x / 0.16)
    ecarts_imposes = np.array([.2, -.3, .4, -1., .2, -.1, .5, -.3, .1])
    mesures = modele + ecarts_imposes
    ecarts = mesures - modele
    fig, axes, _ = initialiser(nom, nrows=2, height_ratios=[2, 1])
    fig.subplots_adjust(left=.175, right=.98, bottom=.145, top=.975, hspace=.15)
    axes[0].plot(x, modele, "k-", label="Modèle")
    axes[0].plot(x, mesures, "o", color="black", mfc="white", ms=4.7, label="Mesures")
    axes[0].set_ylabel(r"Température $T$ (°C)")
    axes[0].legend(loc="upper right", frameon=False, borderpad=.3, labelspacing=.25)
    axes[0].set_ylim(*limites_lineaires(np.r_[modele, mesures]))
    axes[0].set_yticks(np.arange(30, 81, 10))
    axes[0].tick_params(labelbottom=False)
    axes[1].axhspan(-.8, .8, color="0.88", zorder=0)
    axes[1].axhline(0, color="0.35", lw=.9)
    axes[1].plot(x, ecarts, "s", color="black", mfc="white", ms=4.6)
    axes[1].set_ylim(*limites_lineaires(np.r_[ecarts, -.8, .8]))
    axes[1].set_yticks([-1., -.5, 0, .5])
    axes[1].yaxis.set_major_formatter(graduation(1))
    axes[1].set_ylabel("Écart (°C)")
    axes[1].set_xlabel(r"Position $x$ (m)")
    for axe in axes:
        axe.set_xlim(-.02, .42)
        axe.set_xticks(np.arange(0, .401, .05))
        axe.xaxis.set_major_formatter(graduation(2))
        grille(axe)
    enregistrer(fig, nom)


def thermique_mesures():
    nom = "ch1_figure_temperature_mesuree"
    x = np.linspace(0, .4, 9)
    mesures = np.array([78.2, 62.7, 52.4, 42.9, 38.2, 33.6, 31.1, 28.0, 26.7])
    fig, axe, _ = initialiser(nom)
    fig.subplots_adjust(left=.16, right=.98, bottom=.19, top=.97)
    axe.plot(x, mesures, "o-", color="black", mfc="white", ms=4.8)
    axe.set_xlim(-.02, .42)
    axe.set_ylim(*limites_lineaires(mesures))
    axe.set_xticks(np.arange(0, .401, .05))
    axe.xaxis.set_major_formatter(graduation(2))
    axe.set_yticks(np.arange(30, 81, 10))
    axe.set_xlabel(r"Position $x$ (m)")
    axe.set_ylabel(r"Température $T$ (°C)")
    grille(axe)
    enregistrer(fig, nom)


if __name__ == "__main__":
    thermique_profil()
    thermique_mesures()
