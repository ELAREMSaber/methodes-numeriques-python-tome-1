# Chapitre 7 – Script 7.21

import numpy as np
from scipy.integrate import solve_ivp, trapezoid
from scipy.optimize import brentq

C1, C2 = 100.0, 500.0          # J/K
G12, Ga = 10.0, 2.0            # W/K
P, T_amb = 80.0, 22.0          # W, °C


def derivee(t, y):
    T1, T2 = y
    return np.array([
        (P - G12*(T1-T2)) / C1,
        (G12*(T1-T2) - Ga*(T2-T_amb)) / C2,
    ])


def seuil_T2(t, y):
    return y[1] - 50.0

seuil_T2.direction = 1.0       # franchissement ascendant
seuil_T2.terminal = False

sol = solve_ivp(
    derivee, (0.0, 1000.0), [T_amb, T_amb], method="BDF",
    rtol=1e-8, atol=1e-9, events=seuil_T2, dense_output=True,
)
if not sol.success:
    raise RuntimeError(sol.message)

if sol.t_events[0].size != 1:
    raise RuntimeError("Un unique franchissement de T2 est attendu.")
t = np.linspace(0.0, 1000.0, 4001)
T1, T2 = sol.sol(t)
E = C1*(T1-T_amb) + C2*(T2-T_amb)
Q = trapezoid(P - Ga*(T2-T_amb), x=t)
defaut_bilan = (E[-1] - E[0]) - Q

# Référence analytique indépendante pour T2.
a = G12/C1 + (G12+Ga)/C2
b = G12*Ga/(C1*C2)
d = np.sqrt(a*a - 4*b)
rf, rs = (a+d)/2, 2*b/(a+d)
def T2_ref(s):
    return T_amb + (P/Ga)*(1-(rf*np.exp(-rs*s)-rs*np.exp(-rf*s))/(rf-rs))

t_ref = brentq(lambda s: T2_ref(s)-50.0, 0.0, 1000.0)

print("Résultats")
print(f"T1(1000 s)       = {T1[-1]:.6f} °C")
print(f"T2(1000 s)       = {T2[-1]:.6f} °C")
print(f"franchissement   = {sol.t_events[0][0]:.3f} s")
print("Vérification")
print(f"écart max T2/ref = {np.max(np.abs(T2-T2_ref(t))):.3e} K")
print(f"écart sur date   = {abs(sol.t_events[0][0]-t_ref):.3e} s")
print(f"défaut bilan     = {defaut_bilan:+.3e} J")
print(f"nfev, njev, nlu  = {sol.nfev}, {sol.njev}, {sol.nlu}")
