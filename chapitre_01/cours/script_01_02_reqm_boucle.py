# Chapitre 1 – Script 1.2

import math

ecarts = [0.2, -0.4, 1.0]  # degC ; liste non vide

# Accumuler les carrés des écarts.
somme_carres = 0.0
for ecart in ecarts:
    somme_carres = somme_carres + ecart**2

# Former la moyenne, puis sa racine carrée.
eqm = somme_carres / len(ecarts)
reqm = math.sqrt(eqm)
print(f"REQM = {reqm:.3f} °C")  # Affiche : REQM = 0.632 °C
