# Chapitre 1 – Solution 1.4

import numpy as np

temperature = np.array([
    21.8, 22.1, np.nan, 22.4, 37.6,
    22.0, 21.9, 22.3, np.inf, 21.7
])

# Séparer valeurs non finies et valeurs finies hors plage.
finies = np.isfinite(temperature)

dans_plage = finies & (temperature >= 20.0) & (temperature <= 30.0)

# ~ inverse le masque ; & combine les conditions par composante.
hors_plage = finies & ~dans_plage

# flatnonzero retourne les indices des True dans ce tableau 1D.
indices_non_finis = np.flatnonzero(~finies)
indices_hors_plage = np.flatnonzero(hors_plage)
temperature_conservee = temperature[dans_plage]

print(f"indices des valeurs non finies = {indices_non_finis}")
print(f"indices des valeurs hors plage = {indices_hors_plage}")
print(f"températures conservées = {temperature_conservee}")
