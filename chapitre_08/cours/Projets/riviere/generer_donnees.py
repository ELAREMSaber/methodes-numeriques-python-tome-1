# Chapitre 8
# Projet 2 : Dimensionner un bassin de capture

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np


def main() -> None:
    dossier = Path(__file__).resolve().parent

    # Instants irréguliers du scénario synthétique, en heures.
    temps = np.array([
        0.00, 0.25, 0.50, 0.75, 1.00, 1.50,
        2.00, 2.50, 3.00, 4.00, 5.00, 6.00,
    ])

    # Hydrogramme et pollutogramme prescrits aux mêmes instants.
    debit = np.array([
        0.040, 0.070, 0.150, 0.250, 0.320, 0.380,
        0.300, 0.220, 0.160, 0.100, 0.060, 0.040,
    ])
    concentration = np.array([
        12.0, 45.0, 90.0, 110.0, 95.0, 70.0,
        48.0, 34.0, 25.0, 18.0, 14.0, 12.0,
    ])

    if not (temps.shape == debit.shape == concentration.shape):
        raise ValueError("Les trois séries doivent avoir la même longueur.")
    if np.any(np.diff(temps) <= 0.0):
        raise ValueError("Les instants doivent être strictement croissants.")
    if np.any(debit <= 0.0) or np.any(concentration <= 0.0):
        raise ValueError("Débit et concentration doivent rester positifs.")

    with (dossier / "mesures_rejet.csv").open(
        "w", encoding="utf-8", newline=""
    ) as fichier:
        ecriture = csv.writer(fichier, lineterminator="\n")
        ecriture.writerow([
            "temps_h", "debit_m3_s", "concentration_mg_L"
        ])
        for t, q, c in zip(temps, debit, concentration):
            ecriture.writerow([f"{t:.2f}", f"{q:.3f}", f"{c:.1f}"])

    print("Fichier écrit : mesures_rejet.csv")


if __name__ == "__main__":
    main()
