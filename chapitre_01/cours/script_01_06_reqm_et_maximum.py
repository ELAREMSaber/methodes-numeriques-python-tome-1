# Chapitre 1 – Script 1.6

import numpy as np

ecarts = np.array([0.2, -0.4, 1.0])  # degC
eqm = np.mean(ecarts**2)
reqm = np.sqrt(eqm)
indice_critique = int(np.argmax(np.abs(ecarts)))
ecart_max = np.abs(ecarts[indice_critique])

print(f"EQM = {eqm:.3f} (°C)^2")
print(f"REQM = {reqm:.3f} °C")
print(f"Écart maximal = {ecart_max:.3f} °C")
print(f"Indice Python = {indice_critique}")
