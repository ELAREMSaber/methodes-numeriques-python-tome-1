# Chapitre 2 – Figures 2.1 à 2.3

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter, NullLocator

DESTINATION = Path(__file__).resolve().parents[2] / "Figures"
LARGEUR_COMPOSEE_PT = 252.0
DIMENSIONS_PT = {
    "ch2_erreur_U_derivee": (423.0329460937, 261.6376263058),
    "ch2_annulation_phi": (422.5837864258, 263.599875),
    "ch2_budget_thermique": (410.104375, 250.192),
}


# Largeurs minimales des traits dans les fichiers vectoriels, en points.
# Après réduction dans le livre, elles correspondent à 0,76 point.
TRAIT_MIN_PT = {
    "ch2_budget_thermique": 1.235893,
    "ch2_erreur_U_derivee": 1.274826,
    "ch2_annulation_phi": 1.273458,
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


def derivee():
    nom = "ch2_erreur_U_derivee"
    h = np.logspace(-16, -1, 401)
    erreur = np.abs((np.sin(1 + h) - np.sin(1.0)) / h - np.cos(1.0))
    i = np.argmin(erreur)
    fig, axe, _ = initialiser(nom)
    fig.subplots_adjust(left=.19, right=.98, bottom=.19, top=.97)
    axe.loglog(h, erreur, color="black", lw=1.35)
    axe.plot(h[i], erreur[i], "o", color="black", mfc="white", ms=5,
             label="Minimum sur la grille")
    axe.set_xticks(10.0 ** np.arange(-15, 0, 2))
    axe.set_yticks(10.0 ** np.arange(-8, 1, 2))
    axe.xaxis.set_minor_locator(NullLocator())
    axe.yaxis.set_minor_locator(NullLocator())
    axe.set_xlabel(r"Pas $h$")
    axe.set_ylabel(r"Écart $|D_h^+f(1)-c_{\mathrm{ref}}|$")
    axe.legend(loc="upper right", framealpha=1, edgecolor="0.80", borderpad=.35,
               handlelength=1, handletextpad=.4)
    grille(axe)
    enregistrer(fig, nom)


def annulation():
    nom = "ch2_annulation_phi"
    # Grille du graphique original : 400 points entre 10^-10 et 10^-1.
    x = np.logspace(-10, -1, 400)
    directe = np.abs((1 - np.cos(x)) / x**2 - .5)
    stable = np.abs(.5 * (np.sin(x / 2) / (x / 2))**2 - .5)
    reference = x**2 / 24
    fig, axe, _ = initialiser(nom)
    fig.subplots_adjust(left=.19, right=.98, bottom=.19, top=.97)
    for y, style, label in [(directe, "-", "Forme directe"),
                             (stable, "--", "Quotient avant carré"),
                             (reference, ":", r"$x^2/24$")]:
        masque = y > 0
        marqueurs = dict(marker="o", mfc="white", ms=5, mew=1.1,
                         markevery=(13, 32), zorder=3) if y is stable else {}
        axe.loglog(x[masque], y[masque], color="black", ls=style, lw=1.35,
                   label=label, **marqueurs)
    axe.set_xticks(10.0 ** np.arange(-9, 0, 2))
    axe.set_yticks(10.0 ** np.arange(-20, -1, 3))
    axe.xaxis.set_minor_locator(NullLocator())
    axe.yaxis.set_minor_locator(NullLocator())
    axe.set_xlabel(r"$x$")
    axe.set_ylabel(r"Écart à la limite $|\phi(x)-1/2|$")
    axe.legend(loc="lower right", framealpha=1, edgecolor="0.80", borderpad=.35,
               labelspacing=.25)
    grille(axe)
    enregistrer(fig, nom)


def budget():
    nom = "ch2_budget_thermique"
    x, ell, amb, src = .30, .160, 22., 78.
    a = np.exp(-x / ell)
    contributions = np.array([(1 - a) * .2, a * .3,
                              (src - amb) * a * x / ell**2 * .005])
    fig, axe, _ = initialiser(nom)
    fig.subplots_adjust(left=.19, right=.98, bottom=.15, top=.97)
    axe.bar(np.arange(3), contributions, width=.8, color="0.65", edgecolor="black",
            linewidth=.8)
    axe.set_xticks(np.arange(3), [r"$T_{\mathrm{amb}}$", r"$T_{\mathrm{src}}$", r"$\ell$"])
    axe.set_ylim(0, contributions.max() * 1.18)
    axe.set_yticks(np.arange(0, .51, .1))
    axe.yaxis.set_major_formatter(graduation(1))
    axe.set_ylabel("Contribution au majorant\nlinéarisé (°C)", labelpad=7)
    for i, valeur in enumerate(contributions):
        axe.annotate(f"{valeur:.3f}".replace(".", ","), (i, valeur), xytext=(0, 5),
                      textcoords="offset points", ha="center", va="bottom")
    enregistrer(fig, nom)


if __name__ == "__main__":
    derivee()
    annulation()
    budget()
