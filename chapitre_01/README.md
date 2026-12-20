# Chapitre 1 · Python pour le calcul scientifique

[Sommaire](../README.md) · [Index général](../INDEX.md) · [Cours](cours/) · [Solutions](solutions/)

Le [programme de l’énoncé 1.7](cours/exercice_01_07_a_corriger_decharge.py) contient l’erreur à diagnostiquer. Les scripts 1.14 et 1.15 accompagnent la solution.

## Cours

| Script | Page(s) | Exercice | Objet |
| --- | --- | --- | --- |
| [1.1](cours/script_01_01_modele_thermique.py) | 4 | · | Structure d’un script de calcul thermique |
| [1.2](cours/script_01_02_reqm_boucle.py) | 5 | · | Calcul pas à pas de la REQM avec une boucle |
| [1.3](cours/script_01_03_tableau_positions.py) | 6 | · | Création et propriétés du tableau des positions |
| [1.4](cours/script_01_04_masque_booleen.py) | 6 | · | Indexation et sélection par masque booléen |
| [1.5](cours/script_01_05_modele_vectorise.py) | 7 | · | Évaluation vectorisée du modèle thermique |
| [1.6](cours/script_01_06_reqm_et_maximum.py) | 7 | · | REQM et écart maximal avec NumPy |
| [1.7](cours/script_01_07_corrections_capteurs.py) | 8 | · | Corrections par capteur et par essai |
| [1.8](cours/script_01_08_trace_profil.py) | 9 | · | Tracé du profil de température |
| [1.9](cours/script_01_09_controle_donnees.py) | 10 | · | Contrôles élémentaires sur deux séries associées |
| [1.10](cours/script_01_10_profil_de_reference.py) | 11 | · | Contrôle du profil en deux positions |
| [1.11](cours/script_01_11_bruit_reproductible.py) | 11 | · | Génération reproductible d’un bruit simulé |
| [1.12](cours/script_01_12_mission_thermique.py) | 12 | · | Mission 1, diagnostic à mesures fixées |

## Corrigés

| Script | Page(s) | Exercice | Objet |
| --- | --- | --- | --- |
| [1.13](solutions/script_01_13_ex_01_06_corrections_broadcasting.py) | 19–20 | 1.6 | Application de deux corrections par broadcasting |
| [1.14](solutions/script_01_14_ex_01_07_decharge_diagnostic.py) | 20–21 | 1.7 | Diagnostic de la décharge d’un condensateur |
| [1.15](solutions/script_01_15_ex_01_07_decharge_figure.py) | 21 | 1.7 | Représentation du modèle et des écarts de tension |
| [1.16](solutions/script_01_16_ex_01_08_vibration_diagnostic.py) | 22 | 1.8 | Diagnostics du signal vibratoire |
| [1.17](solutions/script_01_17_ex_01_08_vibration_figure.py) | 23 | 1.8 | Signal simulé et écarts au modèle |

## Extraits sans numéro

| Repère | Page | Extrait sans numéro de script |
| --- | --- | --- |
| [Exercice 1.1](cours/exercice_01_01_tableau_et_indexation.py) | 13 | Tableau et indexation |
| [Exercice 1.1](cours/exercice_01_01_vues_et_copies.py) | 13 | Vues et copies d’un tableau |
| [Exercice 1.4](cours/exercice_01_04_temperatures_non_finies.py) | 14 | Températures non finies |
| [Exercice 1.5](cours/exercice_01_05_effet_de_bord.py) | 15 | Modification d’une vue |
| [Exercice 1.6](cours/exercice_01_06_broadcasting_donnees.py) | 15 | Mesures et paramètres de correction |
| [Exercice 1.6](cours/exercice_01_06_broadcasting_calcul.py) | 15 | Calcul par broadcasting |
| [Exercice 1.7 (énoncé)](cours/exercice_01_07_a_corriger_decharge.py) | 16 | Décharge d’un condensateur, script à corriger |
| [Solution 1.1](solutions/solution_01_01_tableau_vues_copies.py) | 17 | Indexation, vues et copies |
| [Solution 1.2](solutions/solution_01_02_maillage.py) | 17 | Maillage uniforme |
| [Solution 1.3](solutions/solution_01_03_traction.py) | 18 | Traction et conversion des unités |
| [Solution 1.4](solutions/solution_01_04_selection.py) | 18 | Sélection des températures valides |
| [Solution 1.5](solutions/solution_01_05_copie.py) | 19 | Copie indépendante d’un tableau |

## Exercices

| Exercice | Objet | Énoncé p. | Solution p. | Code du corrigé |
| --- | --- | --- | --- | --- |
| 1.1 | Comprendre un tableau | 13 | 16 | [Extrait](solutions/solution_01_01_tableau_vues_copies.py) |
| 1.2 | Construire un maillage | 14 | 17 | [Extrait](solutions/solution_01_02_maillage.py) |
| 1.3 | Vectoriser une loi physique | 14 | 17 | [Extrait](solutions/solution_01_03_traction.py) |
| 1.4 | Sélectionner des mesures | 14 | 18 | [Extrait](solutions/solution_01_04_selection.py) |
| 1.5 | Comprendre un effet de bord | 15 | 19 | [Extrait](solutions/solution_01_05_copie.py) |
| 1.6 | Interpréter un broadcasting | 15 | 19 | [1.13](solutions/script_01_13_ex_01_06_corrections_broadcasting.py) |
| 1.7 | Diagnostiquer un script | 15 | 20 | [1.14](solutions/script_01_14_ex_01_07_decharge_diagnostic.py), [1.15](solutions/script_01_15_ex_01_07_decharge_figure.py) |
| 1.8 | Mini-mission, vibration mesurée | 16 | 22 | [1.16](solutions/script_01_16_ex_01_08_vibration_diagnostic.py), [1.17](solutions/script_01_17_ex_01_08_vibration_figure.py) |

## Fichiers complémentaires

| Fichier | Dossier | Objet |
| --- | --- | --- |
| [figures_01_02_et_03.py](cours/figures_01_02_et_03.py) | cours | Figures 1.2 et 1.3 |
| [figures_01_04_et_05.py](solutions/figures_01_04_et_05.py) | solutions | Figures 1.4 et 1.5 |
