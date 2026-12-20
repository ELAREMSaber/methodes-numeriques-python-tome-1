# Chapitre 7 – Script 7.8

import numpy as np


def integrer_facteur(R, T, h):
    N = round(T/h)
    y = np.ones(N + 1)
    for n in range(N):
        y[n+1] = R * y[n]
    return y


alpha, T = 200.0, 0.5
print("h       R_EI       R_CN       y_EI(T)      y_CN(T)")
for h in [0.05, 0.02, 0.005]:
    z = alpha*h
    R_ei = 1.0/(1.0 + z)
    R_cn = (1.0 - z/2.0)/(1.0 + z/2.0)
    y_ei = integrer_facteur(R_ei, T, h)
    y_cn = integrer_facteur(R_cn, T, h)
    print(f"{h:0.3f}  {R_ei:+.3f}     {R_cn:+.3f}     "
          f"{y_ei[-1]:+.3e}  {y_cn[-1]:+.3e}")
