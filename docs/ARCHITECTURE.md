# Architecture Big Data

![Architecture](architecture_bigdata.png)

## 1. Principes
| Principe | Application dans le projet |
|---|---|
| 100 % cloud, 0 € | Colab pour le calcul, Drive pour le stockage, Aura Free pour le graphe. Rien n'est stocké sur le PC. |
| Séparer stockage et calcul | Les fichiers Parquet restent sur Drive. DuckDB les lit à la demande, sans les charger entièrement. |
| Couches bronze, silver et gold | Les données brutes sont conservées, les données propres partitionnées, les agrégats petits et partageables. |
| Idempotence | Chaque étape peut être relancée : les fichiers existants sont sautés, et Neo4j utilise `MERGE` plutôt que `CREATE`. |
| Pousser le calcul vers les données | On agrège en SQL dans DuckDB, et pandas ne reçoit que des résultats de quelques milliers de lignes. |
| Sécurité | Les identifiants sont dans les secrets Colab, jamais dans le code ni dans Git. |

## 2. Les 5 couches

### 2.1 Sources
| Source | Format | Accès | Fréquence |
|---|---|---|---|
| BTS On-Time Performance | zip contenant un CSV (110 colonnes, 21 gardées) | HTTPS `transtats.bts.gov/PREZIP` | mensuelle |
| NOAA ISD (Global Hourly) | CSV par station et par an | bucket S3 public `noaa-global-hourly-pds`, NCEI en repli | horaire |
| OurAirports | CSV | HTTPS | ponctuelle |

### 2.2 Ingestion (Partie 1)
- Téléchargement avec `requests` : on saute un fichier s'il existe déjà sur Drive, ce qui permet de reprendre après une coupure de Colab.
- Choix des colonnes **dès la lecture**, pour réduire la mémoire.
- Rattachement d'une station météo à chaque aéroport avec un `BallTree` (distance haversine). Une station est retenue si elle est à 30 km au plus, compte au moins 4 500 heures de mesures et fournit le vent plus de 50 % du temps.
- Contrôles qualité : nombre de vols par mois, doublons, annulés, retards sans cause, et somme des causes égale au retard.

### 2.3 Stockage : data lake sur Google Drive
```
MyDrive/vols_projet/
├── raw/        BRONZE  zips BTS, CSV NOAA (immuables)
├── parquet/    SILVER  flights/year=2025/month=MM.parquet, weather, airports,
│                       flights_weather/month=MM.parquet, centralites, clusters,
│                       metadata.json
├── data/       GOLD    simulation_resilience, series, parts_causes, impact_jours (CSV)
└── figures/            HTML et PNG
```
- **Pourquoi Parquet :** format colonnaire compressé, environ 5 à 10 fois plus petit qu'un CSV. On peut lire une seule colonne ou un seul mois.
- **Pourquoi partitionner par mois :** une analyse de novembre ne lit que `month=11.parquet`.

### 2.4 Traitement
| Besoin | Outil | Volume traité |
|---|---|---|
| Agrégations (par mois, compagnie, aéroport, jour) | DuckDB | 7 M lignes, en streaming |
| Jointure vols et météo (à l'heure UTC) | DuckDB | 8 mois |
| Centralités (PageRank, intermédiarité) | networkx | 340 aéroports, 5 741 routes |
| Simulation du retrait de hubs | networkx | 50 retraits |
| Régression | scikit-learn | échantillon de 1 494 944 vols (0,34 Go en mémoire) |
| Clustering | scikit-learn | 139 aéroports |

### 2.5 Base graphe : Neo4j Aura Free
- Écriture depuis Colab avec le driver `neo4j`, par lots `UNWIND $rows AS r MERGE ...`, avec des contraintes d'unicité (`airport_iata`, `jour_date`).
- Volume mesuré de 365 nœuds (340 Airport et 25 Jour) et 6 215 relations (5 741 ROUTE et 474 PERTURBE), très en dessous des limites Free (200 000 nœuds, 400 000 relations).
- Usages : requêtes de chemins (`shortestPath`), voisinages, propagation entre aéroports perturbés le même jour, exploration dans Bloom.

### 2.6 Restitution
- 17 figures Plotly (HTML interactif et PNG).
- Scènes Bloom et tableau de bord Aura « Réseau aérien 2025 ».
- Dépôt GitHub : README, documentation et captures.

## 3. Dimensionnement
| Élément | Ordre de grandeur | Limite de l'outil |
|---|---|---|
| Zips BTS | environ 0,4 Go | Drive gratuit : 15 Go |
| Parquet vols | quelques centaines de Mo | Drive gratuit : 15 Go |
| RAM (mesurée) | 11,6 Go disponibles au départ, 10,5 Go après la Partie 3 ; échantillon ML de 0,34 Go | Colab : environ 12 Go |
| Graphe | 365 nœuds, 6 215 relations (mesuré) | Aura Free : 200 000 nœuds, 400 000 relations |

## 4. Passage à l'échelle (si le volume était multiplié par 100)
| Couche actuelle | Équivalent à l'échelle | Raison |
|---|---|---|
| Drive | Amazon S3, GCS ou Azure Data Lake | stockage objet illimité |
| DuckDB | Spark (Databricks, Dataproc) ou BigQuery | calcul distribué |
| Colab | orchestrateur (Airflow, Prefect) | exécution planifiée et reprise sur erreur |
| Aura Free | Aura Professional ou Neo4j sur cluster | plus de mémoire, sauvegardes |
| Plotly | Power BI ou Tableau | partage en entreprise |

Le code reste presque identique : les requêtes DuckDB s'écrivent en SQL standard, donc transposables en Spark SQL ou en BigQuery.

## 5. Erreurs évitées par cette architecture
| Erreur rencontrée dans les versions précédentes | Correction |
|---|---|
| Plantage de Colab (RAM saturée) en chargeant 7 M lignes dans pandas | agrégation dans DuckDB, échantillon `reservoir` pour le ML |
| Chemins codés en dur (`VOTRE_FICHIER.parquet`) | constantes `ROOT`, `P` et `FLIGHTS` dans la cellule 0 |
| Doublons dans Neo4j après une relance | `MERGE` et contraintes d'unicité |
| Mot de passe Aura dans le notebook | secrets Colab |
| Météo de stations trop lointaines ou incomplètes | filtres de 30 km, 4 500 heures et vent disponible |
| Fuite d'information en ML (causes utilisées en entrée) | causes exclues, validation temporelle |
