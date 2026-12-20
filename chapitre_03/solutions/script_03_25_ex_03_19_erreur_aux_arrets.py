# Chapitre 3 – Script 3.25 – Solution 3.19

for j in (22, 64):
    error = 0.5 * (2.0 / 3.0)**j
    print(f"{j} erreur={error:.3e} "
          f"résidu={error**3:.3e} incrément={error / 3:.3e}")
