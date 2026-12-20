# Chapitre 1 – Solution 1.3

import numpy as np

position = np.linspace(0.0, 0.40, 81)  # m

# Convertir mm^2 en m^2 et kN en N.
section_0 = 120e-6  # m^2
longueur = 0.40     # m
force = 18e3        # N

section = section_0 * (1.0 - 0.30 * position / longueur)

# Vérifier la positivité avant la division par la section.
if not np.all(section > 0.0):
    raise ValueError("La section doit rester strictement positive.")

contrainte = force / section        # Pa
contrainte_mpa = contrainte / 1e6   # MPa

# argmax retourne l'indice, pas la valeur maximale.
indice_max = int(np.argmax(contrainte_mpa))

print(f"sigma_max = {contrainte_mpa[indice_max]:.3f} MPa")
print(f"x_max     = {position[indice_max]:.3f} m")
