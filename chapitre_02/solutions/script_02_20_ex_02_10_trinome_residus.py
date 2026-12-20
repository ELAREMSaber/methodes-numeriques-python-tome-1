# Chapitre 2 – Script 2.20 – Solution 2.10

import math


a, b, c = 1.0, 1.0e8, 1.0
s = math.sqrt(b*b - 4*a*c)

direct = ((-b + s)/(2*a), (-b - s)/(2*a))
q = -0.5 * (b + math.copysign(s, b))
stable = (q/a, c/q)


def residus(x):
    p = (a*x + b)*x + c
    scale = abs(a)*x*x + abs(b)*abs(x) + abs(c)
    return abs(p), abs(p) / scale

for name, roots in (("direct", direct), ("stable", stable)):
    print(name)
    for x in roots:
        r_abs, r_rel = residus(x)
        print(f"  x={x:.10e} ; r_abs={r_abs:.3e} ; r_rel={r_rel:.3e}")
