# Chapitre 8
# Projet 4 : Rigidité et charge d'une poutre

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np


GRAINE = 20261004


def fleche_exacte_mm(x: np.ndarray, q: float, e: float,
                     longueur: float, inertie: float) -> np.ndarray:
    """Flèche d'Euler-Bernoulli en millimètres, positive vers le bas."""
    valeur_m = q * x * (
        longueur**3 - 2.0 * longueur * x**2 + x**3
    ) / (24.0 * e * inertie)
    return 1000.0 * valeur_m


def main() -> None:
    dossier = Path(__file__).resolve().parent

    longueur = 1.0       # m
    largeur = 0.050      # m
    epaisseur = 0.008    # m
    module = 210e9       # Pa
    inertie = largeur * epaisseur**3 / 12.0
    charges = np.array([20.0, 40.0, 60.0])  # N/m
    positions = np.arange(0.10, 1.00, 0.10)
    borne_bruit = 0.012  # mm

    reference = np.column_stack([
        fleche_exacte_mm(positions, q, module, longueur, inertie)
        for q in charges
    ])

    # L'algorithme est nommé explicitement afin de ne pas dépendre du choix
    # futur du générateur par défaut de NumPy.
    rng = np.random.Generator(np.random.PCG64(GRAINE))
    perturbations = rng.uniform(
        -borne_bruit, borne_bruit, size=reference.shape
    )
    mesures = np.round(reference + perturbations, 6)

    if np.max(np.abs(mesures - reference)) >= borne_bruit:
        raise RuntimeError("Une perturbation atteint ou dépasse la borne.")

    with (dossier / "mesures_fleche.csv").open(
        "w", encoding="utf-8", newline=""
    ) as fichier:
        ecriture = csv.writer(fichier, lineterminator="\n")
        ecriture.writerow([
            "position_m", "fleche_20_mm", "fleche_40_mm", "fleche_60_mm"
        ])
        for x, ligne in zip(positions, mesures):
            ecriture.writerow([
                f"{x:.2f}", *(f"{valeur:.6f}" for valeur in ligne)
            ])

    print(f"Graine PCG64 : {GRAINE}")
    print("Fichier écrit : mesures_fleche.csv")


if __name__ == "__main__":
    main()
