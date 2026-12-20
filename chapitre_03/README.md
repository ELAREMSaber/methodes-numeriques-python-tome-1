# Chapitre 3 · Équations non linéaires

[Sommaire](../README.md) · [Index général](../INDEX.md) · [Cours](cours/) · [Solutions](solutions/)

## Cours

| Script | Page(s) | Exercice | Objet |
| --- | --- | --- | --- |
| [3.1](cours/script_03_01_dichotomie.py) | 73 | · | Dichotomie et borne d’erreur |
| [3.2](cours/script_03_02_illinois.py) | 76–77 | · | Fausse position et correction d’Illinois |
| [3.3](cours/script_03_03_encadrement_scipy.py) | 78 | · | Méthodes encadrées de SciPy |
| [3.4](cours/script_03_04_point_fixe.py) | 79 | · | Point fixe et borne de contraction |
| [3.5](cours/script_03_05_secante.py) | 81 | · | Méthode de la sécante |
| [3.6](cours/script_03_06_newton_scalaire.py) | 83 | · | Méthode de Newton scalaire |
| [3.7](cours/script_03_07_cycle_newton.py) | 84 | · | Newton peut entrer dans un cycle |
| [3.8](cours/script_03_08_newton_encadre.py) | 86–87 | · | Newton sécurisé par dichotomie |
| [3.9](cours/script_03_09_ressort.py) | 88 | · | Équilibre et vérification du ressort |
| [3.10](cours/script_03_10_ordre_quadratique.py) | 89 | · | Rapport quadratique sur une racine connue |
| [3.11](cours/script_03_11_newton_vectoriel.py) | 94 | · | Algorithme de Newton vectoriel |
| [3.12](cours/script_03_12_cercle_droite.py) | 95 | · | Newton sur le système cercle–droite |
| [3.13](cours/script_03_13_jacobienne_differences.py) | 97 | · | Jacobienne par différences finies avant |
| [3.14](cours/script_03_14_systeme_scipy.py) | 98 | · | SciPy, résolution et contrôle |
| [3.15](cours/script_03_15_mission_identification.py) | 100 | · | Identification thermique et contrôle en un autre point |
| [3.16](cours/script_03_16_incertitude_thermique.py) | 101 | · | Encadrement du paramètre thermique |

## Corrigés

| Script | Page(s) | Exercice | Objet |
| --- | --- | --- | --- |
| [3.17](solutions/script_03_17_ex_03_05_secante.py) | 106 | 3.5 | Sécante sur exp(x) − 2 = 0 |
| [3.18](solutions/script_03_18_ex_03_07_newton_arctangente.py) | 107 | 3.7 | Deux pas de Newton non amorti |
| [3.19](solutions/script_03_19_ex_03_08_cout_methodes.py) | 107 | 3.8 | Coût des méthodes et appels à f et à f′ |
| [3.20](solutions/script_03_20_ex_03_14_jacobienne_singuliere.py) | 109 | 3.14 | Détecter une jacobienne singulière |
| [3.21](solutions/script_03_21_ex_03_15_bassins_newton.py) | 109–110 | 3.15 | Bassins de Newton pour z³ − 1 |
| [3.22](solutions/script_03_22_ex_03_16_deux_solutions.py) | 111 | 3.16 | Deux solutions en dimension trois |
| [3.23](solutions/script_03_23_ex_03_17_statuts_scipy.py) | 111 | 3.17 | Statuts et corrections dans SciPy |
| [3.24](solutions/script_03_24_ex_03_18_appels_f_et_derivee.py) | 112 | 3.18 | Comptage séparé des appels à f et à f′ |
| [3.25](solutions/script_03_25_ex_03_19_erreur_aux_arrets.py) | 112 | 3.19 | Erreur aux deux rangs d’arrêt |
| [3.26](solutions/script_03_26_ex_03_20_stagnation.py) | 113 | 3.20 | Correction non nulle et incrément nul |
| [3.27](solutions/script_03_27_ex_03_21_pas_jacobienne.py) | 113–114 | 3.21 | Newton et pas de différences finies |
| [3.28](solutions/script_03_28_ex_03_22_newton_amorti.py) | 114–115 | 3.22 | Newton amorti par la règle d’Armijo |
| [3.29](solutions/script_03_29_ex_03_23_levenberg_marquardt.py) | 115 | 3.23 | Levenberg–Marquardt, arrêt sans racine |
| [3.30](solutions/script_03_30_ex_03_24_journal_newton.py) | 116 | 3.24 | Journal de Newton vectoriel |

## Extraits sans numéro

| Repère | Page | Extrait sans numéro de script |
| --- | --- | --- |
| [§ 3.2.4](cours/section_03_02_04_fausse_position.py) | 76 | Méthode de la fausse position |

## Exercices

| Exercice | Objet | Énoncé p. | Solution p. | Code du corrigé |
| --- | --- | --- | --- | --- |
| 3.1 | Localiser une racine | 103 | 105 | Dans le livre |
| 3.2 | Compter les réductions de dichotomie | 103 | 105 | Dans le livre |
| 3.3 | Fausse position et correction d’Illinois | 103 | 105 | Dans le livre |
| 3.4 | Un incrément peut-il borner l’erreur ? | 103 | 106 | Dans le livre |
| 3.5 | Sécante et vérification indépendante | 103 | 106 | [3.17](solutions/script_03_17_ex_03_05_secante.py) |
| 3.6 | Racine simple, racine multiple | 103 | 106 | Dans le livre |
| 3.7 | Newton loin de la racine | 103 | 106 | [3.18](solutions/script_03_18_ex_03_07_newton_arctangente.py) |
| 3.8 | Comparer à précision contrôlée | 103 | 107 | [3.19](solutions/script_03_19_ex_03_08_cout_methodes.py) |
| 3.9 | Normes et unités | 103 | 108 | Dans le livre |
| 3.10 | Linéarisation et régularité | 103 | 108 | Dans le livre |
| 3.11 | Invariance du pas de Newton | 104 | 108 | Dans le livre |
| 3.12 | Différences finies et choix du pas | 104 | 108 | Dans le livre |
| 3.13 | Direction de descente et pas complet | 104 | 108 | Dans le livre |
| 3.14 | Deux bassins d’attraction explicites | 104 | 109 | [3.20](solutions/script_03_20_ex_03_14_jacobienne_singuliere.py) |
| 3.15 | Bassins d’attraction de z³ − 1 | 104 | 109 | [3.21](solutions/script_03_21_ex_03_15_bassins_newton.py) |
| 3.16 | Trois inconnues, deux solutions | 104 | 110 | [3.22](solutions/script_03_22_ex_03_16_deux_solutions.py) |
| 3.17 | SciPy et correction finale | 104 | 111 | [3.23](solutions/script_03_23_ex_03_17_statuts_scipy.py) |
| 3.18 | Instrumenter le coût d’un solveur | 104 | 112 | [3.24](solutions/script_03_24_ex_03_18_appels_f_et_derivee.py) |
| 3.19 | Deux critères sur une racine triple | 104 | 112 | [3.25](solutions/script_03_25_ex_03_19_erreur_aux_arrets.py) |
| 3.20 | Une correction sans effet | 104 | 113 | [3.26](solutions/script_03_26_ex_03_20_stagnation.py) |
| 3.21 | Jacobienne analytique ou numérique | 105 | 113 | [3.27](solutions/script_03_27_ex_03_21_pas_jacobienne.py) |
| 3.22 | Effet de l’amortissement | 105 | 114 | [3.28](solutions/script_03_28_ex_03_22_newton_amorti.py) |
| 3.23 | Un succès qui n’est pas une racine | 105 | 115 | [3.29](solutions/script_03_29_ex_03_23_levenberg_marquardt.py) |
| 3.24 | Un journal cohérent | 105 | 116 | [3.30](solutions/script_03_30_ex_03_24_journal_newton.py) |

## Fichiers complémentaires

| Fichier | Dossier | Objet |
| --- | --- | --- |
| [controle_03_15_identification.py](cours/controle_03_15_identification.py) | cours | Script 3.15. Comparer la racine à la solution analytique pour deux tolérances |
| [figure_03_01_illinois.py](cours/figure_03_01_illinois.py) | cours | Figure 3.1, fausse position et méthode d’Illinois |
| [figure_03_02_newton.py](cours/figure_03_02_newton.py) | cours | Figure 3.2 |
| [figure_03_03_bassins.py](solutions/figure_03_03_bassins.py) | solutions | Figure 3.3, bassins de Newton du script 3.21 |
