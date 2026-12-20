# Chapitre 7 – Script 7.23 – Solution 7.2

import numpy as np


def R_euler(z): return 1.0 + z
def R_heun(z):  return 1.0 + z + z**2/2
def R_rk4(z):   return 1.0 + z + z**2/2 + z**3/6 + z**4/24

lambda_val, T = -50.0, 1.0
print("Euler stable avec décroissance : 0 < h < 0.04")
print("h         Euler       RK2         RK4")
for N in [100, 40, 26, 25, 24, 20, 10]:
    h = T/N
    z = h*lambda_val
    yE = R_euler(z)**N
    y2 = R_heun(z)**N
    y4 = R_rk4(z)**N
    print(f"{h:0.6f}  {yE:+.3e}  {y2:+.3e}  {y4:+.3e}")
