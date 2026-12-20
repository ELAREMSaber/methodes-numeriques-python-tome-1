# Chapitre 4 · Systèmes linéaires

[Sommaire](../README.md) · [Index général](../INDEX.md) · [Cours](cours/) · [Solutions](solutions/)

Le [script 4.18](solutions/script_04_18_outils_communs.py) rassemble les fonctions communes aux corrigés du chapitre.

## Cours

| Script | Page(s) | Exercice | Objet |
| --- | --- | --- | --- |
| [4.1](cours/script_04_01_substitutions.py) | 126–127 | · | Substitutions avant et arrière |
| [4.2](cours/script_04_02_lu_pivot.py) | 129 | · | Factorisation PA = LU avec pivotage |
| [4.3](cours/script_04_03_cholesky.py) | 131 | · | Cholesky, colonne par colonne |
| [4.4](cours/script_04_04_cholesky_verification.py) | 132 | · | Résolution et vérification par Cholesky |
| [4.5](cours/script_04_05_cholesky_scipy.py) | 133 | · | Cholesky avec SciPy |
| [4.6](cours/script_04_06_qr_householder.py) | 134–135 | · | Factorisation QR par Householder |
| [4.7](cours/script_04_07_jacobi_gauss_seidel.py) | 142–143 | · | Itérations de Jacobi et de Gauss–Seidel |
| [4.8](cours/script_04_08_gradient_conjugue.py) | 144–145 | · | Gradient conjugué sans préconditionnement |
| [4.9](cours/script_04_09_ajustement_qr.py) | 150 | · | Ajustement de trois points par QR |
| [4.10](cours/script_04_10_qr_equations_normales.py) | 152–153 | · | QR et équations normales |
| [4.11](cours/script_04_11_erreur_arriere.py) | 154 | · | Résolution et erreur arrière |
| [4.12](cours/script_04_12_conditionnement.py) | 155 | · | Résidu et conditionnement |
| [4.13](cours/script_04_13_moindres_carres.py) | 156 | · | Diagnostics des moindres carrés |
| [4.14](cours/script_04_14_gradient_poisson.py) | 157 | · | Gradient conjugué sur un système creux |
| [4.15](cours/script_04_15_gmres_residu.py) | 157–158 | · | GMRES, suivi et contrôle du résidu |
| [4.16](cours/script_04_16_tests_solveurs.py) | 158–159 | · | Tests de référence des solveurs linéaires |
| [4.17](cours/script_04_17_mission_calibration.py) | 161 | · | Mission 4, calibration et vérification |

## Corrigés

| Script | Page(s) | Exercice | Objet |
| --- | --- | --- | --- |
| [4.18](solutions/script_04_18_outils_communs.py) | 169 | Commun | Fonctions communes aux corrigés du chapitre 4 |
| [4.19](solutions/script_04_19_ex_04_01_residu_et_erreur.py) | 170 | 4.1 | Erreurs avant et arrière dans deux normes |
| [4.20](solutions/script_04_20_ex_04_02_hilbert.py) | 171 | 4.2 | Hilbert, perturbation du second membre |
| [4.21](solutions/script_04_21_ex_04_03_perturbation_matrice.py) | 172–173 | 4.3 | Sensibilité à une perturbation de la matrice |
| [4.22](solutions/script_04_22_ex_04_04_mise_echelle.py) | 173–174 | 4.4 | Mise à l’échelle des inconnues |
| [4.23](solutions/script_04_23_ex_04_05_diagnostic.py) | 175–176 | 4.5 | Fonction de diagnostic réutilisable |
| [4.24](solutions/script_04_24_ex_04_06_substitutions.py) | 176–177 | 4.6 | Vérification des substitutions |
| [4.25](solutions/script_04_25_ex_04_07_pivot.py) | 177–178 | 4.7 | Gauss avec et sans pivotage |
| [4.26](solutions/script_04_26_ex_04_08_gauss_lu.py) | 179–180 | 4.8 | Réutilisation de LU |
| [4.27](solutions/script_04_27_ex_04_09_cholesky_solveur.py) | 181–182 | 4.9 | Cholesky et solveur général |
| [4.28](solutions/script_04_28_ex_04_10_echec_cholesky.py) | 182–183 | 4.10 | Échec de Cholesky et valeurs propres |
| [4.29](solutions/script_04_29_ex_04_11_regression_affine.py) | 183–184 | 4.11 | Régression affine et diagnostics |
| [4.30](solutions/script_04_30_ex_04_12_qr_equations_normales.py) | 184–185 | 4.12 | QR et équations normales, comparaison |
| [4.31](solutions/script_04_31_ex_04_13_rang_numerique.py) | 186 | 4.13 | Valeurs singulières et rang numérique |
| [4.32](solutions/script_04_32_ex_04_14_comparaison_modeles.py) | 186–187 | 4.14 | Résidus des modèles affine et constant |
| [4.33](solutions/script_04_33_ex_04_15_capteurs.py) | 188 | 4.15 | Capteurs et conditionnement |
| [4.34](solutions/script_04_34_ex_04_16_jacobi_gauss_seidel.py) | 189–190 | 4.16 | Convergence de Jacobi et Gauss–Seidel |
| [4.35](solutions/script_04_35_ex_04_17_cout_poisson.py) | 190–191 | 4.17 | Poisson 2D, coût du gradient conjugué |
| [4.36](solutions/script_04_36_ex_04_18_preconditionnement.py) | 192 | 4.18 | Effet du préconditionnement diagonal |
| [4.37](solutions/script_04_37_ex_04_19_gmres_redemarrage.py) | 193–194 | 4.19 | GMRES, effet du redémarrage |
| [4.38](solutions/script_04_38_ex_04_20_gmres_ilu.py) | 194–195 | 4.20 | GMRES avec préconditionnement ILU |
| [4.39](solutions/script_04_39_ex_04_21_criteres_arret.py) | 196–197 | 4.21 | Comparaison de deux critères d’arrêt |

## Exercices

| Exercice | Objet | Énoncé p. | Solution p. | Code du corrigé |
| --- | --- | --- | --- | --- |
| 4.1 | Petit résidu et grande erreur avant | 164 | 170 | [4.19](solutions/script_04_19_ex_04_01_residu_et_erreur.py) |
| 4.2 | Hilbert et sensibilité au second membre | 165 | 170 | [4.20](solutions/script_04_20_ex_04_02_hilbert.py) |
| 4.3 | Sensibilité à la matrice | 165 | 172 | [4.21](solutions/script_04_21_ex_04_03_perturbation_matrice.py) |
| 4.4 | Effet d’une mise à l’échelle | 165 | 173 | [4.22](solutions/script_04_22_ex_04_04_mise_echelle.py) |
| 4.5 | Fonction de diagnostics réutilisable | 166 | 174 | [4.23](solutions/script_04_23_ex_04_05_diagnostic.py) |
| 4.6 | Substitutions triangulaires | 166 | 176 | [4.24](solutions/script_04_24_ex_04_06_substitutions.py) |
| 4.7 | Gauss sans pivotage, un échec instructif | 166 | 177 | [4.25](solutions/script_04_25_ex_04_07_pivot.py) |
| 4.8 | Réutiliser une factorisation LU | 166 | 179 | [4.26](solutions/script_04_26_ex_04_08_gauss_lu.py) |
| 4.9 | Coût et précision de Cholesky | 166 | 181 | [4.27](solutions/script_04_27_ex_04_09_cholesky_solveur.py) |
| 4.10 | Interpréter un échec de Cholesky | 167 | 182 | [4.28](solutions/script_04_28_ex_04_10_echec_cholesky.py) |
| 4.11 | Régression affine et bruit | 167 | 183 | [4.29](solutions/script_04_29_ex_04_11_regression_affine.py) |
| 4.12 | QR et équations normales | 167 | 184 | [4.30](solutions/script_04_30_ex_04_12_qr_equations_normales.py) |
| 4.13 | Colonnes proches et rang numérique | 167 | 186 | [4.31](solutions/script_04_31_ex_04_13_rang_numerique.py) |
| 4.14 | Résidu et qualité de l’ajustement | 167 | 186 | [4.32](solutions/script_04_32_ex_04_14_comparaison_modeles.py) |
| 4.15 | Calibration et placement des capteurs | 167 | 188 | [4.33](solutions/script_04_33_ex_04_15_capteurs.py) |
| 4.16 | Convergence de Jacobi et Gauss–Seidel | 168 | 189 | [4.34](solutions/script_04_34_ex_04_16_jacobi_gauss_seidel.py) |
| 4.17 | Poisson 2D, coût du gradient conjugué | 168 | 190 | [4.35](solutions/script_04_35_ex_04_17_cout_poisson.py) |
| 4.18 | Préconditionnement de Jacobi pour CG | 168 | 191 | [4.36](solutions/script_04_36_ex_04_18_preconditionnement.py) |
| 4.19 | GMRES, effet du redémarrage | 168 | 193 | [4.37](solutions/script_04_37_ex_04_19_gmres_redemarrage.py) |
| 4.20 | Préconditionnement ILU pour GMRES | 169 | 194 | [4.38](solutions/script_04_38_ex_04_20_gmres_ilu.py) |
| 4.21 | Comparer deux critères d’arrêt | 169 | 196 | [4.39](solutions/script_04_39_ex_04_21_criteres_arret.py) |

## Fichiers complémentaires

| Fichier | Dossier | Objet |
| --- | --- | --- |
| [figure_04_02_jacobi_gauss_seidel.py](solutions/figure_04_02_jacobi_gauss_seidel.py) | solutions | Figure 4.2 |
