# Chapitre 7 – Script 7.30 – Solution 7.9

def G(y):
    return y + 0.5*y**3 - 1.0


def dG(y):
    return 1.0 + 1.5*y**2


def newton(y0, amorti=False, it_max=50):
    y = float(y0)
    reductions = 0
    for k in range(it_max + 1):
        g = G(y)
        if abs(g) <= 2e-12:
            return k, reductions, True
        if k == it_max:
            break
        pas = -g/dG(y)
        alpha = 1.0
        if amorti:
            for _ in range(30):
                candidat = y + alpha*pas
                if candidat != y and abs(G(candidat)) < abs(g):
                    break
                alpha *= 0.5
                reductions += 1
            else:
                return k, reductions, False
        y += alpha*pas
    return it_max, reductions, False


for nom, y0 in [("y_n", 1.0), ("prédicteur", 0.5), ("éloignée", 5.0)]:
    k, _, ok = newton(y0)
    ka, red, oka = newton(y0, amorti=True)
    print(f"{nom:10s} Newton={k:2d}  amorti={ka:2d}  réductions={red}")
print(f"budget 6 depuis 5 : succès={newton(5.0, it_max=6)[2]}")
