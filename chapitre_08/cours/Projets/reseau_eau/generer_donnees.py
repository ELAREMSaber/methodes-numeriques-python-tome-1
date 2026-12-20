# Chapitre 8
# Projet 3 : Pression dans un réseau d'eau

from __future__ import annotations

import csv
from pathlib import Path


def main() -> None:
    dossier = Path(__file__).resolve().parent

    # amont, aval, longueur (m), diamètre (m), facteur de Darcy
    conduites = [
        (0, 1, 500, 0.150, 0.025),
        (0, 2, 650, 0.140, 0.027),
        (1, 2, 200, 0.100, 0.025),
        (1, 3, 350, 0.125, 0.025),
        (2, 3, 250, 0.125, 0.025),
    ]

    # nœud, altitude (m), demande (L/s)
    demandes = [
        (1, 5, 12),
        (2, 8, 10),
        (3, 3, 15),
    ]

    noeuds = {0, 1, 2, 3}
    if any(a not in noeuds or b not in noeuds or a == b
           for a, b, *_ in conduites):
        raise ValueError("Une conduite possède des extrémités invalides.")
    if any(longueur <= 0 or diametre <= 0 or facteur <= 0
           for _, _, longueur, diametre, facteur in conduites):
        raise ValueError("Les paramètres des conduites doivent être positifs.")
    if {n for n, *_ in demandes} != {1, 2, 3}:
        raise ValueError("Les demandes doivent décrire les nœuds 1, 2 et 3.")

    with (dossier / "conduites.csv").open(
        "w", encoding="utf-8", newline=""
    ) as fichier:
        ecriture = csv.writer(fichier, lineterminator="\n")
        ecriture.writerow([
            "amont", "aval", "longueur_m", "diametre_m", "f_Darcy"
        ])
        for a, b, longueur, diametre, facteur in conduites:
            ecriture.writerow([
                str(a), str(b), str(longueur),
                f"{diametre:.3f}", f"{facteur:.3f}",
            ])

    with (dossier / "demandes.csv").open(
        "w", encoding="utf-8", newline=""
    ) as fichier:
        ecriture = csv.writer(fichier, lineterminator="\n")
        ecriture.writerow(["noeud", "altitude_m", "demande_L_s"])
        for noeud, altitude, demande in demandes:
            ecriture.writerow([str(noeud), str(altitude), str(demande)])

    print("Fichiers écrits : conduites.csv, demandes.csv")


if __name__ == "__main__":
    main()
