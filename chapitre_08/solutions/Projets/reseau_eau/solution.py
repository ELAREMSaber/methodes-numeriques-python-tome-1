# Chapitre 8
# Projet 3 : Pression dans un réseau d'eau

from pathlib import Path
import numpy as np
from scipy.optimize import root

# 1. Construire les lois de conduite et la conservation aux trois nœuds.
dossier = Path(__file__).resolve().parent
tuyaux = np.loadtxt(dossier / "conduites.csv", delimiter=",", skiprows=1)
noeuds = np.loadtxt(dossier / "demandes.csv", delimiter=",", skiprows=1)
amont, aval = tuyaux[:, 0].astype(int), tuyaux[:, 1].astype(int)
longueur, diametre, friction = tuyaux[:, 2:].T
altitude, demande = noeuds[:, 1], 1e-3 * noeuds[:, 2]
if not np.all(np.isfinite(tuyaux)) or not np.all(np.isfinite(noeuds)):
    raise ValueError("Les données doivent être finies.")
if np.any(tuyaux[:, 2:] <= 0) or np.any(demande <= 0):
    raise ValueError("Géométrie, friction et demandes positives requises.")
g, rho, H0, rendement = 9.81, 1000., 35., 0.75
resistance = 8 * friction * longueur / (g * np.pi**2 * diametre**5)
incidence = np.zeros((3, 5))
for j, (a, b) in enumerate(zip(amont, aval)):
    if a > 0:
        incidence[a-1, j] -= 1
    if b > 0:
        incidence[b-1, j] += 1
Qref, Href = 0.01, 35.0  # m³/s et m ; échelles des inconnues et résidus


def resoudre(facteur_demande, charge_source=H0):
    """Résoudre cinq lois de perte de charge et trois bilans de débit."""
    def residu(z):
        q = Qref * z[:5]
        H = np.r_[charge_source, Href * z[5:]]
        pertes = H[amont] - H[aval] - resistance * q * np.abs(q)
        bilan = incidence @ q - facteur_demande * demande
        return np.r_[pertes / Href, bilan / Qref]

    depart = np.r_[facteur_demande*np.array([2.2, 1.5, 0.2, 0.7, 0.8]),
                    [0.8, 0.8, 0.75]]
    sol = root(residu, depart, method="hybr", options={"xtol": 1e-10})
    r = residu(sol.x)
    if not (sol.success and np.linalg.norm(r, np.inf) <= 1e-8):
        raise RuntimeError("Échec du solveur ou résidu trop grand.")
    q = Qref * sol.x[:5]
    H = np.r_[charge_source, Href * sol.x[5:]]
    return q, H, np.linalg.norm(r, np.inf)


# 2. Examiner le réseau nominal, puis le scénario de demande accrue.
q_nom, H_nom, r_nom = resoudre(1.)
q, H, r = resoudre(1.4)
print("Conduite   débit nominal (L/s)   débit +40 % (L/s)")
for a, b, u, v in zip(amont, aval, q_nom, q):
    print(f"{a} -> {b}          {1000*u:10.6f}          {1000*v:10.6f}")
print("Nœud   H - z nominal (m)       H - z à +40 % (m)")
for i in range(3):
    print(f"{i+1:3d}          {H_nom[i+1]-altitude[i]:10.6f}"
          f"          {H[i+1]-altitude[i]:10.6f}")

# 3. Vérifier des conséquences distinctes des équations locales.
q_source = np.sum(q[amont == 0]) - np.sum(q[aval == 0])
puissance_entree = rho*g*H0*q_source
puissance_sortie = rho*g*np.dot(H[1:], 1.4*demande)
dissipation = rho*g*np.sum(resistance*np.abs(q)**3)
defaut_energie = abs(puissance_entree-puissance_sortie-dissipation)
print(f"Résidu adimensionné nominal  = {r_nom:.2e}")
print(f"Résidu adimensionné +40 %    = {r:.2e}")
print(f"Défaut de débit global       = {abs(q_source-1.4*sum(demande)):.2e} m³/s")
print(f"Défaut du bilan de puissance = {defaut_energie:.2e} W")
print(f"Écart maximal à 1.4*q_nom    = {np.max(abs(q-1.4*q_nom)):.2e} m³/s")

# 4. Déduire la surélévation de charge puis la contrôler par résolution.
surpression = max(0., 20. - np.min(H[1:] - altitude))
charge_requise = H0 + surpression
q_corrige, H_corrige, _ = resoudre(1.4, charge_requise)
puissance_electrique = rho*g*q_source*surpression/rendement
print(f"Charge minimale de source    = {charge_requise:.6f} m")
print(f"Charge à ajouter             = {surpression:.6f} m")
print(f"Puissance électrique ajoutée = {puissance_electrique/1000:.6f} kW")
print(f"Minimum de H - z corrigé     = {np.min(H_corrige[1:]-altitude):.6f} m")
print(f"Écart de débit à H0 accru    = {np.max(abs(q_corrige-q)):.2e} m³/s")
