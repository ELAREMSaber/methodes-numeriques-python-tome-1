# Chapitre 4 – Script 4.17

import numpy as np
from scipy import linalg

ell = 0.160120454  # m
x_cal = np.array([0.05, 0.10, 0.18, 0.26, 0.36])
t_cal = np.array([63.0801, 51.8687, 40.2759, 33.2205, 27.8124])
x_ctrl, t_ctrl = 0.40, 26.6454

def matrice_modele(x, ell):
    alpha = np.exp(-np.asarray(x) / ell)
    return np.column_stack([1.0 - alpha, alpha])

# 1. Calibrer T_amb et T_src par moindres carrés.
A = matrice_modele(x_cal, ell)
theta, _, rang, sigma = np.linalg.lstsq(A, t_cal, rcond=None)
r = t_cal - A @ theta

# 2. Vérifier rang, conditionnement et optimalité numérique.
denom = sigma[0] * np.linalg.norm(r)
omega = np.linalg.norm(A.T @ r) / denom if denom != 0.0 else 0.0

# 3. Contrôler la prédiction sur la mesure réservée.
A_ctrl = matrice_modele([x_ctrl], ell)
t_pred = (A_ctrl @ theta)[0]
print(f"T_amb = {theta[0]:.4f} °C, T_src = {theta[1]:.4f} °C")
print(f"rang = {rang}, cond_2(A) = {sigma[0]/sigma[-1]:.3f}")
print(f"REQM = {np.linalg.norm(r)/np.sqrt(r.size):.4f} °C, "
      f"max|r| = {np.max(np.abs(r)):.4f} °C")
print(f"omega = {omega:.3e}")
print(f"Contrôle : T_pred = {t_pred:.4f} °C, écart = {t_ctrl-t_pred:+.4f} K")

# 4. Propager une même borne sur les températures mesurées.
Q, R = np.linalg.qr(A, mode="reduced")
B = linalg.solve_triangular(R, Q.T)  # pseudo-inverse
gains = np.sum(np.abs(B), axis=1)
gain_ctrl = np.sum(np.abs(A_ctrl @ B))
print(f"gains absolus : T_amb={gains[0]:.3f}, T_src={gains[1]:.3f}, "
      f"contrôle={gain_ctrl:.3f}")

# 5. Garder les cinq mesures et faire varier la longueur imposée.
for T in (30.4, 30.8):
    ell_test = -0.30 / np.log((T - 22) / 56)
    A_test = matrice_modele(x_cal, ell_test)
    amb, src = np.linalg.lstsq(A_test, t_cal, rcond=None)[0]
    print(f"ell = {ell_test:.6f} m, T_amb = {amb:.4f} °C, "
          f"T_src = {src:.4f} °C")
