# Chapitre 1 – Figures 1.4 et 1.5

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter, NullLocator

DESTINATION = Path(__file__).resolve().parents[2] / "Figures"
LARGEUR_COMPOSEE_PT = 252.0
DIMENSIONS_PT = {
    "ch1_exercice07": (434.535875, 353.079875),
    "ch1_solution_vibration_diagnostic": (461.196875, 373.58375),
}


# Largeurs minimales des traits dans les fichiers vectoriels, en points.
# Après réduction dans le livre, elles correspondent à 0,76 point.
TRAIT_MIN_PT = {
    "ch1_exercice07": 1.309487,
    "ch1_solution_vibration_diagnostic": 1.389829,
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


def decharge():
    nom = "ch1_exercice07"
    temps = 1e-3 * np.array([0, 20, 40, 60, 80, 120], dtype=float)
    mesures = np.array([5.02, 3.32, 2.28, 1.78, .98, .47])
    tr = np.linspace(temps[0], temps[-1], 301)
    modele = 5 * np.exp(-tr / .050)
    ecarts = mesures - 5 * np.exp(-temps / .050)
    hors = np.abs(ecarts) > .15
    fig, axes, _ = initialiser(nom, nrows=2, height_ratios=[2.45, 1])
    fig.subplots_adjust(left=.16, right=.98, bottom=.15, top=.975, hspace=.32)
    axes[0].plot(tr, modele, "k-", label="Modèle")
    axes[0].plot(temps, mesures, "o", color="black", mfc="white", ms=4.8,
                 label="Mesures simulées")
    axes[0].set_ylim(*limites_lineaires(np.r_[modele, mesures]))
    axes[0].set_yticks([1, 2, 3, 4, 5])
    axes[0].set_ylabel(r"Tension $U$ (V)")
    axes[0].legend(loc="upper right", frameon=True, edgecolor="0.80", framealpha=1,
                   borderpad=.3, labelspacing=.25)
    axes[1].axhspan(-.15, .15, color="0.88", zorder=0)
    axes[1].axhline(0, color="0.35", lw=.9)
    axes[1].plot(temps[~hors], ecarts[~hors], "o", color="black", mfc="white", ms=4.7)
    axes[1].plot(temps[hors], ecarts[hors], "s", color="black", ms=4.7,
                 label="Hors tolérance")
    axes[1].set_ylim(*limites_lineaires(np.r_[ecarts, -.15, .15], marge=.15))
    axes[1].set_yticks([0, .2])
    axes[1].yaxis.set_major_formatter(graduation(1))
    axes[1].legend(loc="upper right", frameon=True, edgecolor="0.80", framealpha=1,
                   borderpad=.25, borderaxespad=.30, handlelength=1, handletextpad=.4)
    axes[1].set_xlabel(r"Temps $t$ (s)")
    axes[1].set_ylabel("Écart (V)")
    for axe in axes:
        axe.set_xlim(-.006, .126)
        axe.set_xticks(np.arange(0, .121, .02))
        axe.xaxis.set_major_formatter(graduation(2))
        grille(axe)
    enregistrer(fig, nom)


def vibration():
    nom = "ch1_solution_vibration_diagnostic"
    t = np.linspace(0, 5, 501)
    modele = 8 * np.exp(-.35 * t) * np.cos(2 * np.pi * 1.8 * t)
    rng = np.random.default_rng(2026)
    mesures = modele + rng.normal(0, .25, size=t.shape)
    ecarts = mesures - modele
    fig, axes, _ = initialiser(nom, nrows=2, height_ratios=[2, 1])
    fig.subplots_adjust(left=.18, right=.98, bottom=.145, top=.975, hspace=.16)
    axes[0].plot(t, modele, "k-", lw=1.4, zorder=3, label="Modèle")
    axes[0].plot(t, mesures, "o", color="0.42", ms=2.8, mew=0, label="Mesures")
    axes[0].set_ylim(*limites_lineaires(np.r_[modele, mesures]))
    axes[0].set_yticks(np.arange(-8, 9, 2))
    axes[0].tick_params(labelbottom=False)
    axes[0].set_ylabel(r"Déplacement $u$ (mm)")
    axes[0].legend(loc="upper right", frameon=False, borderpad=.25, labelspacing=.25,
                   markerscale=2.3)
    axes[1].axhspan(-.75, .75, color="0.88", zorder=0)
    axes[1].axhline(0, color="0.35", lw=.9)
    hors = np.abs(ecarts) > .75
    axes[1].plot(t[~hors], ecarts[~hors], "o", color="black", ms=2.4, mew=0)
    axes[1].plot(t[hors], ecarts[hors], "s", color="black", ms=5.5, mew=0)
    axes[1].set_ylim(-1.05, 1.05)
    axes[1].set_yticks([-1, -.5, 0, .5, 1])
    axes[1].yaxis.set_major_formatter(graduation(1))
    axes[1].set_xlabel(r"Temps $t$ (s)")
    axes[1].set_ylabel("Écart (mm)")
    for axe in axes:
        axe.set_xlim(-.25, 5.25)
        axe.set_xticks(np.arange(6))
        grille(axe)
    enregistrer(fig, nom)


if __name__ == "__main__":
    decharge()
    vibration()
