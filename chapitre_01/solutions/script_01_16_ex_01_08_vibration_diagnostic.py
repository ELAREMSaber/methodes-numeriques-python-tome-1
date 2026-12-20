# Chapitre 1 – Script 1.16 – Solution 1.8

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
