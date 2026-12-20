# Chapitre 8 – Quatre projets de synthèse

from pathlib import Path
import contextlib
import io
import runpy
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

racine = Path(__file__).resolve().parent
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 15, "pdf.fonttype": 42,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.linewidth": 1.6, "lines.linewidth": 1.8, "lines.markeredgewidth": 1.5,
    "xtick.major.width": 1.6, "ytick.major.width": 1.6,
    "xtick.minor.width": 1.1, "ytick.minor.width": 1.1,
    "grid.color": ".81", "grid.linewidth": .8,
    "legend.framealpha": 1, "legend.fancybox": False, "legend.fontsize": 14,
    "legend.edgecolor": ".45", "legend.borderpad": .35,
    "legend.handlelength": 1.8, "legend.handletextpad": .5,
    "legend.columnspacing": 1.2, "legend.labelspacing": .35,
})

# Largeur et hauteur du PDF en points, puis facteur de réduction par pdfLaTeX.
formats = {
    "validation_poutre": (613.147371473, 267.59952, 0.58580),
    "reseau": (613.19952, 339.59952, 0.57954),
    "bilan_capture": (613.19952, 267.59952, 0.58577),
    "projet_tome1_convergence_rk4": (483.59952, 281.99952, 0.52150),
    "projet_tome1_flux": (483.59952, 281.9982582448, 0.52150),
    "projet_tome1_residus": (483.5992115238, 281.99952, 0.52150),
    "projet_tome1_stabilite_euler": (483.5979503177, 382.79952, 0.52150),
    "projet_tome1_stationnaire": (483.59952, 281.99710193, 0.52150),
    "projet_tome1_transitoire": (512.3576954889, 253.19952, 0.49223),
}


def charger(nom):
    with contextlib.redirect_stdout(io.StringIO()):
        return runpy.run_path(str(racine / nom / "solution.py"))


def preparer_traits(fig, echelle):
    """Ajuster les traits fins à 0,76 point au format imprimé."""
    minimum = round(0.76 / echelle, 6)
    for axe in fig.axes:
        axe.tick_params(which="minor", width=minimum)
        for ligne in axe.get_xgridlines() + axe.get_ygridlines():
            ligne.set_linewidth(minimum)
        legende = axe.get_legend()
        if legende is not None:
            legende.get_frame().set_linewidth(minimum)
    for ligne in fig.findobj(matplotlib.lines.Line2D):
        if 0 < ligne.get_markeredgewidth() < minimum:
            ligne.set_markeredgewidth(minimum)


def enregistrer(fig, projet, nom):
    dossier = racine / projet / "figures"
    dossier.mkdir(exist_ok=True)
    temporaire = dossier / f"{nom}.tmp.pdf"
    largeur, hauteur, echelle = formats[nom]
    preparer_traits(fig, echelle)
    fig.set_size_inches(largeur / 72, hauteur / 72)
    fig.get_layout_engine().set(w_pad=.075, h_pad=.075)
    fig.savefig(temporaire, metadata={"CreationDate": None})
    if temporaire.stat().st_size < 500:
        raise RuntimeError(f"PDF incomplet : {temporaire}")
    temporaire.replace(dossier / f"{nom}.pdf")
    # Les PNG facilitent une inspection indépendante des mêmes tracés.
    fig.savefig(dossier / f"{nom}.png", dpi=400)
    plt.close(fig)


def cadre(ax, x, y):
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    for axe in (ax.xaxis, ax.yaxis):
        if axe.get_scale() == "linear":
            axe.set_major_formatter(matplotlib.ticker.FuncFormatter(
                lambda v, _: f"{v:g}".replace(".", ",").replace("-", "−")))
    ax.set_axisbelow(True)
    ax.grid()


# P1 : les six figures conservent les données et les contrôles du projet.
s = charger("thermique")
x = np.linspace(0, .50, 301)
fig, ax = plt.subplots(figsize=(6.6, 3.8), layout="constrained")
ax.plot(x, s["profil"](x), "k-", lw=1.6, label="Profil calibré")
ax.plot(s["x_cal"], s["T_cal"], "ko", mfc="white", label="Calibration")
ax.plot(s["x_id"], s["T_id"], "kd", mfc="white", ms=7, label="Identification")
ax.plot(s["x_ctrl"], s["T_ctrl"], "ks", ms=6, label="Contrôle réservé")
cadre(ax, "Position x (m)", "Température (°C)")
ax.legend()
enregistrer(fig, "thermique", "projet_tome1_stationnaire")

fig, ax = plt.subplots(figsize=(6.6, 3.8), layout="constrained")
ax.axhspan(-.2, .2, facecolor=".82", edgecolor="none",
           label="Seuil ponctuel ±0,20 K")
ax.axhline(0, color=".35", lw=1.6)
ax.plot(s["x_cal"], s["r_cal"], "ko", mfc="white", label="Calibration")
ax.plot(s["x_id"], s["e_id"], "kd", mfc="white", ms=7, label="Identification")
ax.plot(s["x_ctrl"], s["e_ctrl"], "ks", label="Contrôle réservé")
ax.set_ylim(-.27, .39)
cadre(ax, "Position x (m)", "Écart mesure − modèle (K)")
ax.set_axisbelow("line")
ax.grid(color=".68", lw=.65)
for seuil in (-.2, .2):
    ax.axhline(seuil, color=".25", ls="--", lw=1.6)
ax.legend(ncol=2, loc="upper center")
enregistrer(fig, "thermique", "projet_tome1_residus")

fig, ax = plt.subplots(figsize=(6.6, 3.8), layout="constrained")
xx = np.linspace(.10, .36, 200)
qexact = 15*(s["Tsrc"]-s["Tamb"])/s["ell"]*np.exp(-xx/s["ell"])
ax.plot(xx, qexact, "k-", lw=1.7, label="Dérivée analytique")
ax.plot(s["x_int"], s["q_mod"], "k:s", mfc="white", ms=12,
        label="Modèle échantillonné")
ax.plot(s["x_int"], s["q_mes"], "ko", ms=3.2,
        label="Mesures")
cadre(ax, "Position x (m)", "Densité de flux (W/m²)")
ax.legend()
enregistrer(fig, "thermique", "projet_tome1_flux")

tt = np.linspace(0, 400, 501)
T = s["Tamb"] + s["sol"].sol(tt)
fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.4), layout="constrained")
for j, ax in enumerate(axes):
    ax.plot(tt, T[j], "k-" if j == 0 else "k--", lw=1.6)
    ax.axhline([s["T1_inf"], s["T2_inf"]][j], color=".35", ls=":")
    cadre(ax, "Temps (s)", "Température T₁ (°C)" if j == 0 else "Température T₂ (°C)")
axes[1].axhline(30, color=".25", ls="-.")
axes[1].plot(s["t_passage"], 30, "ko", mfc="white")
date_annotee = f"{s['t_passage']:.3f} s".replace(".", ",")
axes[1].annotate(date_annotee, (s["t_passage"], 30), xytext=(125, 26.5),
                 arrowprops={"arrowstyle": "->", "color": "k", "lw": 1.6, "shrinkB": 4})
enregistrer(fig, "thermique", "projet_tome1_transitoire")

pas = 500 / np.array([25, 50, 100, 200])
erreur = np.array([np.linalg.norm(s["rk4"](n)-s["reference"](500.))
                   for n in [25, 50, 100, 200]])
fig, ax = plt.subplots(figsize=(6.6, 3.8), layout="constrained")
ax.loglog(pas, erreur, "ko", mfc="white", ms=7, zorder=3, label="Erreur RK4")
ax.loglog(pas, erreur[-1]*(pas/pas[-1])**4, "k--", label="Pente 4")
cadre(ax, "Pas h (s)", "Erreur finale (K)")
ax.set_xticks([2.5, 5.0, 10.0, 20.0])
ax.set_xticklabels(["2,5", "5", "10", "20"])
ax.xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
ax.legend()
enregistrer(fig, "thermique", "projet_tome1_convergence_rk4")

fig, axes = plt.subplots(2, 1, figsize=(6.6, 5.2), layout="constrained")
for ax in axes:
    tt = np.linspace(0., 480., 401)
    ax.plot(tt, s["reference"](tt)[1], color=".44", lw=2.4, label="Référence")
for h, style, ax in [(20, "ko-", axes[0]), (40, "ks--", axes[0]),
                     (60, "ko-", axes[1]), (80, "ks--", axes[1])]:
    times = np.arange(round(480/h)+1)*h
    y = np.zeros(2)
    states = [y.copy()]
    for t in times[:-1]:
        y += h*np.asarray(s["rhs"](t, y))
        states.append(y.copy())
    ax.plot(times, np.array(states)[:, 1], style, mfc="white", ms=4.2,
            label=f"h = {h} s")
for ax in axes:
    cadre(ax, "Temps (s)", "Excès Θ₂ (K)")
    ax.legend(ncol=3, loc="upper left")
axes[0].set_ylim(-4.4, 10.0)
axes[0].legend(ncol=3, loc="lower center")
axes[0].set_title("Pas stables")
axes[1].set_title("Pas instables")
enregistrer(fig, "thermique", "projet_tome1_stabilite_euler")

# P2 : le débit massique et les deux fractions cumulées répondent à la décision.
plt.rcParams.update({"font.size": 14})
s = charger("riviere")
tt = np.linspace(0., 6., 701)
Q = np.interp(tt, s["t"], s["debit"])
C = np.interp(tt, s["t"], s["concentration"])
bilans = np.array([s["bilan"](t) for t in tt])
fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.6), layout="constrained")
axes[0].plot(tt, 3.6*Q*C, "k-", lw=1.6)
axes[0].plot(s["t"], 3.6*s["debit"]*s["concentration"], "ko", mfc="white", ms=4)
cadre(axes[0], "Temps (h)", "Débit massique (kg/h)")
axes[1].plot(tt, bilans[:, 0]/s["masse_totale"], "k-", lw=1.8, label="Masse")
axes[1].plot(tt, bilans[:, 1]/s["volume_total"], "k--", label="Volume")
axes[1].axvline(s["temps_capture"], color=".4", ls=":")
axes[1].axhline(.8, color=".4", ls=":")
axes[1].plot(s["temps_capture"], .8, "ko")
axes[1].plot(s["temps_capture"], s["volume_capture"]/s["volume_total"],
             "ks", mfc="white")
axes[1].set_ylim(0, 1.04)
cadre(axes[1], "Temps (h)", "Fraction cumulée")
axes[1].legend(loc="lower right")
enregistrer(fig, "riviere", "bilan_capture")

# P3 : les flèches indiquent les orientations, les valeurs sont celles de pointe.
s = charger("reseau_eau")
positions = np.array([[0., 0.], [1.6, 1.], [1.6, -1.], [3.2, 0.]])
fig, ax = plt.subplots(figsize=(8.4, 4.6), layout="constrained")
for a, b, q in zip(s["amont"], s["aval"], s["q"]):
    A, B = positions[a], positions[b]
    vec = B-A
    unit = vec/np.linalg.norm(vec)
    ax.annotate("", B-.12*unit, A+.12*unit,
                arrowprops={"arrowstyle": "->", "lw": 1.5, "color": "k"})
    milieu = (A+B)/2
    decalage = np.array([-unit[1], unit[0]])*.13
    if a == 1 and b == 2:
        decalage = np.array([.31, 0.])
    label = f"{1000*q:.3f} L/s".replace(".", ",")
    ax.text(*(milieu+decalage), label, ha="center", va="center", fontsize=13,
            bbox={"fc": "white", "ec": "none", "pad": 1})
for i, pos in enumerate(positions):
    ax.scatter(*pos, s=440, c="white", edgecolors="k", linewidths=1.5, zorder=3)
    ax.text(*pos, str(i), ha="center", va="center", zorder=4, fontsize=13)
ax.text(-.12, .48, "Réservoir\nH₀ = 35 m", ha="center", fontsize=13)
for i, where in [(1, (1.6, 1.36)), (2, (1.6, -1.46)), (3, (3.05, .92))]:
    pression = s["H"][i]-s["altitude"][i-1]
    label = f"Atelier {i}\nHauteur de pression : {pression:.3f} m".replace(".", ",")
    ax.text(*where, label, ha="center", va="center", fontsize=13)
ax.set_xlim(-.55, 3.94)
ax.set_ylim(-1.72, 1.68)
ax.axis("off")
enregistrer(fig, "reseau_eau", "reseau")

# P4 : essai réservé et erreur discrète, avec paramètres identiques.
s = charger("poutre")
xx = np.linspace(0., 1., 301)
fig, axes = plt.subplots(1, 2, figsize=(8.4, 3.6), layout="constrained")
axes[0].plot(xx, 1000*s["fleche_exacte"](xx, 60., s["E"]), "k-", label="Profil identifié")
axes[0].errorbar(s["x_mesure"], s["donnees"][:, 3], yerr=.012,
                 fmt="ko", ms=1.8, mew=1.15, elinewidth=1.3, capsize=4.2,
                 label="Essai réservé")
cadre(axes[0], "Position (m)", "Flèche (mm)")
axes[0].legend(fontsize=13)
hh = 1/np.array([10, 20, 40, 80])
axes[1].loglog(hh, .8*hh**2, "k--", label="0,8 (h/L)²")
axes[1].loglog(hh, s["erreurs"], "ko", mfc="white", ms=6, label="Erreur calculée")
axes[1].set_xticks(hh)
axes[1].set_xticklabels(["0,10", "0,05", "0,025", "0,0125"])
axes[1].xaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
cadre(axes[1], "Pas spatial h (m)", "Erreur relative")
axes[1].legend(fontsize=13)
enregistrer(fig, "poutre", "validation_poutre")
print("Neuf figures PDF et leurs aperçus PNG ont été régénérés.")
