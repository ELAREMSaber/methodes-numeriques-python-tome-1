# Chapitre 7 – Figures 7.21 et 7.22

from pathlib import Path
from tempfile import NamedTemporaryFile

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator
import numpy as np

from ch7_algorithmes import euler_explicite, rk4


DOSSIER = Path(__file__).resolve().parents[2] / "Figures"
DOSSIER.mkdir(exist_ok=True)
# Pour une épaisseur de 0,76 point après réduction par pdfLaTeX.
TRAIT_MIN = round(0.76 / 0.60916, 6)
plt.rcParams.update({
    "axes.linewidth": TRAIT_MIN, "grid.linewidth": TRAIT_MIN,
    "xtick.major.width": TRAIT_MIN, "ytick.major.width": TRAIT_MIN,
    "xtick.minor.width": TRAIT_MIN, "ytick.minor.width": TRAIT_MIN,
    "lines.markeredgewidth": TRAIT_MIN,
    "font.family": "DejaVu Sans", "font.size": 12.5,
    "axes.labelsize": 12.5, "xtick.labelsize": 12.5, "ytick.labelsize": 12.5,
    "legend.fontsize": 12.5, "legend.handlelength": 1.5,
    "legend.handletextpad": 0.35, "legend.columnspacing": 0.7, "axes.spines.top": False,
    "axes.spines.right": False, "grid.alpha": 0.22,
    "lines.linewidth": TRAIT_MIN, "pdf.fonttype": 42,
    # Les tirets et les intervalles conservent leurs longueurs en points.
    "lines.scale_dashes": False,
    "lines.dashed_pattern": (4.255, 1.84),
    "lines.dotted_pattern": (1.15, 1.8975),
})
virgule = FuncFormatter(lambda valeur, position: f"{valeur:g}".replace(".", ","))


def enregistrer(fig, nom, titre):
    fig.tight_layout(pad=0.7)
    with NamedTemporaryFile(dir=DOSSIER, suffix=".pdf", delete=False) as fichier:
        provisoire = Path(fichier.name)
        try:
            fig.savefig(fichier, format="pdf", metadata={
                "Title": titre, "Author": "Saber EL AREM", "Creator": "Matplotlib",
                "CreationDate": None, "ModDate": None,
            })
        except BaseException:
            provisoire.unlink(missing_ok=True)
            raise
        finally:
            plt.close(fig)
    provisoire.replace(DOSSIER / f"{nom}.pdf")


# Exercice 7.4 : l'horizon est 1, contrairement au cas du cours (0,1).
fig, axes = plt.subplots(2, 1, figsize=(5.75, 4.8))
styles = [(0.005, "-", "^"), (0.020, "--", "s"), (0.025, ":", "o")]
for numero, ax in enumerate(axes):
    t_exact = np.linspace(0.0, 1.0, 2001)
    ax.plot(t_exact, np.exp(-100*t_exact), color="0.55", lw=2,
            label="Solution exacte")
    for h, trait, marqueur in styles:
        t = np.linspace(0.0, 1.0, round(1.0/h)+1)
        y = euler_explicite(lambda t, y, p: -100*y, t, 1.0)
        ax.plot(t, y, linestyle="none" if numero == 1 and h >= 0.02 else trait,
                color="black", marker=marqueur,
                ms=3.1, mfc="white", label=f"Euler, h = {h:g}".replace(".", ","))
    ax.set_ylabel("État y")
    ax.grid(True)
    ax.xaxis.set_major_formatter(virgule)
    ax.xaxis.set_major_locator(MaxNLocator(nbins=5))
axes[0].set_xlim(0.0, 0.1)
axes[0].set_ylim(-4.2, 5.6)
axes[0].set_yticks([-2.5, 0.0, 2.5, 5.0])
axes[0].legend(loc="lower left", bbox_to_anchor=(0, 1.02), frameon=False,
               ncol=2, handlelength=1.3, borderaxespad=0)
axes[0].yaxis.set_major_formatter(virgule)
axes[0].set_title("Début du transitoire", fontsize=12.5, loc="left", pad=56)
axes[1].set_xlim(0.0, 1.0)
axes[1].set_yscale("symlog", linthresh=1e-3, linscale=0.5)
axes[1].set_yticks([-1e7, -1e3, 0, 1e3, 1e7])
axes[1].set_xlabel("Temps t")
axes[1].set_title("Intervalle complet : échelle symétrique logarithmique", fontsize=12.5, loc="left")
enregistrer(fig, "ch7_solution_dissipatif_trajectoires",
            "Exercice 7.4 : trajectoires d'Euler sur y'=-100y")


# Exercice 7.5 : omega=2, T=50 ; séparation des amplitudes et de la phase.
omega, horizon = 2.0, 50.0
fig, axes = plt.subplots(3, 1, figsize=(5.75, 6.9))
styles = [(0.20, "-", "o"), (0.10, "--", "s"), (0.05, ":", "^")]
for h, trait, marqueur in styles:
    t = np.linspace(0.0, horizon, round(horizon/h)+1)
    def champ(t, y, params=None):
        return np.array([y[1], -omega**2*y[0]])
    ye = euler_explicite(champ, t, np.array([1.0, 0.0]))
    yr = rk4(champ, t, np.array([1.0, 0.0]))
    etiquette = f"h = {h:.2f}".replace(".", ",")
    axes[0].plot(t, ye[:, 0], trait, color="black", label=etiquette)
    axes[1].plot(t, yr[:, 0], trait, color="black", marker=marqueur,
                 ms=3.2, mfc="white", markevery=max(1, round(0.4/h)), label=etiquette)
    ee = 0.5*(ye[:, 1]**2 + (omega*ye[:, 0])**2)
    er = 0.5*(yr[:, 1]**2 + (omega*yr[:, 0])**2)
    axes[2].plot(t, ee/ee[0], trait, color="black", label=etiquette)
    axes[2].plot(t, er/er[0], trait, color="0.55")
t_exact = np.linspace(0.0, horizon, 5001)
axes[0].plot(t_exact, np.cos(omega*t_exact), color="0.55", lw=TRAIT_MIN)
axes[1].plot(t_exact, np.cos(omega*t_exact), color="0.55", lw=2, label="Exacte")
axes[0].set_yscale("symlog", linthresh=1.0)
axes[0].set_yticks([-1e8, -1e4, 0, 1e4, 1e8])
axes[0].set_xlim(0.0, horizon)
axes[0].set_ylabel("Déplacement u")
axes[0].set_title("Euler : amplification de l'oscillation", fontsize=12.5,
                  loc="left", pad=28)
axes[0].legend(loc="lower left", bbox_to_anchor=(0, 1.01), ncol=3,
               frameon=False, borderaxespad=0)
axes[1].set_xlim(47.0, horizon)
axes[1].set_yticks([-1.0, 0.0, 1.0])
axes[1].yaxis.set_major_formatter(virgule)
axes[1].set_ylim(-1.18, 1.18)
axes[1].set_ylabel("Déplacement u")
axes[1].set_title("RK4 : détail sur 47 ≤ t ≤ 50", fontsize=12.5,
                  loc="left", pad=28)
axes[1].legend(loc="lower left", bbox_to_anchor=(0, 1.01), ncol=4,
               frameon=False, borderaxespad=0, handlelength=1.2)
axes[2].set_yscale("log")
axes[2].set_yticks([1, 1e4, 1e8, 1e12, 1e16])
axes[2].set_xlim(0.0, horizon)
axes[2].set_ylabel("Énergie normalisée\n" + r"$E_n/E_0$")
axes[2].set_xlabel("Temps t")
axes[2].set_title("Énergie : Euler en noir, RK4 en gris", fontsize=12.5, loc="left")
for ax in axes:
    ax.grid(True)
    ax.xaxis.set_major_formatter(virgule)
    ax.xaxis.set_major_locator(MaxNLocator(nbins=5))
axes[1].set_xticks([47, 47.5, 48, 48.5, 49, 49.5, 50])
enregistrer(fig, "ch7_solution_oscillateur_trajectoires",
            "Exercice 7.5 : déplacement et énergie, omega=2 et T=50")
