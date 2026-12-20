# Chapitre 6 – Figure 6.4

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.signal import savgol_filter


# Épaisseur minimale de 0,76 point après mise à l'échelle par pdfLaTeX.
TRAIT_MIN = round(0.76 / 0.52150, 6)
plt.rcParams.update({
    "axes.linewidth": TRAIT_MIN,
    "grid.linewidth": TRAIT_MIN,
    "xtick.major.width": TRAIT_MIN,
    "ytick.major.width": TRAIT_MIN,
    "ytick.minor.width": TRAIT_MIN,
    "lines.markeredgewidth": TRAIT_MIN,
    "font.family": "DejaVu Sans",
    "font.size": 14,
    "pdf.fonttype": 42,
    "axes.spines.top": False,
    "axes.spines.right": False,
})

rng = np.random.default_rng(0)
t = np.linspace(0.0, 10.0, 800)
h = t[1] - t[0]
y = np.sin(t) + 0.05 * rng.standard_normal(t.size)
exact = np.cos(t)
windows = np.arange(7, 242, 2)

fig, ax = plt.subplots(figsize=(6.6, 4.1), layout="constrained")
for degree, style, marker in [(3, "k-", "o"), (4, "k--", "s")]:
    errors = []
    for window in windows:
        dy = savgol_filter(y, window, degree, deriv=1, delta=h, mode="interp")
        errors.append(np.sqrt(np.mean((dy - exact)**2)))
    ax.semilogy(windows, errors, style, label=f"Degré {degree}")
    i = np.argmin(errors)
    ax.plot(windows[i], errors[i], marker, color="black", mfc="white")
    print(f"degré {degree} : fenêtre = {windows[i]}, REQM = {errors[i]:.4f}")

ax.set_xlabel("Nombre de points de la fenêtre")
ax.set_ylabel("REQM de la dérivée")
ax.set_xlim(0, 250)
ax.grid(True, which="both", alpha=0.2)
ax.legend().get_frame().set_linewidth(TRAIT_MIN)

destination = Path(__file__).resolve().parents[2] / "Figures"
destination.mkdir(exist_ok=True)
fig.savefig(destination / "ch6_solution_savgol_fenetre.pdf", bbox_inches="tight")
fig.savefig(destination / "ch6_solution_savgol_fenetre.png", dpi=400, bbox_inches="tight")
plt.close(fig)
