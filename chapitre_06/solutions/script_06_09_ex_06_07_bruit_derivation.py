# Chapitre 6 – Script 6.9 – Solution 6.7

import numpy as np

rng = np.random.default_rng(0)
sigma = 0.05
Ns = 2**np.arange(6, 13)
errors = []

for N in Ns:
    t = np.linspace(0.0, 10.0, N + 1)
    h = t[1] - t[0]
    y = np.sin(t) + sigma * rng.standard_normal(t.size)
    dy = (y[2:] - y[:-2]) / (2.0 * h)
    errors.append(np.sqrt(np.mean((dy - np.cos(t[1:-1]))**2)))

h = 10.0 / Ns
p = np.polyfit(np.log(h), np.log(errors), 1)[0]
print(f"pente observée = {p:.3f}")

# Sortie de référence :
# pente observée = -1.026
