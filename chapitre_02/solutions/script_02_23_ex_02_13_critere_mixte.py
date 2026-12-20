# Chapitre 2 – Script 2.23 – Solution 2.13

def stop(dx, x, atol, rtol):
    return dx <= atol + rtol * abs(x)

atol, rtol = 1e-12, 1e-8
for x, dx in ((1e-12, 5e-13), (1.0, 2e-8), (1e8, 0.5)):
    print(x, dx, stop(dx, x, atol, rtol))
