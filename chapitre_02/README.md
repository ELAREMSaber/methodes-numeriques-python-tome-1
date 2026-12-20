# Chapitre 2 · Erreurs et nombres flottants

[Sommaire](../README.md) · [Index général](../INDEX.md) · [Cours](cours/) · [Solutions](solutions/)

## Cours

| Script | Page(s) | Exercice | Objet |
| --- | --- | --- | --- |
| [2.1](cours/script_02_01_periode_pendule.py) | 28 | · | Incertitude sur la période d’un pendule |
| [2.2](cours/script_02_02_erreur_derivation.py) | 32 | · | Différence avant, discrétisation et arrondi |
| [2.3](cours/script_02_03_reperes_binary64.py) | 37 | · | Repères numériques du format binary64 |
| [2.4](cours/script_02_04_ordre_sommation.py) | 38 | · | Effet de l’ordre de sommation |
| [2.5](cours/script_02_05_somme_kahan.py) | 39 | · | Algorithme de sommation compensée de Kahan |
| [2.6](cours/script_02_06_annulation_cosinus.py) | 43 | · | Calcul direct et calcul stable de (1 − cos x)/x² |
| [2.7](cours/script_02_07_racines_trinome.py) | 44 | · | Racines d’un trinôme, deux formulations |
| [2.8](cours/script_02_08_logsumexp.py) | 45 | · | Calcul stable de log-sum-exp |
| [2.9](cours/script_02_09_residu_nul.py) | 46 | · | Un résidu annulé par l’arrondi |
| [2.10](cours/script_02_10_stagnation_babylone.py) | 46 | · | Stagnation de l’itération de Babylone |
| [2.11](cours/script_02_11_mission_precision_thermique.py) | 49 | · | Mission 2, budget de précision thermique |

## Corrigés

| Script | Page(s) | Exercice | Objet |
| --- | --- | --- | --- |
| [2.12](solutions/script_02_12_ex_02_03_epsilon_machine.py) | 54 | 2.3 | Epsilon machine et unité d’arrondi |
| [2.13](solutions/script_02_13_ex_02_04_sous_normaux.py) | 55 | 2.4 | Zone normalisée et zone sous-normale |
| [2.14](solutions/script_02_14_ex_02_05_granularite.py) | 55 | 2.5 | Granularité locale sur plusieurs échelles |
| [2.15](solutions/script_02_15_ex_02_06_non_associativite.py) | 56 | 2.6 | Non-associativité de l’addition flottante |
| [2.16](solutions/script_02_16_ex_02_07_absorption.py) | 56 | 2.7 | Ordre de sommation et absorption |
| [2.17](solutions/script_02_17_ex_02_08_somme_kahan.py) | 57 | 2.8 | Sommation compensée de Kahan |
| [2.18](solutions/script_02_18_ex_02_09_annulation_cosinus.py) | 58 | 2.9 | Annulation et stabilité du calcul de (1 − cos x)/x² |
| [2.19](solutions/script_02_19_ex_02_09_limite_cosinus.py) | 59 | 2.9 | Écart de (1 − cos x)/x² à sa limite |
| [2.20](solutions/script_02_20_ex_02_10_trinome_residus.py) | 59 | 2.10 | Racines d’un trinôme et résidus normalisés |
| [2.21](solutions/script_02_21_ex_02_11_exponentielle.py) | 60 | 2.11 | Dépassement de capacité et sous-flux de l’exponentielle |
| [2.22](solutions/script_02_22_ex_02_12_logsumexp.py) | 60 | 2.12 | Renormalisation et log-sum-exp |
| [2.23](solutions/script_02_23_ex_02_13_critere_mixte.py) | 61 | 2.13 | Critère absolu–relatif |
| [2.24](solutions/script_02_24_ex_02_14_stagnation.py) | 61 | 2.14 | Babylone, tolérance et stagnation |
| [2.25](solutions/script_02_25_ex_02_15_sous_relaxation.py) | 62 | 2.15 | Sous-relaxation, incrément et résidu |

## Extraits sans numéro

| Repère | Page | Extrait sans numéro de script |
| --- | --- | --- |
| [§ 2.3.2](cours/section_02_03_02_erreur_arriere_racine.py) | 34 | Erreur arrière sur une racine carrée |

## Exercices

| Exercice | Objet | Énoncé p. | Solution p. | Code du corrigé |
| --- | --- | --- | --- | --- |
| 2.1 | Identifier et contrôler une erreur | 51 | 54 | Dans le livre |
| 2.2 | Conditionnement du profil thermique | 51 | 54 | Dans le livre |
| 2.3 | Epsilon machine et unité d’arrondi | 51 | 54 | [2.12](solutions/script_02_12_ex_02_03_epsilon_machine.py) |
| 2.4 | Flottants au voisinage de zéro | 51 | 55 | [2.13](solutions/script_02_13_ex_02_04_sous_normaux.py) |
| 2.5 | Mesurer la granularité locale | 51 | 55 | [2.14](solutions/script_02_14_ex_02_05_granularite.py) |
| 2.6 | Non-associativité de l’addition | 52 | 56 | [2.15](solutions/script_02_15_ex_02_06_non_associativite.py) |
| 2.7 | Absorption et ordre de sommation | 52 | 56 | [2.16](solutions/script_02_16_ex_02_07_absorption.py) |
| 2.8 | Comparer les méthodes de sommation | 52 | 57 | [2.17](solutions/script_02_17_ex_02_08_somme_kahan.py) |
| 2.9 | Éviter l’annulation catastrophique | 52 | 57 | [2.18](solutions/script_02_18_ex_02_09_annulation_cosinus.py), [2.19](solutions/script_02_19_ex_02_09_limite_cosinus.py) |
| 2.10 | Calculer les racines d’un trinôme | 52 | 59 | [2.20](solutions/script_02_20_ex_02_10_trinome_residus.py) |
| 2.11 | Exponentielle et limites des flottants | 53 | 60 | [2.21](solutions/script_02_21_ex_02_11_exponentielle.py) |
| 2.12 | Calculer une somme d’exponentielles | 53 | 60 | [2.22](solutions/script_02_22_ex_02_12_logsumexp.py) |
| 2.13 | Combiner deux tolérances | 53 | 61 | [2.23](solutions/script_02_23_ex_02_13_critere_mixte.py) |
| 2.14 | Stagnation de l’itération de Babylone | 53 | 61 | [2.24](solutions/script_02_24_ex_02_14_stagnation.py) |
| 2.15 | Incrément et résidu | 53 | 62 | [2.25](solutions/script_02_25_ex_02_15_sous_relaxation.py) |

## Fichiers complémentaires

| Fichier | Dossier | Objet |
| --- | --- | --- |
| [figures_02_01_a_03.py](cours/figures_02_01_a_03.py) | cours | Figures 2.1 à 2.3 |
