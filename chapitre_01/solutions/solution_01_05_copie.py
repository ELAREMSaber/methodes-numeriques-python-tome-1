# Chapitre 1 – Solution 1.5

import numpy as np

temperature = np.array([18.0, 19.5, 21.0, 24.0, 28.0])

# Copier avant la soustraction en place.
zone = temperature[1:4].copy()
zone -= zone.mean()

print(f"température = {temperature}")
print(f"zone = {zone}")
