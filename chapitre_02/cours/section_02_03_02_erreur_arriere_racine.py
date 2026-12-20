# Chapitre 2 – § 2.3.2

p = 2.0
tolerance = 1e-6

for q_calcule in (1.4142, 1.41421356):
    # Donnée perturbée : q_calcule**2.
    delta_p = q_calcule**2 - p

    # Taille relative de la perturbation.
    eta = abs(delta_p) / p

    # Comparaison à la tolérance prescrite.
    print(
        f"Q = {q_calcule:.8f} ; eta = {eta:.3e} ; "
        f"accepté = {eta <= tolerance}"
    )
