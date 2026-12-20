# Chapitre 1 – Script 1.1

import math

def temperature_modele(x, t_amb, t_src, ell):
    return t_amb + (t_src - t_amb) * math.exp(-x / ell)

# Données et paramètres.
x = 0.30          # m
t_amb = 22.0      # degC
t_src = 78.0      # degC
ell = 0.16        # m

# Calcul et sortie.
temperature = temperature_modele(x, t_amb, t_src, ell)
print(f"T({x:.2f} m) = {temperature:.3f} °C")  # Affiche : T(0.30 m) = 30.588 °C
