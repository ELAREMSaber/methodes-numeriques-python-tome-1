# Chapitre 6 – Script 6.13 – Solution 6.11

import numpy as np

def trapezes(f, a, b, N):
    h = (b - a) / N
    x = np.linspace(a, b, N + 1)
    y = f(x)
    return h * (0.5*y[0] + np.sum(y[1:-1]) + 0.5*y[-1])

def simpson(f, a, b, N):
    if N < 2 or N % 2 != 0:
        raise ValueError("N doit être un entier positif pair.")
    h = (b - a) / N
    x = np.linspace(a, b, N + 1)
    y = f(x)
    return (h / 3.0) * (
        y[0] + y[-1]
        + 4.0*np.sum(y[1:-1:2])
        + 2.0*np.sum(y[2:-1:2]))



trap, simp = trapezes, simpson

f = lambda x: x**1.5
I_exact = 2.0 / 5.0
Ns = 2 ** np.arange(4, 12)
hs = 1.0 / Ns

err_t = np.array([abs(trap(f, 0.0, 1.0, int(N)) - I_exact) for N in Ns])
err_s = np.array([abs(simp(f, 0.0, 1.0, int(N)) - I_exact) for N in Ns])

p_t = np.polyfit(np.log(hs[-5:]), np.log(err_t[-5:]), 1)[0]
p_s = np.polyfit(np.log(hs[-5:]), np.log(err_s[-5:]), 1)[0]

print(f"ordre observé trapèzes : {p_t:.3f}")
print(f"ordre observé Simpson : {p_s:.3f}")

# Sortie de référence :
# ordre observé trapèzes : 1.995
# ordre observé Simpson : 2.500
