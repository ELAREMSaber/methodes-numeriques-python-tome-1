# Chapitre 3 – Script 3.7

def f_cycle(x):
    return x**3 - 2.0*x + 2.0

def df_cycle(x):
    return 3.0*x**2 - 2.0

x = 0.0
for k in range(4):
    print(f"{k}: x = {x:.1f}, f(x) = {f_cycle(x):+.1f}")
    x = x - f_cycle(x) / df_cycle(x)
