# Historique des versions

## v2.0.0 – décembre 2026
- Résultats réels de l'exécution complète intégrés (README, resultats/RESULTATS.md, docs) : 365 nœuds, 6 215 relations, 139 aéroports classés, scores de régression.
- Cellule « Réparer l'export PNG » : recrée les PNG à partir des HTML de Drive, sans relancer les calculs.
- R² du gradient boosting (0,042) et silhouette à k = 5 (0,232) ajoutés.
- Export PNG : mise à jour conjointe de Plotly (6.1.1 ou plus) et de kaleido 1.x.
- Export PNG corrigé : kaleido mis à jour et Chrome installé dans la cellule 0.
- Cellule récapitulative de tous les résultats ; scores de régression écrits automatiquement dans le README (Partie 5).
- Notebook unique (Parties 1 à 4) qui remplace les 4 notebooks.
- Agrégations dans DuckDB : plus de plantage mémoire dans Colab.
- Météo NOAA depuis le bucket S3 public, avec des filtres de qualité des stations (30 km, 4 500 h, vent).
- Graphe Neo4j Aura idempotent (MERGE et contraintes), avec la propriété `cluster` ajoutée.
- 9 figures de machine learning expliquées pour un public débutant.
- Correction : échantillon de la figure ML 2 limité à la taille du jeu de test.
- Architecture Big Data documentée, contrôles automatiques GitHub Actions.

## v1.0.0 – novembre 2026
- Première version en 4 notebooks (`reseau_aerien_eu.py`).
