# Chapitre 1 – Script 1.17 – Solution 1.8

import numpy as np

A = 8.0       # mm
alpha = 0.35  # s^-1
f = 1.8       # Hz

t = np.linspace(0.0, 5.0, 501)  # s
u_modele = A * np.exp(-alpha * t) * np.cos(2 * np.pi * f * t)

rng = np.random.default_rng(seed=2026)
u_mesure = u_modele + rng.normal(0.0, 0.25, size=t.shape)  # mm

ecarts = u_mesure - u_modele
eqm = np.mean(ecarts**2)
reqm = np.sqrt(eqm)
indice_max = int(np.argmax(np.abs(ecarts)))
hors_tolerance = np.abs(ecarts) > 0.75

print(f"EQM = {eqm:.4f} mm^2")
print(f"REQM = {reqm:.3f} mm")
print(f"Écart maximal = {abs(ecarts[indice_max]):.3f} mm")
print(f"Instant critique = {t[indice_max]:.2f} s")
print(f"Dépassements = {np.count_nonzero(hors_tolerance)}")

import matplotlib.pyplot as plt

figure, axes = plt.subplots(2, 1, sharex=True)
axes[0].plot(t, u_modele, color="black", label="Modèle", zorder=3)
axes[0].plot(t, u_mesure, "o", color="0.42", label="Mesures",
             markersize=2.8, markeredgewidth=0)
axes[0].set_ylabel(r"Déplacement $u$ (mm)")
axes[0].legend(loc="upper right", markerscale=2.3, frameon=False)

axes[1].axhspan(-0.75, 0.75, color="0.88")
axes[1].axhline(0, color="0.35", linewidth=0.9)
axes[1].plot(t[~hors_tolerance], ecarts[~hors_tolerance], "o",
             color="black", markersize=2.4, markeredgewidth=0)
axes[1].plot(t[hors_tolerance], ecarts[hors_tolerance], "s",
             color="black", markersize=5.5, markeredgewidth=0)
axes[1].set_xlabel(r"Temps $t$ (s)")
axes[1].set_ylabel("Écart (mm)")

figure.tight_layout()
plt.show()
