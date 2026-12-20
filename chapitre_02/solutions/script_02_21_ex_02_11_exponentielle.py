# Chapitre 2 – Script 2.21 – Solution 2.11

import numpy as np

with np.errstate(over="ignore", under="ignore"):
    for x in (100., 500., 800., -100., -500., -800.):
        print(x, np.exp(x))
