# Chapitre 7 – Script 7.24 – Solution 7.3

import numpy as np
from ch7_algorithmes import (
    euler_explicite, rk2_heun, rk4, f_ordre, y_exacte
)

T, y0 = 5.0, 1.0
for budget in [40, 160, 640]:
    print(f"Budget = {budget} évaluations")
    for nom, methode, cout_pas in [
        ("Euler", euler_explicite, 1),
        ("RK2", rk2_heun, 2),
        ("RK4", rk4, 4),
    ]:
        N = budget // cout_pas
        t = np.linspace(0.0, T, N+1)
        y = methode(f_ordre, t, y0)
        print(f"  {nom:5s}  pas={N:4d}  erreur={abs(y[-1]-y_exacte(T)):.3e}")
