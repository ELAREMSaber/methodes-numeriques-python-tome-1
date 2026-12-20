# Chapitre 3 – Figure 3.1

from fractions import Fraction
from pathlib import Path

import matplotlib as mpl
from matplotlib.figure import Figure


def f(x):
    return x * x - 25


def etapes(illinois):
    """Les deux premières cordes conservent la borne droite b = 10."""
    a, b = Fraction(0), Fraction(10)
    for j in range(1, 4):
        wa = f(a)
        wb = f(b) / 2 if illinois and j == 3 else f(b)
        c = (a * wb - b * wa) / (wb - wa)
        yield a, wa, b, wb, c
        if j < 3:
            assert f(c) < 0 < f(b)
            a = c


def panneau(illinois, dossier, couleur=False):
    teintes = ("#2878a0", "#bd6519", "#725895") if couleur else ("black",) * 3
    segments = list(etapes(illinois))
    c1, c2, c3 = (s[-1] for s in segments)
    assert (c1, c2) == (Fraction(5, 2), 4)
    if illinois:
        assert c3 == Fraction(160, 31) and f(c3) > 0
        titre = "Méthode d\u2019Illinois"
        nom = "illinois_x2_moins_25.pdf"
    else:
        assert c3 == Fraction(65, 14) and f(c3) < 0
        titre = "Méthode de la fausse position"
        nom = "fausse_position_x2_moins_25.pdf"

    fig = Figure(figsize=(6.7, 2.8))
    ax = fig.add_axes([0.114, 0.166, 0.855, 0.724])
    ax.set_xlim(-0.25, 10.37)
    ax.set_ylim(-39, 82)
    ax.set_xticks([0, 5, 10])
    ax.set_yticks([-25, 0, 37.5, 75], ["−25", "0", "37,5", "75"])
    ax.tick_params(width=1.05, length=3.0, pad=2)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_ylabel("Ordonnée", labelpad=4)
    ax.set_xlabel("$x$ (sans dimension)", labelpad=2)
    ax.set_title(titre, fontsize=11.6, pad=6)
    ax.axhline(0, color="black", linewidth=1.0)

    x = [j / 100 for j in range(1001)]
    ax.plot(x, [f(t) for t in x], color="black", linewidth=1.9,
            label="$f(x)$ = $x$² − 25")
    styles = [(7, 3.5), (8, 2.5, 1.5, 2.5), (1.3, 2.2)]
    for j, ((a, wa, b, wb, c), motif) in enumerate(zip(segments, styles), 1):
        texte = "Droite 3" if illinois and j == 3 else f"Corde {j}"
        ax.plot([float(a), float(b)], [float(wa), float(wb)], color=teintes[j-1],
                linewidth=1.35, linestyle=(0, motif), label=texte)
    ax.legend(loc="upper left", frameon=False, ncol=2, fontsize=9.9,
              handlelength=3.0, handletextpad=0.55, columnspacing=1.35,
              labelspacing=0.4, borderaxespad=0.1)
    ax.plot([0, 10], [-25, 75], "ko", markersize=4.2)
    for c, teinte in zip((c1, c2, c3), teintes):
        ax.plot(float(c), 0, "o", color=teinte, markersize=5.8,
                markeredgecolor="white", markeredgewidth=1.0, zorder=5)
    ax.annotate("$c$₁ = 2,5", (float(c1), 0), (1.7, 14), ha="center",
                arrowprops=dict(arrowstyle="-", lw=1.0))
    ax.annotate("$c$₂ = 4", (float(c2), 0), (3.4, 25), ha="center",
                arrowprops=dict(arrowstyle="-", lw=1.0))
    signe = ">" if illinois else "<"
    position = (5.68, -17) if illinois else (4.1, -22)
    ax.annotate(f"$c$₃ = {c3} {signe} 5", (float(c3), 0), position,
                arrowprops=dict(arrowstyle="-", lw=1.0))
    if illinois:
        ax.plot(10, 37.5, "s", color=teintes[2], markersize=6.5, markerfacecolor="white",
                markeredgewidth=1.2)
        ax.annotate("Ordonnée 37,5", (10, 37.5), (9.86, 11),
                    ha="right", arrowprops=dict(arrowstyle="-", lw=1, shrinkB=4))
        ax.plot([float(c2), float(c3)], [-30, -30], "k|-",
                linewidth=2.2, markersize=7, markeredgewidth=1.2)
        ax.text(5.5, -30, "Nouvel encadrement [4\u2009;\u2009$c$₃]", va="center")
    else:
        ax.annotate("Borne droite conservée", (10, 75), (5.7, 73),
                    arrowprops=dict(arrowstyle="-", lw=1.0))
    fig.savefig(dossier / nom, metadata={"CreationDate": None})


if __name__ == "__main__":
    sortie = Path(__file__).resolve().parents[2] / "Figures"
    sortie.mkdir(exist_ok=True)
    mpl.rcdefaults()
    with mpl.rc_context({"pdf.fonttype": 42, "font.size": 10.2,
                         "axes.linewidth": 1.05, "lines.scale_dashes": False}):
        for variante in (False, True):
            panneau(variante, sortie)
            dossier = sortie / "Couleur"
            dossier.mkdir(exist_ok=True)
            panneau(variante, dossier, couleur=True)
