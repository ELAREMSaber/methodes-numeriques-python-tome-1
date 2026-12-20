# Chapitre 6 – Script 6.2

import numpy as np


def diff_centree(f, x, h):
    return (f(x + h) - f(x - h)) / (2.0 * h)

def richardson_centree(f, x, h):
    # La différence centrée est d'ordre 2 : 2**2 - 1 = 3.
    D_h = diff_centree(f, x, h)
    D_h2 = diff_centree(f, x, h / 2.0)
    return D_h2 + (D_h2 - D_h) / 3.0

f = np.exp
exact = np.exp(1.0)

print("h        ordre centrée   ordre Richardson")
for h in [0.20, 0.10, 0.05]:
    e_c_h = abs(diff_centree(f, 1.0, h) - exact)
    e_c_h2 = abs(diff_centree(f, 1.0, h/2) - exact)
    e_r_h = abs(richardson_centree(f, 1.0, h) - exact)
    e_r_h2 = abs(richardson_centree(f, 1.0, h/2) - exact)

    p_c = np.log2(e_c_h / e_c_h2)
    p_r = np.log2(e_r_h / e_r_h2)
    print(f"{h:0.2f}        {p_c:6.3f}              {p_r:6.3f}")

# Sortie de référence :
# h        ordre centrée   ordre Richardson
# 0.20         2.002               4.001
# 0.10         2.001               4.000
# 0.05         2.000               4.000
