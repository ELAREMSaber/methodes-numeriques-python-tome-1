# Chapitre 3 – Figure 3.2

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

DESTINATION = Path(__file__).resolve().parents[2] / "Figures"
LARGEUR_COMPOSEE_PT = 252.0
DIMENSIONS_PT = {
    "ch3_newton_tangente": (388.8, 226.8),
}




def enregistrer(fig, nom):
    DESTINATION.mkdir(parents=True, exist_ok=True)
    fig.savefig(DESTINATION / f"{nom}.pdf", bbox_inches=None, metadata={
        "Title": nom.replace("_", " "),
        "Author": "Saber EL AREM",
        "Subject": "Méthodes numériques avec Python",
        "Creator": "Matplotlib", "CreationDate": None, "ModDate": None,
    })
    plt.close(fig)


def newton():
    nom = "ch3_newton_tangente"
    largeur, hauteur = DIMENSIONS_PT[nom]
    corps = 8.8 * largeur / LARGEUR_COMPOSEE_PT
    plt.rcParams.update({"font.family": "DejaVu Serif", "font.size": corps,
                         "mathtext.fontset": "stix", "pdf.fonttype": 42,
                         "savefig.bbox": None})
    fig = plt.figure(figsize=(largeur / 72, hauteur / 72))
    axe = fig.add_axes([.07, .05, .90, .91])
    axe.set(xlim=(-.1, 1.25), ylim=(-1.7, 3.25))
    axe.axis("off")
    x = np.linspace(0, 1.12, 301)
    axe.plot(x, 3*x*x - 1, color="black", lw=2.1)
    xt = np.linspace(.46, 1.12, 2)
    axe.plot(xt, 6*xt - 4, color="0.30", lw=1.8, ls="--")
    axe.plot([1, 1], [0, 2], color="0.5", lw=1.2, ls=":")
    fleche = {"arrowstyle": "-|>", "lw": 1.2, "color": "0.15", "mutation_scale": 9}
    axe.annotate("", (1.205, 0), (0, 0), arrowprops=fleche)
    axe.annotate("", (0, 3.02), (0, -1.2), arrowprops=fleche)
    axe.text(1.22, 0, r"$x$", va="center")
    axe.text(0, 3.05, r"$y$", ha="center", va="bottom")
    for y in [0, 1, 2]:
        axe.plot([-.011, .011], [y, y], color="0.15", lw=1.2)
        axe.text(-.032, y, str(y), ha="right", va="center")
    axe.plot([1, 2/3], [2, 0], linestyle="none", marker="o", color="black", ms=4.8, mew=1.2)
    axe.plot(2/3, 0, "s", color="black", mfc="white", ms=5.2, mew=1.2)
    racine = 1 / np.sqrt(3)
    axe.plot(racine, 0, "*", color="black", ms=8.5, mew=1.2)
    axe.text(.985, 2.34, r"$A_j=(1,2)$", ha="right", va="bottom")
    axe.text(1, -.16, r"$x_j=1$", ha="center", va="top")
    axe.text(.782, -.16, r"$x_{j+1}=2/3$", ha="center", va="top")
    axe.annotate(r"$x^\star$", (racine, 0), xytext=(.45, .29),
                  ha="center", va="bottom",
                  arrowprops={"arrowstyle": "->", "color": "0.25", "lw": 1.2})
    axe.annotate("", (2/3, -.91), (1, -.91),
                  arrowprops={"arrowstyle": "-|>", "color": "black", "lw": 1.25})
    axe.text(.835, -1.15, r"$s_j=-f(x_j)/f'(x_j)=-1/3$",
              ha="center", va="top")
    for y, style, couleur, texte in [
        (2.78, "-", "black", r"Courbe $f(x)=3x^2-1$"),
        (2.32, "--", "0.30", r"Tangente $t_j(x)=6x-4$"),
    ]:
        axe.plot([.025, .105], [y, y], color=couleur, lw=1.8, ls=style)
        axe.text(.125, y, texte, va="center")
    enregistrer(fig, nom)


if __name__ == "__main__":
    newton()
