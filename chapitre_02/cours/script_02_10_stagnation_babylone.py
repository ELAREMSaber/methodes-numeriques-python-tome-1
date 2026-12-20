# Chapitre 2 – Script 2.10

x = 1.0
print("k    x_k                 incrément")
for k in range(1, 20):
    x_new = 0.5 * (x + 2.0 / x)
    print(f"{k}    {x_new:.16f}  {abs(x_new - x):.3e}")
    if x_new == x:
        break
    x = x_new
# Stagnation au sixième pas dans l'environnement utilisé.
