# Chapitre 1 – Script 1.14 – Solution 1.7

import numpy as np

temps_ms = np.array([0, 20, 40, 60, 80, 120], dtype=float)
tension_mesuree = np.array([5.02, 3.32, 2.28, 1.78, 0.98, 0.47])  # V

temps = 1e-3 * temps_ms  # s
u0 = 5.0                 # V
tau = 0.050              # s
tolerance = 0.15         # V

if temps.ndim != 1 or temps.size == 0 or temps.shape != tension_mesuree.shape:
    raise ValueError("Deux séries non vides de même forme sont attendues.")
if not np.all(np.isfinite(temps)) or not np.all(np.isfinite(tension_mesuree)):
    raise ValueError("Les données doivent être finies.")
if not np.all(np.diff(temps) > 0):
    raise ValueError("Les instants doivent être strictement croissants.")

tension_modele = u0 * np.exp(-temps / tau)
ecarts = tension_mesuree - tension_modele

reqm = np.sqrt(np.mean(ecarts**2))
indice_max = int(np.argmax(np.abs(ecarts)))
hors_tolerance = np.abs(ecarts) > tolerance

print(f"REQM = {reqm:.3f} V")
print(f"Écart maximal = {abs(ecarts[indice_max]):.3f} V")
print(f"Instant critique = {temps[indice_max]:.3f} s")
print(f"Indices hors tolérance = {np.flatnonzero(hors_tolerance)}")
