# Retards et résilience du réseau aérien américain (2025)

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Google Colab](https://img.shields.io/badge/Google%20Colab-F9AB00?logo=googlecolab&logoColor=white)
![DuckDB](https://img.shields.io/badge/DuckDB-FFF000?logo=duckdb&logoColor=black)
![Neo4j](https://img.shields.io/badge/Neo4j%20Aura-4581C3?logo=neo4j&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-3F4F75?logo=plotly&logoColor=white)
![Licence MIT](https://img.shields.io/badge/licence-MIT-green)
[![Vérification](https://github.com/VOTRE_PSEUDO/retards-vols-usa-2025/actions/workflows/verification.yml/badge.svg)](https://github.com/VOTRE_PSEUDO/retards-vols-usa-2025/actions)

> **En une phrase :** pipeline Big Data 100 % cloud et gratuit qui analyse **7 millions de vols** intérieurs américains de 2025, croisés avec la météo horaire NOAA, pour expliquer les causes de retard, tester la prévision par machine learning et mesurer la résilience du réseau dans une base graphe **Neo4j Aura**.

![Architecture Big Data](docs/architecture_bigdata.png)

## Sommaire
- [Problématique](#problématique)
- [Données](#données)
- [Architecture Big Data](#architecture-big-data)
- [Résultats clés](#résultats-clés)
- [Structure du dépôt](#structure-du-dépôt)
- [Reproduire le projet](#reproduire-le-projet)
- [Base graphe Neo4j](#base-graphe-neo4j)
- [Machine learning](#machine-learning)
- [Limites](#limites)
- [Compétences mobilisées](#compétences-mobilisées)
- [Auteur](#auteur)

## Problématique
1. **Causes :** quelles sont les causes des retards et peut-on les prévoir ? (janvier à août 2025, avec météo)
2. **Résilience :** le réseau résiste-t-il au retrait de ses hubs, et que s'est-il passé lors des épisodes perturbés de novembre 2025 ?

## Données
| Source | Contenu | Volume |
|---|---|---|
| [BTS On-Time Performance](https://www.transtats.bts.gov/) | vols, retards, annulations, 5 causes | 7 001 619 vols (12 zips) |
| [NOAA ISD horaire](https://registry.opendata.aws/noaa-isd/) (bucket S3 public) | vent, température, visibilité | 349 stations |
| [OurAirports](https://ourairports.com/data/) | coordonnées des aéroports | 352 aéroports |

Les données ne sont **pas** stockées dans ce dépôt : le notebook les télécharge et les écrit sur Google Drive.

## Architecture Big Data
Architecture en couches de type *data lake* (bronze → silver → gold), détaillée dans [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

```mermaid
flowchart LR
    A[BTS · NOAA S3 · OurAirports] -->|requests| B[raw/ bronze<br/>zips et CSV]
    B -->|contrôles qualité| C[parquet/ silver<br/>partitionné par mois]
    C -->|DuckDB SQL| D[data/ gold<br/>agrégats CSV]
    C -->|échantillon 1,5 M| E[scikit-learn<br/>régression · KMeans]
    D -->|MERGE par lots| F[(Neo4j Aura Free)]
    E -->|cluster, pagerank| F
    D --> G[Plotly<br/>17 figures]
    F --> H[Bloom · Dashboards]
    G --> I[GitHub]
    H --> I
```

| Couche | Outil | Pourquoi ce choix |
|---|---|---|
| Calcul | Google Colab | gratuit, aucun disque local nécessaire |
| Stockage | Google Drive + Parquet | format colonnaire compressé, lecture partielle par mois |
| Traitement | DuckDB | SQL sur 7 M de lignes sans saturer les 12 Go de RAM |
| Graphe | Neo4j Aura Free | modèle aéroport–route naturel, requêtes de chemins, Bloom |
| ML | scikit-learn | Ridge, gradient boosting, KMeans, validation temporelle |
| Visualisation | Plotly, Neo4j Bloom | figures interactives HTML et exploration du graphe |

## Résultats clés
Tous les chiffres viennent de l'exécution complète du notebook dans Colab (décembre 2026). Le détail figure dans [resultats/RESULTATS.md](resultats/RESULTATS.md).

### Données et qualité
| Contrôle | Résultat |
|---|---|
| Vols BTS 2025 | **7 001 619** vols, dont 6 898 743 non annulés (102 876 annulés) |
| Causes | 1 534 638 vols avec causes, 0 retard sans cause, 14 vols incohérents (causes toutes nulles) |
| Aéroports | 352, tous géolocalisés |
| Météo NOAA | 349 aéroports rattachés à une station (3 sans : BQN, WYS, XWA), distance médiane 0,7 km (max 25,9 km), 5 542 heures médianes |
| Jointure vols et météo | 0,2 à 0,3 % de vols sans météo chaque mois (janvier à août) |

### Résilience du réseau (novembre 2025)
| Mesure | Résultat |
|---|---|
| Graphe Neo4j Aura | **365 nœuds**, **6 215 relations**, dont 5 741 ROUTE entre 340 aéroports |
| Hubs (PageRank) | ORD 0,049 · DEN 0,047 · DFW 0,047 · ATL 0,037 · PHX 0,025 |
| Retrait de 10 hubs (PageRank) | efficacité globale de 0,458 à **0,245** (−46 %), contre 0,451 pour 10 retraits au hasard |
| Retrait de 30 hubs | efficacité de 0,116 (−75 %), contre 0,431 au hasard : le réseau résiste au hasard mais pas aux attaques ciblées |
| Bruit de référence (octobre) | 3,06 aéroports perturbés par jour en moyenne (écart type 4,58, maximum 23), sur 119 aéroports suivis |
| Jours critiques | seuil de **16,8** aéroports : 7 au 13, 20, 29 et 30 novembre |
| Pic du 9 novembre | **85 aéroports perturbés**, dont 76 par annulations ; 91,6 % des vols du jour touchent un aéroport perturbé |
| Impact réseau | perte d'efficacité de 4,3 à 10,7 écarts types au-dessus du hasard du 8 au 13 nov., et de 2,5 à 3,6 les 29 et 30 nov. |

### Causes des retards selon l'épisode (part des minutes)
| Épisode | NAS | Météo | Compagnie | Avion en retard | Lignes |
|---|---|---|---|---|---|
| Normal | 0,252 | 0,024 | 0,332 | 0,390 | 3 096 |
| 7 au 13 nov. (réduction des vols FAA) | **0,361** | 0,036 | 0,235 | 0,368 | 319 |
| 29–30 nov. (retours de Thanksgiving) | 0,242 | **0,124** | 0,268 | 0,365 | 82 |
| 20 nov. | 0,181 | 0,255 | 0,134 | 0,430 | 17 (trop peu pour conclure) |

Les codes d'annulation confirment cette lecture : du 7 au 13 novembre, la cause NAS domine (3 650 annulations, contre 1 044 pour la compagnie et 679 pour la météo). Les 29 et 30 novembre, c'est la météo qui domine (1 390 annulations).

### Scores de régression (retard à l'arrivée, test sur juillet et août 2025)
<!-- SCORES_DEBUT : bloc rempli automatiquement par la Partie 5 du notebook à partir de metadata.json -->
| Modèle | MAE (min) | R² |
|---|---|---|
| Référence (médiane) | 28,4 | – |
| Ridge | 30,1 | 0,006 |
| Gradient boosting (HGB) | 29,8 | 0,042 |
<!-- SCORES_FIN -->

**Lecture :** les deux modèles font **moins bien que la simple médiane** sur la MAE, et le R² reste très faible : le gradient boosting n'explique que 4,2 % des variations du retard, Ridge 0,6 %. Ce n'est pas une erreur. Ridge et le gradient boosting minimisent l'erreur au carré, donc visent la moyenne, tirée vers le haut par quelques très gros retards, alors que la médiane minimise justement l'erreur absolue. Surtout, avec l'heure, la compagnie, l'aéroport, la distance et la météo locale, le retard d'un vol donné reste largement imprévisible. Les variables les plus utiles sont l'heure de départ, puis la visibilité et le jour de la semaine (importance par permutation).

### Clustering des aéroports (KMeans, aéroports de 5 000 vols et plus)
| Mesure | Résultat |
|---|---|
| Aéroports | 139 |
| Silhouette | 0,255 à k = 2 (0,246 à k = 3, 0,245 à k = 4, 0,232 à k = 5) : groupes peu séparés, plutôt un continuum |
| Stabilité (ARI sur 7 graines) | 1,00 : découpage parfaitement reproductible |
| Groupe 1 : grands hubs | 91 aéroports, 64 138 vols en moyenne, retard moyen de 7,2 min, part « avion en retard » de 0,420 (ORD, DEN, ATL, DFW, PHX, CLT, LAX, LAS) |
| Groupe 0 : météo et compagnie | 48 aéroports, 15 239 vols en moyenne, retard moyen de 10,6 min, météo 0,110, compagnie 0,373 (DTW, MSP, HNL, MKE, OKC, GRR, TUL, DSM) |
| Géographie | le groupe 0 est plus au nord (latitude médiane 39,0° contre 35,2°, p = 0,0025) ; pas d'écart est-ouest net (p = 0,31) |

<!-- Après la cellule « Réparer l'export PNG » puis la Partie 5, retirez ces balises pour afficher les figures :
![Causes par mois](figures/01_causes_par_mois.png)
![Épisodes de novembre](figures/06_episodes_novembre.png)
![Simulation de retrait](figures/05_simulation_retrait.png)
![Comparaison des modèles](figures/ml_01_comparaison_modeles.png)
![Carte des groupes](figures/09_carte_clusters.png)
![Scène Bloom](captures/figure10_bloom_groupes_pagerank.png)
-->

## Structure du dépôt
```
retards-vols-usa-2025/
├── README.md                  ← cette page
├── LICENSE                    ← licence MIT
├── CHANGELOG.md               ← historique des versions
├── requirements.txt           ← dépendances Python
├── notebooks/
│   └── projet_vols_2025_complet.ipynb   ← notebook unique (Parties 1 à 5)
├── neo4j/
│   ├── queries.cypher         ← requêtes d'analyse
│   └── bloom_styles.md        ← scène Bloom : couleur = groupe, taille = PageRank
├── docs/
│   ├── ARCHITECTURE.md        ← architecture Big Data détaillée
│   ├── architecture_bigdata.png
│   ├── MODELE_GRAPHE.md       ← nœuds, relations, propriétés
│   ├── DICTIONNAIRE_DONNEES.md
│   ├── GUIDE_PROJET.md        ← dossier : dimensionnement, Gantt, coûts
│   └── GUIDE_GITHUB.md        ← publier ce dépôt pas à pas
├── figures/                   ← PNG exportés par le notebook
├── captures/                  ← captures Neo4j (Query, Bloom, Dashboards)
├── resultats/                 ← metadata.json et petits CSV de résultats
├── scripts/verifier_depot.py  ← contrôles automatiques
└── .github/workflows/verification.yml
```

## Reproduire le projet
1. Créez une instance gratuite sur [console.neo4j.io](https://console.neo4j.io) (AuraDB Free) et gardez le fichier d'identifiants **hors du dépôt**.
2. Ouvrez `notebooks/projet_vols_2025_complet.ipynb` dans Colab (bouton ci-dessous, à adapter avec votre nom d'utilisateur).
3. Dans Colab, ajoutez les secrets (icône clé) `NEO4J_AURA_URI`, `NEO4J_USERNAME` et `NEO4J_AURA_PWD`.
4. Exécutez la cellule 0, puis les Parties 1 à 4 dans l'ordre.

[![Ouvrir dans Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/VOTRE_PSEUDO/retards-vols-usa-2025/blob/main/notebooks/projet_vols_2025_complet.ipynb)

| Partie | Contenu | Durée indicative |
|---|---|---|
| 1 | Téléchargement BTS et NOAA, Parquet, contrôles, jointure météo | 30 à 60 min |
| 2 | Graphe Aura, centralités, simulation de retrait, jours critiques | 10 à 20 min |
| 3 | Régression, clustering, 9 figures expliquées | 10 à 15 min |
| 4 | Figures de synthèse Plotly et captures Neo4j | 5 min |
| 5 | Publication des figures et résultats sur GitHub depuis Colab | 1 min |

## Base graphe Neo4j
```
(:Airport {iata, name, lat, lon, pagerank, betweenness, trafic, cluster})
   -[:ROUTE {mois, nb_vols, nb_annules, retard_moyen, min_meteo, min_nas, ...}]->(:Airport)
(:Airport)-[:PERTURBE {z_ret, z_ann, groupe}]->(:Jour {date})
```
Détails dans [docs/MODELE_GRAPHE.md](docs/MODELE_GRAPHE.md), requêtes dans [neo4j/queries.cypher](neo4j/queries.cypher), style Bloom dans [neo4j/bloom_styles.md](neo4j/bloom_styles.md).

## Machine learning
- **Régression du retard :** échantillon de 1 494 944 vols (0,34 Go en mémoire), entraînement de janvier à juin, test sur juillet et août (validation temporelle, sans mélange des dates). Comparaison avec une référence (médiane), Ridge et HistGradientBoosting. Les colonnes de causes sont exclues des variables d'entrée pour éviter la fuite d'information.
- **Piste d'amélioration :** entraîner le gradient boosting avec `loss="absolute_error"`, qui optimise directement la MAE, et prédire plutôt la probabilité d'un retard de plus de 15 minutes (classification).
- **Clustering des aéroports :** KMeans sur les profils de causes des 139 aéroports de plus de 5 000 vols. Le choix de k se fait par silhouette et la stabilité par ARI sur plusieurs graines.
- 9 figures pédagogiques, de `ml_01` à `ml_09` : comparaison des modèles, prédit contre réel, erreurs, importance des variables, ACP, portrait des groupes, stabilité.

## Limites
- Les causes BTS sont **déclarées par les compagnies**. La météo ordinaire est classée en NAS.
- « Avion en retard » est un retard hérité d'un vol précédent, pas une cause indépendante.
- Les données NOAA sont figées fin août 2025. L'analyse météo couvre donc le 1er janvier au 20 août, et la résilience de novembre est étudiée sans météo.
- Aura Free se met en pause après 72 h sans écriture. Le notebook est idempotent et peut reconstruire le graphe.
- Les résultats sont des corrélations, pas des causalités démontrées.

## Compétences mobilisées
`Data engineering` · `Data lake Parquet` · `SQL analytique (DuckDB)` · `Bases graphe (Cypher)` · `Analyse de réseau` · `Machine learning` · `Statistiques (z-scores, Mann-Whitney)` · `Data visualisation` · `Git / GitHub`

## Auteur
**Said Mazzi**, Data Analyst en formation (AJC Formation)
[LinkedIn](https://www.linkedin.com/in/VOTRE-PROFIL) · [GitHub](https://github.com/VOTRE_PSEUDO)

Licence [MIT](LICENSE). Données publiques : BTS, NOAA et OurAirports.
