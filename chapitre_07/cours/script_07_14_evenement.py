# Chapitre 7 – Script 7.14

from ch7_algorithmes import (
    derivee_oscillateur_amorti
)

from scipy.integrate import solve_ivp


def evenement(t, y, *args):
    return y[0] - 0.2

evenement.terminal = True
evenement.direction = -1.0

sol = solve_ivp(
    derivee_oscillateur_amorti, (0.0, 5.0), [1.0, 0.0],
    args=(1.0, 0.4, 4.0), events=evenement,
    rtol=1e-9, atol=1e-11,
)
if not sol.success:
    raise RuntimeError(sol.message)

if sol.t_events[0].size == 0:
    raise RuntimeError("Le seuil attendu n'a pas été détecté.")
print(f"statut      = {sol.status}")
print(f"t_evenement = {sol.t_events[0][0]:.9f} s")
print(f"u_evenement = {sol.y_events[0][0,0]:.6f}")
