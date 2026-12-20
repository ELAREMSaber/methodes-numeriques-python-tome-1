# Chapitre 2 – Script 2.22 – Solution 2.12

import numpy as np

a = np.array([1000.0, 999.0, 990.0])
with np.errstate(over="ignore"):
    print(np.sum(np.exp(a)))

m = np.max(a)
s = np.sum(np.exp(a - m))
log_s = m + np.log(s)
print(s)
print(log_s)
