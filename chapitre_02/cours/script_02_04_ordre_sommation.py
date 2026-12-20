# Chapitre 2 – Script 2.4

def somme_gauche(values):
    total = 0.0
    for value in values:
        total += value
    return total

values = [1.0e16] + [1.0] * 100_000 + [-1.0e16]
print(f"ordre initial = {somme_gauche(values):.1f}")
print(f"ordre croissant des modules = {somme_gauche(sorted(values, key=abs)):.1f}")
