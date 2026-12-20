# Chapitre 7 – Script 7.25 – Solution 7.4

def R_euler(z): return 1.0 + z
def R_heun(z):  return 1.0 + z + z**2/2
def R_rk4(z):   return 1.0 + z + z**2/2 + z**3/6 + z**4/24

for h in [0.005, 0.020, 0.025]:
    z = -100.0*h
    N = round(1.0/h)
    print(f"h={h:.3f}")
    for nom, R in [("Euler", R_euler), ("Heun", R_heun), ("RK4", R_rk4)]:
        facteur = R(z)
        print(f"  {nom:5s} R={facteur:+.6f} |y(1)|={abs(facteur**N):.3e}")
