# Chapitre 2 – Script 2.5

def somme_kahan(values):
    total = 0.0
    correction = 0.0
    for value in values:
        # Corriger le terme avec la compensation précédente.
        y = value - correction
        t = total + y
        # Estimer la part perdue lors de cette addition.
        correction = (t - total) - y
        total = t
    return total
