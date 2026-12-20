# Chapitre 7 · Équations différentielles

[Sommaire](../README.md) · [Index général](../INDEX.md) · [Cours](cours/) · [Solutions](solutions/)

Conserver `ch7_algorithmes.py` et `newton_chapitre3.py` dans les dossiers où ils sont fournis. Les programmes du cours et des solutions peuvent ainsi être exécutés séparément.

## Cours

| Script | Page(s) | Exercice | Objet |
| --- | --- | --- | --- |
| [7.1](cours/script_07_01_euler_explicite.py) | 280 | · | Algorithme d’Euler explicite |
| [7.2](cours/script_07_02_rk2_milieu_heun.py) | 281 | · | RK2, point milieu et Heun |
| [7.3](cours/script_07_03_rk4.py) | 283 | · | RK4, quatre évaluations par pas |
| [7.4](cours/script_07_04_precision_stabilite.py) | 286 | · | Méthodes explicites, précision et stabilité |
| [7.5](cours/script_07_05_euler_implicite_newton.py) | 292 | · | Euler implicite, résolution par Newton |
| [7.6](cours/script_07_06_euler_crank_nicolson.py) | 293 | · | Euler implicite et Crank–Nicolson avec SciPy |
| [7.7](cours/script_07_07_verification_implicites.py) | 294 | · | Erreur temporelle et résidu interne |
| [7.8](cours/script_07_08_raideur.py) | 295 | · | Euler implicite et Crank–Nicolson, raideur |
| [7.9](cours/script_07_09_multipas.py) | 303–304 | · | AB2, AB2–AM2 et BDF2 sur y′ = ay |
| [7.10](cours/script_07_10_derivee_solve_ivp.py) | 309 | · | Fonction dérivée pour solve_ivp |
| [7.11](cours/script_07_11_appel_solve_ivp.py) | 309 | · | Appel minimal à solve_ivp |
| [7.12](cours/script_07_12_lsoda.py) | 310 | · | LSODA, comparaison de deux interfaces |
| [7.13](cours/script_07_13_tolerances.py) | 312 | · | Tolérances adaptées à chaque composante |
| [7.14](cours/script_07_14_evenement.py) | 312 | · | Arrêt au franchissement descendant d’un seuil |
| [7.15](cours/script_07_15_comparaison_solveurs.py) | 313 | · | Solveurs adaptatifs à tolérances identiques |
| [7.16](cours/script_07_16_rk4_et_solve_ivp.py) | 314–315 | · | RK4 et solve_ivp, erreur et coût |
| [7.17](cours/script_07_17_bilan_oscillateur.py) | 316 | · | Oscillateur amorti, bilan énergétique |
| [7.18](cours/script_07_18_reseau_thermique.py) | 317–318 | · | Réseau thermique raide, RK45 et BDF |
| [7.19](cours/script_07_19_reacteur.py) | 319 | · | Réacteur, positivité et conservation |
| [7.20](cours/script_07_20_sensibilite_couplage.py) | 320–321 | · | Couplage mécanique–thermique, sensibilité |
| [7.21](cours/script_07_21_mission_thermique.py) | 323–324 | · | Mission 7, transitoire et bilan thermique |

## Corrigés

| Script | Page(s) | Exercice | Objet |
| --- | --- | --- | --- |
| [7.22](solutions/script_07_22_ex_07_01_ordre_explicites.py) | 331 | 7.1 | Euler, RK2 et RK4, ordres observés |
| [7.23](solutions/script_07_23_ex_07_02_stabilite.py) | 332 | 7.2 | Euler, RK2 et RK4, limite de stabilité |
| [7.24](solutions/script_07_24_ex_07_03_cout_precision.py) | 333 | 7.3 | Euler, RK2 et RK4, erreur et coût |
| [7.25](solutions/script_07_25_ex_07_04_mode_dissipatif.py) | 334 | 7.4 | Cas dissipatif, facteurs d’amplification |
| [7.26](solutions/script_07_26_ex_07_05_energie_oscillateur.py) | 336 | 7.5 | Dérive d’énergie de l’oscillateur avec Euler et RK4 |
| [7.27](solutions/script_07_27_ex_07_06_euler_newton.py) | 337–338 | 7.6 | Euler implicite, tolérances de Newton |
| [7.28](solutions/script_07_28_ex_07_07_ordre_crank_nicolson.py) | 338–339 | 7.7 | Crank–Nicolson, ordre et tolérance de Newton |
| [7.29](solutions/script_07_29_ex_07_08_jacobiennes.py) | 340–341 | 7.8 | Newton, comparer deux jacobiennes |
| [7.30](solutions/script_07_30_ex_07_09_newton_amorti.py) | 341–342 | 7.9 | Newton, initialisation et amortissement |
| [7.31](solutions/script_07_31_ex_07_10_systeme_raide.py) | 342–343 | 7.10 | Système raide, stabilité, erreur et coût |
| [7.32](solutions/script_07_32_ex_07_12_van_der_pol.py) | 344 | 7.12 | Van der Pol, RK45 et Radau |
| [7.33](solutions/script_07_33_ex_07_13_dephasage_oscillateur.py) | 345 | 7.13 | Oscillateur, conservation de l’énergie |
| [7.34](solutions/script_07_34_ex_07_14_reference_non_lineaire.py) | 346 | 7.14 | EDO non linéaire, référence et ordres |
| [7.35](solutions/script_07_35_ex_07_16_non_regression.py) | 347 | 7.16 | Non-régression, test et témoin négatif |
| [7.36](solutions/script_07_36_ex_07_17_concentration_reacteur.py) | 348 | 7.17 | Réacteur, positivité et bilan de concentration |
| [7.37](solutions/script_07_37_ex_07_18_raideur_reseau.py) | 349 | 7.18 | Réseau thermique, effet de la raideur |
| [7.38](solutions/script_07_38_ex_07_19_sensibilite_pic_thermique.py) | 350 | 7.19 | Système couplé, sensibilité du pic thermique |
| [7.39](solutions/script_07_39_ex_07_20_rebonds.py) | 351–352 | 7.20 | Balle avec rebonds, événements et relances |

## Exercices

| Exercice | Objet | Énoncé p. | Solution p. | Code du corrigé |
| --- | --- | --- | --- | --- |
| 7.1 | Ordre observé sur une solution exacte | 326 | 331 | [7.22](solutions/script_07_22_ex_07_01_ordre_explicites.py) |
| 7.2 | Stabilité sur l’équation test | 326 | 332 | [7.23](solutions/script_07_23_ex_07_02_stabilite.py) |
| 7.3 | Coût et précision | 326 | 333 | [7.24](solutions/script_07_24_ex_07_03_cout_precision.py) |
| 7.4 | Précision et stabilité d’un mode dissipatif | 326 | 334 | [7.25](solutions/script_07_25_ex_07_04_mode_dissipatif.py) |
| 7.5 | Oscillateur harmonique et dérive d’énergie | 327 | 335 | [7.26](solutions/script_07_26_ex_07_05_energie_oscillateur.py) |
| 7.6 | Euler implicite et résolution non linéaire | 327 | 337 | [7.27](solutions/script_07_27_ex_07_06_euler_newton.py) |
| 7.7 | Ordre de Crank–Nicolson et tolérance de Newton | 327 | 338 | [7.28](solutions/script_07_28_ex_07_07_ordre_crank_nicolson.py) |
| 7.8 | Jacobienne analytique et différences finies | 327 | 340 | [7.29](solutions/script_07_29_ex_07_08_jacobiennes.py) |
| 7.9 | Initialisation et amortissement de Newton | 328 | 341 | [7.30](solutions/script_07_30_ex_07_09_newton_amorti.py) |
| 7.10 | Système raide linéaire à deux échelles | 328 | 342 | [7.31](solutions/script_07_31_ex_07_10_systeme_raide.py) |
| 7.11 | Diagnostic par pas imposé | 328 | 343 | Dans le livre |
| 7.12 | Van der Pol en régime raide | 328 | 344 | [7.32](solutions/script_07_32_ex_07_12_van_der_pol.py) |
| 7.13 | Crank–Nicolson, énergie et erreur de phase | 329 | 344 | [7.33](solutions/script_07_33_ex_07_13_dephasage_oscillateur.py) |
| 7.14 | Ordre observé et référence numérique contrôlée | 329 | 345 | [7.34](solutions/script_07_34_ex_07_14_reference_non_lineaire.py) |
| 7.15 | Richardson, estimer l’erreur globale | 329 | 346 | Dans le livre |
| 7.16 | Test de non-régression | 329 | 347 | [7.35](solutions/script_07_35_ex_07_16_non_regression.py) |
| 7.17 | Réacteur du premier ordre et positivité | 330 | 347 | [7.36](solutions/script_07_36_ex_07_17_concentration_reacteur.py) |
| 7.18 | Réseau thermique et choix de solveur | 330 | 348 | [7.37](solutions/script_07_37_ex_07_18_raideur_reseau.py) |
| 7.19 | Système couplé et sensibilité paramétrique | 330 | 349 | [7.38](solutions/script_07_38_ex_07_19_sensibilite_pic_thermique.py) |
| 7.20 | Événement et changement de régime | 330 | 351 | [7.39](solutions/script_07_39_ex_07_20_rebonds.py) |

## Fichiers complémentaires

| Fichier | Dossier | Objet |
| --- | --- | --- |
| [ch7_algorithmes.py](cours/ch7_algorithmes.py) | cours | Algorithmes communs aux intégrateurs |
| [controle_07_17_bilan.py](cours/controle_07_17_bilan.py) | cours | Script 7.17. Recalculer le bilan avec les états exacts |
| [controle_07_18_reseau.py](cours/controle_07_18_reseau.py) | cours | Script 7.18. Comparer Radau et l’exponentielle matricielle |
| [controle_07_20_sensibilite.py](cours/controle_07_20_sensibilite.py) | cours | Script 7.20. Distinguer pas de dérivation et tolérances de l’intégrateur |
| [controle_07_21_thermique.py](cours/controle_07_21_thermique.py) | cours | Script 7.21. Diviser les tolérances par cent aux mêmes instants |
| [figures_07_01_a_20.py](cours/figures_07_01_a_20.py) | cours | Figures 7.1 à 7.20, intégration des EDO |
| [newton_chapitre3.py](cours/newton_chapitre3.py) | cours | Méthode de Newton du script 3.11 |
| [ch7_algorithmes.py](solutions/ch7_algorithmes.py) | solutions | Algorithmes communs aux intégrateurs |
| [figures_07_21_et_22.py](solutions/figures_07_21_et_22.py) | solutions | Figures 7.21 et 7.22, exercices 7.4 et 7.5 |
| [newton_chapitre3.py](solutions/newton_chapitre3.py) | solutions | Méthode de Newton du script 3.11 |
