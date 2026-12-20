# Annexe B – Script B.3

import numpy as np
from scipy.integrate import quad

valeur, erreur_est = quad(np.exp, 0.0, 1.0)
print(f"intégrale = {valeur:.12f}")
print(f"erreur estimée = {erreur_est:.2e}")

# Sortie de référence (Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0) :
# intégrale = 1.718281828459
# erreur estimée = 1.91e-14
