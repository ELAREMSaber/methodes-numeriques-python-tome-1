# Méthodes numériques avec Python

## Tome I · Les bases

**Saber EL AREM** · Eternal Wisdom Press

[Retrouver un script par son numéro ou sa page](INDEX.md)

Le numéro du script et celui de l’exercice sont parfois différents. Par exemple, le [script 3.21](chapitre_03/solutions/script_03_21_ex_03_15_bassins_newton.py) de la page 109 traite l’exercice 3.15. Son nom, `script_03_21_ex_03_15_bassins_newton.py`, permet de le retrouver avec l’un ou l’autre numéro.

Pour partir d’un exercice, ouvrir le chapitre correspondant. Le tableau des exercices donne les pages de l’énoncé et de la solution, avec un lien vers le programme lorsqu’il en existe un. Les numéros de page sont ceux qui figurent au bas des pages du livre.

| Index du chapitre | Exemples et données | Corrigés |
| --- | --- | --- |
| [Chapitre 1 · Python pour le calcul scientifique](chapitre_01/README.md) | [Cours](chapitre_01/cours/) | [Solutions](chapitre_01/solutions/) |
| [Chapitre 2 · Erreurs et nombres flottants](chapitre_02/README.md) | [Cours](chapitre_02/cours/) | [Solutions](chapitre_02/solutions/) |
| [Chapitre 3 · Équations non linéaires](chapitre_03/README.md) | [Cours](chapitre_03/cours/) | [Solutions](chapitre_03/solutions/) |
| [Chapitre 4 · Systèmes linéaires](chapitre_04/README.md) | [Cours](chapitre_04/cours/) | [Solutions](chapitre_04/solutions/) |
| [Chapitre 5 · Interpolation et approximation](chapitre_05/README.md) | [Cours](chapitre_05/cours/) | [Solutions](chapitre_05/solutions/) |
| [Chapitre 6 · Dérivation et intégration](chapitre_06/README.md) | [Cours](chapitre_06/cours/) | [Solutions](chapitre_06/solutions/) |
| [Chapitre 7 · Équations différentielles](chapitre_07/README.md) | [Cours](chapitre_07/cours/) | [Solutions](chapitre_07/solutions/) |
| [Chapitre 8 · Quatre projets de synthèse](chapitre_08/README.md) | [Cours](chapitre_08/cours/) | [Solutions](chapitre_08/solutions/) |
| [Annexe B · Outils Python scientifiques](annexe_B/README.md) | [Cours](annexe_B/cours/) | · |

## Exécuter un premier calcul

Décompresser l’ensemble du dépôt. Dans un terminal ouvert à sa racine, créer un environnement avec Python 3.12.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

Sous Windows, dans PowerShell, utiliser `py -3.12 -m venv .venv` puis `.\.venv\Scripts\Activate.ps1`. Une fois l’environnement actif, installer les bibliothèques et lancer la dichotomie du chapitre 3.

```bash
python -m pip install -r requirements.txt
python chapitre_03/cours/script_03_01_dichotomie.py
```

La première ligne doit donner `x = 0.739085133246`. Le script distingue la borne d’erreur sur la racine du résidu de l’équation.

## Utiliser les fichiers

- Dans `cours`, les fichiers `script_` reprennent les exemples et les missions. Les fichiers `exercice_` contiennent le code des énoncés. Celui de l’exercice 1.7 comporte une erreur à diagnostiquer.
- Dans `solutions`, les noms comportant `_ex_` renvoient à un exercice. Les scripts `solution_` reprennent les extraits sans numéro de script. Au chapitre 8, chaque dossier de projet contient son propre `solution.py` et ses résultats de référence.
- Certains exemples définissent uniquement des fonctions ou des variables. Leur exécution peut se terminer sans affichage. Pour explorer ces objets, exécuter le fichier avec `python -i` suivi de son chemin. Conserver les modules voisins et les sous-dossiers de données.
- Les programmes `figure_` et `figures_` des chapitres 1 à 7 écrivent leurs tracés dans `Figures/` à la racine du dépôt. Les figures du chapitre 8 sont enregistrées dans le dossier du projet concerné. Les fichiers de sortie de même nom sont remplacés.

Les calculs ont été exécutés sous Linux avec Python 3.12.16 et les versions consignées dans [requirements.txt](requirements.txt). Selon le processeur et les bibliothèques numériques, les dernières décimales, les compteurs d’itérations et les temps de calcul peuvent varier.
