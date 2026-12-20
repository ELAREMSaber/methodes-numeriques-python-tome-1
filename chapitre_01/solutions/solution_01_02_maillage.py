# Chapitre 1 – Solution 1.2

import numpy as np

# 101 points déterminent 100 intervalles.
position = np.linspace(0.0, 0.50, 101)

pas_tableau = position[1] - position[0]
pas_intervalle = (position[-1] - position[0]) / (position.size - 1)

# Convertir le pas de mètres en millimètres pour l'affichage.
print(f"shape = {position.shape}")
print(f"size  = {position.size}")
print(f"pas du tableau = {1e3 * pas_tableau:.3f} mm")
print(f"pas par l'intervalle = {1e3 * pas_intervalle:.3f} mm")
