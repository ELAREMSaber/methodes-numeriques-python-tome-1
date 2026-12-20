# Chapitre 8
# Projet 1 : Modéliser un réseau thermique

# Lecture des mesures et mise à l'écart du dernier point.
from pathlib import Path
import numpy as np

dossier = Path(__file__).resolve().parent
donnees = np.loadtxt(dossier / "profil_mesure.csv",
                    delimiter=",", skiprows=1)
if donnees.shape != (6, 2):
    raise ValueError("Six couples position-température sont requis.")
position, mesure = donnees.T  # m et °C
if not np.all(np.isfinite(donnees)):
    raise ValueError("Les données doivent être finies.")
if not np.all(np.diff(position) > 0.0):
    raise ValueError("Les positions doivent être strictement croissantes.")

x_cal, T_cal = position[:5], mesure[:5]
x_ctrl, T_ctrl = position[-1], mesure[-1]
x_id, T_id, Delta_T = np.loadtxt(
    dossier / "identification.csv", delimiter=",", skiprows=1)
if not np.all(np.isfinite([x_id, T_id, Delta_T])) or Delta_T < 0:
    raise ValueError("Données d'identification invalides.")

print(f"Mesures du profil : {position.size}")
print(f"Calibration       : {x_cal.size}")
print(f"Contrôle réservé  : x = {x_ctrl:.2f} m")

# Identification de la longueur caractéristique.
from scipy.optimize import root_scalar

Tamb0, Tsrc0 = 22.0, 78.0

def temperature(x, ell, Tamb, Tsrc):
    return Tamb + (Tsrc - Tamb)*np.exp(-x/ell)

def residu_ell(ell):
    return temperature(x_id, ell, Tamb0, Tsrc0) - T_id

sol = root_scalar(residu_ell, bracket=(0.05, 0.50), method="brentq",
                  xtol=1e-10, rtol=1e-12)
if not sol.converged:
    raise RuntimeError(sol.flag)
ell = sol.root

ell_ref = -x_id / np.log((T_id - Tamb0)/(Tsrc0 - Tamb0))
print(f"ell          = {ell:.12f} m")
print(f"|r(ell)|     = {abs(residu_ell(ell)):.2e} K")
print(f"itérations   = {sol.iterations}")
print(f"|ell-ellref| = {abs(ell-ell_ref):.2e} m")

# Ajustement des températures à longueur fixée.
alpha = np.exp(-x_cal/ell)
M = np.column_stack((1.0 - alpha, alpha))

theta, _, rang, _ = np.linalg.lstsq(M, T_cal, rcond=None)
if rang != 2:
    raise ValueError("Les deux températures ne sont pas identifiables.")
Tamb, Tsrc = theta
r_cal = T_cal - M @ theta  # mesure - modèle

reqm = np.sqrt(np.mean(r_cal**2))
rmax = np.max(np.abs(r_cal))
kappa = np.linalg.cond(M)
norme_r = np.linalg.norm(r_cal)
eta_opt = 0.0 if norme_r == 0.0 else np.linalg.norm(M.T @ r_cal) / (
    np.linalg.norm(M, 2)*norme_r
)

def profil(x):
    return temperature(x, ell, Tamb, Tsrc)

e_id = T_id - profil(x_id)
e_ctrl = T_ctrl - profil(x_ctrl)

print(f"Tamb, Tsrc = {Tamb:.6f}, {Tsrc:.6f} °C")
print(f"rang       = {rang},  cond2(M) = {kappa:.3f}")
print(f"REQM       = {reqm:.4f} K")
print(f"max |r|    = {rmax:.4f} K")
print(f"eta_opt    = {eta_opt:.2e}")
print(f"écart id   = {e_id:+.4f} K")
print(f"écart ctrl = {e_ctrl:+.4f} K")

# Effet du format flottant sur le profil.
def profil_type(x, dtype):
    x = dtype(x)
    Ta, Ts, le = dtype(Tamb), dtype(Tsrc), dtype(ell)
    return Ta + (Ts - Ta)*np.exp(-x/le)

print("x (m)   |T32-T64| (K)")
for x in (0.05, 0.18, 0.30, 0.48):
    T32 = profil_type(x, np.float32)
    T64 = profil_type(x, np.float64)
    print(f"{x:4.2f}    {abs(float(T32)-float(T64)):.2e}")

# Propagation des bornes de mesure.
from scipy.linalg import solve_triangular

# Delta_T, lu dans identification.csv, vaut 0.20 K.

# Propager les cinq perturbations vers les deux paramètres.
Q_cal, R_cal = np.linalg.qr(M, mode="reduced")
H_cal = solve_triangular(R_cal, Q_cal.T)  # M^dagger
borne_theta = Delta_T*np.sum(np.abs(H_cal), axis=1)

# Propager vers la prédiction, puis vers l'écart au point réservé.
alpha_ctrl = np.exp(-x_ctrl/ell)
ligne_ctrl = np.array([1.0 - alpha_ctrl, alpha_ctrl])
poids_ctrl = ligne_ctrl @ H_cal
borne_prediction = Delta_T*np.sum(np.abs(poids_ctrl))
borne_ecart = borne_prediction + Delta_T

print(f"borne pour Tamb       = {borne_theta[0]:.4f} K")
print(f"borne pour Tsrc       = {borne_theta[1]:.4f} K")
print(f"borne pour prédiction = {borne_prediction:.4f} K")
print(f"borne pour écart ctrl = {borne_ecart:.4f} K")

# Densité de flux aux quatre points intérieurs.
k = 15.0  # W/(m K)

def derivee_3points(x, T):
    dTdx = np.empty(len(x) - 2)
    for i in range(1, len(x) - 1):
        hm, hp = x[i] - x[i-1], x[i+1] - x[i]
        pente_g = (T[i] - T[i-1]) / hm
        pente_d = (T[i+1] - T[i]) / hp
        dTdx[i-1] = (hp*pente_g + hm*pente_d) / (hm + hp)
    return dTdx

T_modele = profil(position)
x_int = position[1:-1]
q_mes = -k*derivee_3points(position, mesure)
q_mod = -k*derivee_3points(position, T_modele)
q_ref = k*(Tsrc - Tamb)/ell*np.exp(-x_int/ell)

print("x (m)   q_mes     q_mod,h    q_ref   (W/m²)")
for x, qm, qh, qr in zip(x_int, q_mes, q_mod, q_ref):
    print(f"{x:4.2f}  {qm:8.1f}  {qh:8.1f}  {qr:8.1f}")

# Énergie du segment instrumenté.
rho, cp, A = 7800.0, 500.0, 1e-4
facteur = rho*cp*A

E_mes = facteur*np.trapezoid(mesure - Tamb, position)
E_mod = facteur*np.trapezoid(T_modele - Tamb, position)
E_ref = facteur*(Tsrc - Tamb)*ell*(
    np.exp(-position[0]/ell) - np.exp(-position[-1]/ell)
)

print(f"E_mes,h            = {E_mes:.3f} J")
print(f"E_mod,h - E_ref    = {E_mod-E_ref:+.3f} J")
print(f"E_mes,h - E_mod,h  = {E_mes-E_mod:+.3f} J")
print(f"E_mes,h - E_ref    = {E_mes-E_ref:+.3f} J")

# Temps de franchissement du seuil par le réseau.
from scipy.integrate import solve_ivp

C1, C2, P = 100.0, 500.0, 80.0
T1_inf, T2_inf = profil(0.05), profil(0.30)
if not Tamb < 30.0 < T2_inf < T1_inf:
    raise ValueError("Températures incompatibles avec le chauffage retenu.")
Ga = P/(T2_inf - Tamb)
G12 = P/(T1_inf - T2_inf)

def rhs(t, theta):
    th1, th2 = theta
    return [(P - G12*(th1 - th2))/C1,
            (G12*(th1 - th2) - Ga*th2)/C2]

def seuil_30(t, theta):
    return theta[1] - (30.0 - Tamb)
seuil_30.direction = 1
seuil_30.terminal = False

sol = solve_ivp(rhs, (0.0, 1000.0), (0.0, 0.0), method="RK45",
                rtol=1e-10, atol=1e-11,
                dense_output=True, events=seuil_30)
if not sol.success:
    raise RuntimeError(sol.message)
if len(sol.t_events[0]) != 1:
    raise RuntimeError("Un seul franchissement du seuil est attendu.")

T_final = Tamb + sol.y[:, -1]
t_passage = sol.t_events[0][0]
print(f"Ga, G12       = {Ga:.6f}, {G12:.6f} W/K")
print(f"T(1000 s)     = {T_final[0]:.6f}, {T_final[1]:.6f} °C")
print(f"passage 30 °C = {t_passage:.6f} s")
print(f"évaluations f = {sol.nfev}")

# Bilan d'énergie à trajectoire fixée.
print("N       défaut relatif")
for N in (75, 150, 300, 600):
    t = np.linspace(0.0, 300.0, N + 1)
    theta = sol.sol(t)
    E = C1*theta[0] + C2*theta[1]
    puissance = P - Ga*theta[1]
    travail = np.trapezoid(puissance, t)
    defaut = abs((E[-1] - E[0]) - travail) / max(
        abs(E[-1] - E[0]), abs(travail)
    )
    print(f"{N:4d}    {defaut:.2e}")

# Trajectoire analytique et date de référence.
B = np.array([[-G12/C1, G12/C1],
              [G12/C2, -(G12 + Ga)/C2]])
lam_f, lam_s = np.sort(np.linalg.eigvals(B))
th2_inf = T2_inf - Tamb

def reference(t):
    e_f, e_s = np.exp(lam_f*t), np.exp(lam_s*t)
    th2 = th2_inf*(1.0 + (lam_s*e_f - lam_f*e_s)/(lam_f-lam_s))
    dth2 = th2_inf*lam_f*lam_s*(e_f-e_s)/(lam_f-lam_s)
    th1 = (C2*dth2 + (G12 + Ga)*th2)/G12
    return np.array([th1, th2])

t_test = np.linspace(0.0, 1000.0, 1001)
erreur_traj = np.max(np.abs(sol.sol(t_test) - reference(t_test)))

def seuil_reference(t):
    return Tamb + reference(t)[1] - 30.0

sol_seuil = root_scalar(seuil_reference, bracket=(0.0, 1000.0),
                        method="brentq", xtol=1e-10, rtol=1e-12)
if not sol_seuil.converged:
    raise RuntimeError(sol_seuil.flag)
print(f"écart max sur la grille = {erreur_traj:.2e} K")
print(f"écart sur la date      = {abs(t_passage-sol_seuil.root):.2e} s")

# Comparaison de deux intégrateurs.
from scipy.integrate import odeint

t_odeint = np.linspace(0.0, 1000.0, 1001)
theta_odeint, info = odeint(
    lambda theta, t: rhs(t, theta), np.zeros(2), t_odeint,
    rtol=1e-10, atol=1e-11, full_output=True)
if info["message"] != "Integration successful.":
    raise RuntimeError(info["message"])
erreur_odeint = np.max(np.abs(theta_odeint.T - reference(t_odeint)))
ecart_solveurs = np.max(np.abs(theta_odeint.T - sol.sol(t_odeint)))
print(f"odeint / référence = {erreur_odeint:.2e} K")
print(f"odeint / RK45      = {ecart_solveurs:.2e} K")
print(f"marge sur 240 s    = {240.0-t_passage:.6f} s")

# Ordre observé de RK4.
def rk4(N, tf=500.0):
    # N est un entier strictement positif ; tf est positif.
    h = tf/N
    y = np.zeros(2)
    for n in range(N):
        t = n*h
        k1 = np.asarray(rhs(t, y))
        k2 = np.asarray(rhs(t + h/2, y + h*k1/2))
        k3 = np.asarray(rhs(t + h/2, y + h*k2/2))
        k4 = np.asarray(rhs(t + h, y + h*k3))
        y += h*(k1 + 2*k2 + 2*k3 + k4)/6.0
    return y

nombres_pas = [25, 50, 100, 200]
pas = 500.0/np.array(nombres_pas)
erreur = np.array([np.linalg.norm(rk4(N) - reference(500.0))
                   for N in nombres_pas])
ordre = np.log2(erreur[:-1]/erreur[1:])

print("h (s)     erreur (K)   évaluations f")
for h, e, N in zip(pas, erreur, nombres_pas):
    print(f"{h:4.1f}     {e:.3e}     {4*N:4d}")
print("ordres :", "  ".join(f"{p:.2f}" for p in ordre))

# Stabilité d'Euler explicite.
def euler(N, tf=480.0):
    # N est un entier strictement positif ; tf est positif.
    h = tf/N
    y = np.zeros(2)
    minimum = y.copy()
    for n in range(N):
        y += h*np.asarray(rhs(n*h, y))
        minimum = np.minimum(minimum, y)
    return y, minimum

h_lim = 2.0/max(abs(lam_f), abs(lam_s))
print(f"h_crit (arrondi) = {h_lim:.2f} s")
print("h (s)   min Theta2 (K)   T2(480 s) (°C)")
for N in (24, 12, 8, 6):
    h = 480.0/N
    y, ymin = euler(N)
    print(f"{h:4.0f}      {ymin[1]:10.2f}        {Tamb+y[1]:10.2f}")
