# Chapitre 1 – Script 1.13 – Solution 1.6

import numpy as np

mesures = np.array([
    [10.2, 11.4, 12.7, 13.5],
    [10.1, 11.6, 12.5, 13.7],
    [10.3, 11.5, 12.6, 13.6]
])

decalage_capteur = np.array([0.2, -0.1, 0.0, 0.3])
decalage_essai = np.array([[0.1], [-0.2], [0.0]])

mesures_corrigees = (mesures - decalage_capteur - decalage_essai)

print(f"mesures : {mesures.shape}")
print(f"capteurs : {decalage_capteur.shape}")
print(f"essais : {decalage_essai.shape}")
print(f"résultat : {mesures_corrigees.shape}")
print(f"ligne 2 : {mesures_corrigees[1]}")
