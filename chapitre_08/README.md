# Chapitre 8 · Quatre projets de synthèse

[Sommaire](../README.md) · [Index général](../INDEX.md) · [Cours](cours/) · [Solutions](solutions/)

Les chemins `Projets/…` de l’énoncé sont relatifs à [cours](cours/). Les chemins des corrigés sont relatifs à [solutions](solutions/). Pour traiter un projet, ouvrir sa notice et les données CSV. Chaque corrigé lit sa propre copie des mesures.

| Projet | Préparation | Données | Corrigé |
| --- | --- | --- | --- |
| P1 · Modéliser un réseau thermique | [Notice](cours/Projets/thermique/NOTICE.txt) · [Générateur](cours/Projets/thermique/generer_donnees.py) | [identification](cours/Projets/thermique/identification.csv), [profil_mesure](cours/Projets/thermique/profil_mesure.csv) | [Programme](solutions/Projets/thermique/solution.py) · [Sortie](solutions/Projets/thermique/sortie_verifiee.txt) |
| P2 · Dimensionner un bassin de capture | [Notice](cours/Projets/riviere/NOTICE.txt) · [Générateur](cours/Projets/riviere/generer_donnees.py) | [mesures_rejet](cours/Projets/riviere/mesures_rejet.csv) | [Programme](solutions/Projets/riviere/solution.py) · [Sortie](solutions/Projets/riviere/sortie_verifiee.txt) |
| P3 · Renforcer un réseau d’eau | [Notice](cours/Projets/reseau_eau/NOTICE.txt) · [Générateur](cours/Projets/reseau_eau/generer_donnees.py) | [conduites](cours/Projets/reseau_eau/conduites.csv), [demandes](cours/Projets/reseau_eau/demandes.csv) | [Programme](solutions/Projets/reseau_eau/solution.py) · [Sortie](solutions/Projets/reseau_eau/sortie_verifiee.txt) |
| P4 · Choisir la charge admissible d’une poutre | [Notice](cours/Projets/poutre/NOTICE.txt) · [Générateur](cours/Projets/poutre/generer_donnees.py) | [mesures_fleche](cours/Projets/poutre/mesures_fleche.csv) | [Programme](solutions/Projets/poutre/solution.py) · [Sortie](solutions/Projets/poutre/sortie_verifiee.txt) |

Depuis la racine du dépôt, la première commande exécute le projet de poutre. La seconde régénère les six fichiers CSV dans un répertoire temporaire, les compare aux deux jeux fournis, puis exécute les quatre corrigés.

```bash
python chapitre_08/solutions/Projets/poutre/solution.py
python chapitre_08/solutions/Projets/verifier_projets.py
```

Le [programme de vérification](solutions/Projets/verifier_projets.py) laisse les données en place. Pour régénérer les données dans `cours`, utiliser [generer_donnees.py](cours/Projets/generer_donnees.py) sur une copie de travail. Les quatre générateurs individuels se trouvent à côté des mesures. Le programme [generer_figures.py](solutions/Projets/generer_figures.py) produit les neuf tracés à partir des corrigés.

## Repères dans les programmes

Les treize extraits du projet P1 se suivent dans un seul programme. Exécuter ce fichier en entier pour conserver les valeurs calculées aux étapes précédentes.

| Script | Page(s) | Exercice | Objet |
| --- | --- | --- | --- |
| [P1.1](solutions/Projets/thermique/solution.py#L5-L28) | 356–357 | · | Lecture et contrôle des données thermiques |
| [P1.2](solutions/Projets/thermique/solution.py#L31-L51) | 357 | · | Identification de la longueur ℓ par encadrement |
| [P1.3](solutions/Projets/thermique/solution.py#L54-L83) | 358–359 | · | Calibration et contrôles du profil |
| [P1.4](solutions/Projets/thermique/solution.py#L86-L95) | 360 | · | Profil en simple et double précision |
| [P1.5](solutions/Projets/thermique/solution.py#L98-L117) | 361 | · | Bornes de calibration à longueur fixée |
| [P1.6](solutions/Projets/thermique/solution.py#L120-L139) | 362 | · | Flux, mesures et modèle |
| [P1.7](solutions/Projets/thermique/solution.py#L142-L154) | 363 | · | Énergie, quadrature et écarts aux données |
| [P1.8](solutions/Projets/thermique/solution.py#L157-L189) | 364 | · | Transitoire et franchissement du seuil |
| [P1.9](solutions/Projets/thermique/solution.py#L192-L202) | 365 | · | Convergence de la quadrature du bilan |
| [P1.10](solutions/Projets/thermique/solution.py#L205-L228) | 366 | · | Vérifier la trajectoire et le franchissement |
| [P1.11](solutions/Projets/thermique/solution.py#L231-L243) | 367 | · | Contrôle du transitoire avec odeint |
| [P1.12](solutions/Projets/thermique/solution.py#L246-L268) | 367–368 | · | Convergence et coût de RK4 |
| [P1.13](solutions/Projets/thermique/solution.py#L271-L287) | 369 | · | Euler explicite, perte de stabilité |
| [P2.1](solutions/Projets/riviere/solution.py) | 372–373 | · | Masse captée et capacité du bassin |
| [P3.1](solutions/Projets/reseau_eau/solution.py) | 376–378 | · | Résolution et renforcement du réseau |
| [P4.1](solutions/Projets/poutre/solution.py) | 382–384 | · | Rigidité, discrétisation et charge admissible |
