# Chapitre 8
# Projet 2 : Dimensionner un bassin de capture

from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.optimize import root_scalar

# 1. Lire les mesures : aucune grille uniforme n'est supposée.
dossier = Path(__file__).resolve().parent
donnees = np.loadtxt(dossier / "mesures_rejet.csv",
                    delimiter=",", skiprows=1)
t, debit, concentration = donnees.T
if not np.all(np.isfinite(donnees)) or np.any(np.diff(t) <= 0):
    raise ValueError("Mesures finies et temps croissants requis.")
if np.any(debit <= 0) or np.any(concentration <= 0):
    raise ValueError("Débit et concentration strictement positifs requis.")


def bilan(temps_final):
    """Masse en kg et volume en m³, du début à temps_final en heures."""
    if not t[0] <= temps_final <= t[-1]:
        raise ValueError("Le bilan doit rester dans l'intervalle mesuré.")
    # Ajouter la borne finale sans prolonger les mesures hors du domaine.
    interieur = t < temps_final
    temps = np.r_[t[interieur], temps_final]
    q = np.r_[debit[interieur], np.interp(temps_final, t, debit)]
    c = np.r_[concentration[interieur],
              np.interp(temps_final, t, concentration)]
    h = np.diff(temps)
    # Deux fonctions affines donnent un produit de degré au plus deux.
    integral_qc = np.sum(h / 6 * (
        2*q[:-1]*c[:-1] + q[:-1]*c[1:]
        + q[1:]*c[:-1] + 2*q[1:]*c[1:]))
    volume = 3600 * np.sum(h * (q[:-1] + q[1:]) / 2)
    return 3.6 * integral_qc, volume


# 2. Calculer le bilan total et vérifier l'intégration par un autre outil.
masse_totale, volume_total = bilan(t[-1])
masse_quad = 3.6 * quad(
    lambda z: np.interp(z, t, debit) * np.interp(z, t, concentration),
    t[0], t[-1], points=t[1:-1], epsabs=1e-9, epsrel=1e-11)[0]
masse_trap = 3.6 * np.trapezoid(debit * concentration, t)
print(f"Masse totale                 = {masse_totale:.6f} kg")
print(f"Volume total                 = {volume_total:.3f} m³")
print(f"Écart au contrôle par quad   = {abs(masse_totale-masse_quad):.2e} kg")
print(f"Trapèzes sur Q*C             = {masse_trap:.6f} kg")
print(f"Écart relatif des trapèzes   = {(masse_trap/masse_totale-1):.6%}")

# 3. Chercher la première date de capture de 80 % de la masse.
def residu(temps_final):
    return bilan(temps_final)[0] / masse_totale - 0.80


racine = root_scalar(residu, bracket=(t[0], t[-1]), method="brentq",
                     xtol=1e-10, rtol=1e-12)
if not racine.converged or abs(residu(racine.root)) > 1e-9:
    raise RuntimeError("Date de capture imprécise.")
temps_capture = racine.root
_, volume_capture = bilan(temps_capture)

# 4. Les biais d'étalonnage sont communs à toutes les mesures d'une série.
masse_min = 0.95 * 0.92 * masse_totale
masse_max = 1.05 * 1.08 * masse_totale
volume_majorant = 1.05 * volume_capture
capacites = np.array([1800., 2000., 2200.])
choix = capacites[capacites >= volume_majorant]
if choix.size == 0:
    raise ValueError("Aucune capacité proposée n'est suffisante.")
print(f"Date de capture de 80 %      = {temps_capture:.6f} h")
print(f"Volume nominal à stocker     = {volume_capture:.3f} m³")
print(f"Part du volume intercepté    = {volume_capture/volume_total:.6%}")
print(f"Masse avec biais communs     = [{masse_min:.6f} ; {masse_max:.6f}] kg")
print(f"Volume majoré (+5 %)         = {volume_majorant:.3f} m³")
print(f"Bassin retenu                = {choix[0]:.0f} m³")
