# Chapitre 8
# Projet 4 : Rigidité et charge d'une poutre

from pathlib import Path
import numpy as np
from scipy.linalg import cho_factor, cho_solve

# 1. Lire les trois campagnes et conserver la troisième pour le contrôle.
dossier = Path(__file__).resolve().parent
donnees = np.loadtxt(dossier / "mesures_fleche.csv",
                    delimiter=",", skiprows=1)
x_mesure = donnees[:, 0]
if not np.all(np.isfinite(donnees)) or np.any(np.diff(x_mesure) <= 0):
    raise ValueError("Mesures finies et positions croissantes requises.")
L, largeur, epaisseur = 1.0, 0.050, 0.008  # m
I = largeur * epaisseur**3 / 12             # m^4
Eref, Delta = 200e9, 0.012e-3               # Pa et m


def fleche_exacte(x, q, E):
    """Flèche positive vers le bas ; q en N/m, E en Pa, x en m."""
    return q*x*(L**3 - 2*L*x**2 + x**3)/(24*E*I)


# 2. Ajuster alpha = Eref/E : problème linéaire à une seule inconnue.
x_cal = np.tile(x_mesure, 2)
q_cal = np.repeat([20., 40.], len(x_mesure))
w_cal = 1e-3*np.r_[donnees[:, 1], donnees[:, 2]]
s = fleche_exacte(x_cal, q_cal, Eref)
alpha = np.dot(s, w_cal) / np.dot(s, s)
borne_alpha = Delta * np.sum(np.abs(s)) / np.dot(s, s)
if alpha <= borne_alpha:
    raise ValueError("La positivité de la rigidité n'est pas garantie.")
E = Eref / alpha
E_min, E_max = Eref/(alpha+borne_alpha), Eref/(alpha-borne_alpha)
r_cal = w_cal - alpha*s
r_controle = 1e-3*donnees[:, 3] - fleche_exacte(x_mesure, 60., E)
borne_controle = Delta + fleche_exacte(x_mesure, 60., Eref)*borne_alpha
print(f"Moment quadratique I        = {I:.9e} m^4")
print(f"Facteur alpha               = {alpha:.9f}")
print(f"Module identifié            = {E/1e9:.6f} GPa")
print(f"Borne sur alpha             = {borne_alpha:.9f}")
print(f"Intervalle du module        = [{E_min/1e9:.6f} ; {E_max/1e9:.6f}] GPa")
print(f"REQM de calibration         = {1000*np.sqrt(np.mean(r_cal**2)):.6f} mm")
print(f"Écart maximal au contrôle   = {1000*np.max(abs(r_controle)):.6f} mm")
print(f"Max |écart| / borne         = {np.max(abs(r_controle)/borne_controle):.6f}")


# Compatibilité simultanée des trois campagnes.
if not np.all((0 < x_mesure) & (x_mesure < L)):
    raise ValueError("Les capteurs doivent être entre les appuis.")
s_tous = fleche_exacte(x_mesure[:, None], np.array([20., 40., 60.]), Eref)
w_tous = 1e-3*donnees[:, 1:]
a_min = np.max((w_tous - Delta)/s_tous)
a_max = np.min((w_tous + Delta)/s_tous)
if a_min > a_max:
    raise ValueError("Aucun paramètre commun aux trois campagnes.")
print(f"Intervalle commun sur alpha = [{a_min:.6f} ; {a_max:.6f}]")


def fleche_discrete(n, q, module):
    """n inconnues intérieures ; conditions w(0)=w(L)=0."""
    h = L/(n+1)
    x = np.linspace(0., L, n+2)[1:-1]
    A = 2*np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
    moment = q*x*(L-x)/2
    second_membre = h*h*moment/(module*I)
    facteurs = cho_factor(A, lower=True)
    w = cho_solve(facteurs, second_membre)
    residu = np.linalg.norm(A@w-second_membre, np.inf)
    denom = (np.linalg.norm(A, np.inf)*np.linalg.norm(w, np.inf)
             + np.linalg.norm(second_membre, np.inf))
    return x, w, residu/denom


# 3. Mesurer l'erreur de discrétisation, indépendamment du résidu algébrique.
erreurs = []
print("n    h (m)     erreur relative   erreur arrière")
for n in (9, 19, 39, 79):
    x, w, eta = fleche_discrete(n, 60., E)
    w_ref = fleche_exacte(x, 60., E)
    erreur = np.max(abs(w-w_ref)) / np.max(abs(w_ref))
    erreurs.append(erreur)
    print(f"{n:2d}   {L/(n+1):.4f}       {erreur:.6e}       {eta:.2e}")
ordres = np.log2(np.array(erreurs[:-1])/np.array(erreurs[1:]))
print("Ordres observés :", "  ".join(f"{p:.4f}" for p in ordres))

# 4. Dimensionner avec la borne inférieure propagée sur le module.
limite_fleche = 2.5e-3  # m ; exigence propre au cahier des charges
q_limite = 384*E_min*I*limite_fleche/(5*L**4)
q_commun = 384*(Eref/a_max)*I*limite_fleche/(5*L**4)
charges = np.array([70., 80., 90.])
admissibles = charges[charges <= q_limite]
if admissibles.size == 0:
    raise ValueError("Aucune charge proposée ne respecte la limite.")
q_retenu = admissibles[-1]
print(f"Charge limite avec E_min    = {q_limite:.6f} N/m")
print(f"Limite après intersection   = {q_commun:.6f} N/m")
print(f"Charge retenue              = {q_retenu:.1f} N/m")
print(f"Majorant de la flèche       = {1000*fleche_exacte(L/2, q_retenu, E_min):.6f} mm")
