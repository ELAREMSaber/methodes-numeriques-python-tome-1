# Chapitre 3 – Script 3.16

T_amb, T_src = 22.0, 78.0

T_mes, x_mes = 30.6, 0.30

import numpy as np

def ell_depuis_temperature(T):
    ratio = (T - T_amb) / (T_src - T_amb)
    return -x_mes / np.log(ratio)


lo = ell_depuis_temperature(T_mes - 0.2)
hi = ell_depuis_temperature(T_mes + 0.2)
print(f"Bornes arrondies : [{lo:.6f}, {hi:.6f}] m")

# Sortie de référence
# Bornes arrondies : [0.158134, 0.162110] m
