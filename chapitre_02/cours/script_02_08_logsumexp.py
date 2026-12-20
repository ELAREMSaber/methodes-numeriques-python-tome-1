# Chapitre 2 – Script 2.8

import numpy as np

a = np.array([1000.0, 999.0, 990.0])
m = np.max(a)
log_s = m + np.log(np.sum(np.exp(a - m)))
print(f"log(S) = {log_s:.12f}")  # Affiche : log(S) = 1000.313294876976
