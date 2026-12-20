# Chapitre 8
# Projet 1 : Modéliser un réseau thermique

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np


def temperature(x: np.ndarray | float, ell: float,
                t_amb: float, t_src: float) -> np.ndarray | float:
    """Profil exponentiel utilisé pour construire les données synthétiques."""
    return t_amb + (t_src - t_amb) * np.exp(-np.asarray(x) / ell)


def main() -> None:
    dossier = Path(__file__).resolve().parent

    # Point distinct utilisé pour identifier ell avec les températures nominales.
    t_amb_nominal = 22.0       # degC
    t_src_nominal = 78.0       # degC
    x_identification = 0.30    # m
    t_identification = 30.6000 # degC
    borne_temperature = 0.20   # K

    ell = -x_identification / np.log(
        (t_identification - t_amb_nominal)
        / (t_src_nominal - t_amb_nominal)
    )

    # Cinq points de calibration et un point réservé au contrôle.
    positions = np.array([0.05, 0.10, 0.18, 0.26, 0.36, 0.48])
    ecarts_imposes = np.array([0.10, -0.12, 0.08, 0.18, -0.10, 0.04])
    temperatures = temperature(
        positions, ell, t_amb_nominal, t_src_nominal
    ) + ecarts_imposes

    if np.max(np.abs(ecarts_imposes)) > borne_temperature:
        raise ValueError("Un écart imposé dépasse la borne de température.")
    if not np.all(np.diff(positions) > 0.0):
        raise ValueError("Les positions doivent être strictement croissantes.")

    with (dossier / "identification.csv").open(
        "w", encoding="utf-8", newline=""
    ) as fichier:
        ecriture = csv.writer(fichier, lineterminator="\n")
        ecriture.writerow([
            "position_m", "temperature_degC", "borne_temperature_K"
        ])
        ecriture.writerow([
            f"{x_identification:.2f}",
            f"{t_identification:.4f}",
            f"{borne_temperature:.2f}",
        ])

    with (dossier / "profil_mesure.csv").open(
        "w", encoding="utf-8", newline=""
    ) as fichier:
        ecriture = csv.writer(fichier, lineterminator="\n")
        ecriture.writerow(["position_m", "temperature_degC"])
        for x, valeur in zip(positions, temperatures):
            ecriture.writerow([f"{x:.2f}", f"{valeur:.4f}"])

    print(f"Longueur de référence ell = {ell:.12f} m")
    print("Fichiers écrits : identification.csv, profil_mesure.csv")


if __name__ == "__main__":
    main()
