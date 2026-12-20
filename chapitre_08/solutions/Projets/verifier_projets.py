# Chapitre 8 – Vérification des quatre projets

from pathlib import Path
from tempfile import TemporaryDirectory
import shutil
import subprocess
import sys


def main():
    solutions = Path(__file__).resolve().parent
    cours = solutions.parents[1] / "cours" / "Projets"
    projets = ("thermique", "riviere", "reseau_eau", "poutre")
    with TemporaryDirectory() as temporaire:
        copie = Path(temporaire) / "Projets"
        shutil.copytree(cours, copie, ignore=shutil.ignore_patterns("*.csv"))
        subprocess.run([sys.executable, "generer_donnees.py"], cwd=copie, check=True)
        for i, nom in enumerate(projets, 1):
            print(f"\nProjet P{i} ({nom})", flush=True)
            mesures = sorted((copie / nom).glob("*.csv"))
            if not mesures:
                raise RuntimeError(f"Aucune donnée produite pour {nom}.")
            for csv in mesures:
                for racine in (cours, solutions):
                    fichier = racine / nom / csv.name
                    if fichier.read_bytes() != csv.read_bytes():
                        raise ValueError(f"Données différentes dans {fichier}.")
            subprocess.run([sys.executable, "solution.py"],
                           cwd=solutions / nom, check=True)
    print("\nDonnées reproduites à l’identique et quatre corrigés exécutés.")


if __name__ == "__main__":
    main()
