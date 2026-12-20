# Chapitre 3 – Figure 3.3

from itertools import groupby
from pathlib import Path
from runpy import run_path


def rectangles(grille, bassins):
    """Réunir les cellules voisines de même classe sur chaque ligne."""
    couleur = {0: "bassinUn", 1: "bassinDeux", 2: "bassinTrois", -2: "white"}
    pas = grille[1] - grille[0]
    for y, ligne in zip(grille, bassins, strict=True):
        gauche = grille[0] - pas / 2
        for classe, groupe in groupby(ligne):
            droite = gauche + pas * sum(1 for _ in groupe)
            bas = f"({gauche:.4f},{y - pas/2:.4f})"
            haut = f"({droite:.4f},{y + pas/2:.4f})"
            yield rf"\plageBassin{{{couleur[classe]}}}{{{bas}}}{{{haut}}}"
            gauche = droite


if __name__ == "__main__":
    dossier = Path(__file__).resolve().parent
    calcul = run_path(str(dossier / "script_03_21_ex_03_15_bassins_newton.py"))
    lignes = rectangles(calcul["grille"], calcul["bassins"])
    destination = dossier.parents[1] / "Figures"
    destination.mkdir(exist_ok=True)
    with (destination / "bassins_newton.tex").open("w", encoding="utf-8") as fichier:
        for ligne in lignes:
            print(ligne, file=fichier)
