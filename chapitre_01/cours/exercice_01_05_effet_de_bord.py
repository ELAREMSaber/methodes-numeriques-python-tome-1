# Chapitre 1 – Exercice 1.5

import numpy as np

temperature = np.array([18.0, 19.5, 21.0, 24.0, 28.0])

zone = temperature[1:4]
zone -= zone.mean()
