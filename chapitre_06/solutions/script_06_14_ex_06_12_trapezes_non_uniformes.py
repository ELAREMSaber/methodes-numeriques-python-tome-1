# Chapitre 6 – Script 6.14 – Solution 6.12

import numpy as np


def trapezes_tabules(x, y):
    return np.sum(np.diff(x) * (y[:-1] + y[1:])) / 2


exact = np.e - 1.0
print("N: erreur non uniforme, erreur uniforme")
for N in [16, 32, 64, 128, 256]:
    i = np.arange(N + 1)
    x_nonuniform = (i / N)**2
    x_uniform = np.linspace(0.0, 1.0, N + 1)

    q_nonuniform = trapezes_tabules(x_nonuniform, np.exp(x_nonuniform))
    q_uniform = trapezes_tabules(x_uniform, np.exp(x_uniform))

    print(
        f"{N}: {abs(q_nonuniform - exact):.3e} "
        f"{abs(q_uniform - exact):.3e}"
    )

# Sortie de référence :
# N: erreur non uniforme, erreur uniforme
# 16: 1.298e-03 5.593e-04
# 32: 3.253e-04 1.398e-04
# 64: 8.136e-05 3.496e-05
# 128: 2.034e-05 8.740e-06
# 256: 5.086e-06 2.185e-06
