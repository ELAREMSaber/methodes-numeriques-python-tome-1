# Chapitre 8 – Quatre projets de synthèse

from __future__ import annotations

from pathlib import Path
import runpy


def main() -> None:
    racine = Path(__file__).resolve().parent
    for nom in ("thermique", "riviere", "reseau_eau", "poutre"):
        print(f"\n--- Projet {nom} ---")
        runpy.run_path(
            str(racine / nom / "generer_donnees.py"),
            run_name="__main__",
        )
    print("\nLes six fichiers CSV ont été régénérés.")


if __name__ == "__main__":
    main()
