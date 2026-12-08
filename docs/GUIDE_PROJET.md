# Projet Big Data : retards et résilience du réseau aérien américain (2025)

Guide pas à pas de la version 2, qui reprend tous les choix et corrections des essais précédents.

Remarque sur le nom : l'ancien notebook s'appelait `reseau_aerien_EU`, mais les données sont américaines (BTS, FAA, NOAA). La version 2 renomme les fichiers pour éviter toute confusion.

## 1. Question et périmètre

- **Fil rouge :** quelles sont les causes des retards, et peut-on les prévoir ? (janvier à août 2025, avec météo)
- **Second angle :** le réseau résiste-t-il quand ses hubs tombent, et que s'est-il passé lors des épisodes de novembre 2025 ? (sans météo)
- **Périmètre :** vols intérieurs des compagnies américaines déclarantes au BTS. Les compagnies étrangères ne sont pas incluses.

## 2. Sources

| Source | Contenu | Accès | Volume mesuré ou estimé |
|---|---|---|---|
| BTS On-Time Performance | 1 zip par mois, 21 colonnes gardées | transtats.bts.gov/PREZIP | 7 001 619 vols (mesuré) ; environ 0,4 Go de zips (estimation) |
| OurAirports | coordonnées, nom | CSV public | 352 aéroports utilisés |
| NOAA ISD horaire | vent, température, visibilité | bucket S3 public `noaa-global-hourly-pds`, NCEI en repli | 349 stations ; données figées au 27 août 2025 |
| `isd-history.csv` | position des stations | NCEI | sert uniquement à la position (en retard, fin août 2025) |

## 3. Architecture

```
Sources (BTS, OurAirports, NOAA S3)
        |
   Notebook 1 (Colab)  --> Drive : raw/ puis parquet/ (flights, airports, weather, flights_weather)
        |
   Notebook 2 (Colab + DuckDB + networkx) <--> Neo4j Aura Free (Airport, ROUTE, Jour, PERTURBE)
        |                                  --> data/*.csv (simulation, séries, impacts)
   Notebook 3 (scikit-learn)  --> centralites, clusters, scores
        |
   Notebook 4 (Plotly)  --> figures/*.html, *.png ; captures Neo4j --> GitHub
```

Règle de mémoire, qui corrige le plantage de Colab : on agrège dans DuckDB, et pandas ne reçoit que le résultat. Seul le notebook 3 charge un échantillon de 1,5 million de lignes, avec seulement 10 colonnes.

## 4. Organisation sur Drive

```
MyDrive/vols_projet/
  raw/bts/2025_01.zip ...          raw/noaa/2025_<station>.csv
  parquet/flights/year=2025/month=01..12.parquet
  parquet/airports.parquet  airport_station.parquet  airport_station_candidates.parquet
  parquet/weather.parquet   flights_weather/month=01..08.parquet
  parquet/centralites.parquet  clusters_aeroports.parquet  metadata.json
  data/  simulation_resilience.csv  serie_novembre.csv  serie_octobre.csv
         parts_causes_groupes.csv  impact_jours.csv  scores_regression.csv
  figures/  01_...html/png
```

À supprimer ou à ignorer : `MyDrive/projet_vols/` (9 colonnes, sans causes) et `fruits/` (autre TP).

## 5. Dimensionnement

| Élément | Taille | Limite | Marge |
|---|---|---|---|
| Parquet vols (12 mois) | quelques centaines de Mo (à mesurer avec `!du -sh`) | Drive gratuit 15 Go | large |
| CSV NOAA bruts | environ 1 à 3 Go (estimation) | Drive 15 Go | correcte |
| RAM, notebook 3 | échantillon d'environ 0,2 à 0,4 Go | Colab 12 Go | large |
| Neo4j Aura | 365 nœuds, 5 741 ROUTE + 474 PERTURBE (6 215 relations, mesuré) | 200 000 nœuds / 400 000 relations | environ 0,2 % utilisé |

Le vrai risque sur Aura est la mise en pause de l'instance, pas la taille. Les notebooks sont idempotents (`MERGE`) : relancer le notebook 2 reconstruit le graphe à l'identique.

## 6. Coût

| Poste | Coût |
|---|---|
| Colab gratuit, Drive 15 Go, Aura Free, GitHub | 0 € |
| Option : Drive 100 Go | environ 2 €/mois |
| Option : Colab Pro (plus de RAM) | environ 10 €/mois |
| Option : Aura Professional (pas de pause) | environ 65 €/mois pour 1 Go |

Ces tarifs d'options sont indicatifs et à vérifier avant tout achat. Le projet complet tourne à 0 €.

## 7. Planning (Gantt, 6 semaines)

| Tâche | S1 | S2 | S3 | S4 | S5 | S6 | Statut |
|---|---|---|---|---|---|---|---|
| Cadrage, sources, Drive, secrets | ██ | | | | | | fait |
| Notebook 1 : BTS + aéroports | ██ | ██ | | | | | fait |
| Notebook 1 : NOAA + jointure | | ██ | | | | | fait |
| Notebook 2 : Aura + centralités + simulation | | | ██ | | | | fait |
| Notebook 2 : z-scores, jours critiques, impact | | | ██ | ██ | | | fait |
| Notebook 3 : régression + clustering | | | | ██ | | | clustering fait, régression à relancer |
| Relance propre version 2 (1 → 3) | | | | | ██ | | à faire |
| Notebook 4 : figures + captures Neo4j | | | | | ██ | | à faire |
| README, dépôt GitHub, relecture | | | | | | ██ | à faire |

Charge estimée : environ 40 à 60 h. Le temps de calcul le plus long est le téléchargement NOAA du notebook 1 (première fois seulement).

## 8. Erreurs corrigées par rapport au premier fichier

| Erreur rencontrée | Correction en version 2 |
|---|---|
| Cache NOAA contenant une page HTML | refus des réponses sans `DATE` ou commençant par `<` |
| Stations filtrées sur `END` d'un historique en retard | position seule ; couverture vérifiée sur les vraies données |
| Guam jumelé à une station à 2 500 km | territoires inclus, rayon de 30 km |
| Météo supposée sur toute l'année | fenêtre au 1er janvier – 20 août, résilience sans météo |
| `Timestamp` comparé à `date` | `jour` normalisé dès sa création |
| `edges` utilisé avant sa création | ordre des cellules respecté, normalisation dans la cellule qui le crée |
| `res` utilisé deux fois (`KeyError: 'jour'`) | `sim` pour la simulation, `res_jours` pour les jours |
| `crit` redéfini par `nlargest(5)` | une seule règle (moyenne d'octobre + 3 écarts types) avec contrôle `assert` |
| Groupe Thanksgiving mélangé avec le 20 novembre | 4 groupes |
| Colab plante au clustering | profil agrégé dans DuckDB, échantillon ML limité |
| `'VOTRE_FICHIER.parquet'`, `StandardScaler` non importé | chemins centralisés (`FLIGHTS`, `NOV`), imports en tête |
| Conflit entre la colonne `year` et le dossier `year=2025` | `hive_partitioning=false` |
| Groupe aberrant (PIE, KTN, BQN) | seuil de 5 000 vols |
| Résultats notés à la main | `metadata.json` mis à jour automatiquement par chaque notebook |
| Texte collé dans le code | explications en cellules Markdown |

## 9. Notebook 1 : extraction et nettoyage

1. **Configuration :** montage de Drive, chemins centralisés (`FLIGHTS`, `NOV`, `CAUSES`), fonction `meta_update` qui complète `metadata.json` sans écraser les autres notebooks.
2. **BTS :** un mois à la fois, 21 colonnes, heures lues en texte (« 0005 », « 2400 »). On garde les annulés et les déroutés.
3. **Aéroports :** OurAirports, repli `K`+code, fuseau par `timezonefinder`. Contrôle attendu : 352 aéroports, 0 sans coordonnées.
4. **Stations candidates :** 5 par aéroport, à 30 km maximum, territoires inclus.
5. **NOAA :** S3 puis NCEI, réponses HTML refusées, décodage de `WND`, `TMP` et `VIS`. Test sur la station ABE : environ 5 700 heures, jusqu'au 27 août.
6. **Choix de station :** au moins 4 500 heures sur la fenêtre et plus de 50 % de vent renseigné. Résultat : 349 aéroports avec météo, 3 sans (listés dans `metadata.json`), distance médiane de 0,7 km.
7. **Contrôles BTS :** 7 001 619 vols, 102 876 annulés, 1 534 638 avec causes, 0 retard sans cause, 14 vols dont les causes valent 0 (la cellule les compte désormais à part).
8. **Jointure météo :** heure locale convertie en UTC par fuseau. Résultat : 0,2 à 0,3 % de vols sans météo par mois.

## 10. Notebook 2 : Neo4j Aura et résilience

### Préparer Aura (une seule fois)

1. Sur console.neo4j.io, cliquez sur *New instance*, puis choisissez **AuraDB Free**.
2. Téléchargez le fichier `Neo4j-xxxx.txt` : le mot de passe n'est affiché qu'une fois. Gardez-le hors du dépôt (il est dans `.gitignore`).
3. Dans Colab, ouvrez les Secrets (icône clé) et créez `NEO4J_AURA_URI` (`neo4j+s://…`), `NEO4J_USERNAME` et `NEO4J_AURA_PWD`. Activez l'accès du notebook.
4. Si l'instance est en pause, cliquez sur *Resume* dans la console, puis relancez le notebook 2. Vous aviez noté une pause après 72 h sans écriture et une suppression après 30 jours de pause : vérifiez la règle affichée dans votre console avant de la citer.

### Modèle de graphe

```
(:Airport {iata, name, lat, lon, pagerank, betweenness, trafic, cluster})
  -[:ROUTE {mois:'2025-11', nb_vols, nb_annules, retard_moyen, min_compagnie, min_meteo, min_nas, min_securite, min_avion_retard}]->
(:Airport)
(:Airport)-[:PERTURBE {z_ret, z_ann, groupe}]->(:Jour {date})
```

Pourquoi agréger : un nœud par vol représenterait environ 590 000 nœuds en novembre, au-delà de la limite Free. Les routes agrégées gardent toute l'information utile au réseau.

Pourquoi des contraintes d'unicité : elles créent l'index utilisé par `MERGE`, et elles empêchent les doublons si vous relancez.

Pourquoi networkx plutôt que GDS : la disponibilité de GDS n'est pas garantie sur Free, et 340 nœuds se calculent en quelques secondes. Les résultats sont réécrits dans Aura comme propriétés.

### Étapes et résultats obtenus

1. **Routes de novembre** (DuckDB), puis chargement par lots `UNWIND` de 2 000 lignes. Résultat obtenu : 5 741 routes entre 340 aéroports. Les comptes exacts sont maintenant écrits dans `metadata.json`.
2. **Centralités :** PageRank pondéré, intermédiarité (distance égale à 1/nb_vols), degré pondéré.
3. **Simulation :** retrait ciblé (PageRank, degré, intermédiarité) comparé à 20 retraits aléatoires, jusqu'à 30 hubs. Mesures : composante connexe et efficacité globale.
4. **Z-scores :** chaque aéroport est comparé à sa propre normale des mois précédents. Un aéroport est perturbé si son z de retard ou d'annulation dépasse 2. Contrôle sur octobre : 3,06 aéroports perturbés par jour en moyenne, contre 85 le 9 novembre.
5. **Jours critiques :** seuil de 16,8 aéroports (moyenne d'octobre + 3 écarts types). Jours retenus : du 7 au 13 novembre, le 20, le 29 et le 30 novembre. Du 7 au 13, les alertes viennent surtout des annulations (76 sur 85 le 9 novembre).
6. **Causes par épisode :** NAS à 0,361 du 7 au 13 novembre, contre 0,252 en temps normal. Météo à 0,124 les 29 et 30 novembre, contre 0,024. Le 20 novembre ne compte que 17 lignes et n'est pas interprétable.
7. **Impact :** le z_critique va de 4,3 à 10,7 du 8 au 13 novembre, contre 2,5 à 3,6 les 29 et 30. Les aéroports perturbés du 7 au 13 sont nettement plus structurants que des aéroports tirés au hasard.
8. **Écriture dans Aura :** nœuds `Jour`, relations `PERTURBE`, centralités, puis comptes par type de relation.

### Visualiser dans Aura

- **Query** (ancien Browser) : collez une requête de `queries.cypher`, passez en vue *Graph*, puis exportez en PNG.
- **Explore** (ancien Bloom) : utilisez la perspective par défaut et des règles de style. Taille des nœuds = `pagerank`, couleur = `cluster` ou `groupe`, épaisseur = `nb_vols`. L'affichage est limité à environ 1 000 nœuds.
- **Captures à faire :** routes principales, voisinage d'ORD, perturbés du 9 novembre, perturbés du 29 novembre, aéroports colorés par cluster.

## 11. Notebook 3 : machine learning

1. **Échantillon :** 1,5 million de vols, avec une graine fixe (`repeatable(42)`) et 10 colonnes seulement.
2. **Variables :** uniquement ce qui est connu avant le départ, plus le PageRank. Les cinq causes sont exclues (fuite d'information).
3. **Régression :** entraînement de janvier à juin, test sur juillet et août. On compare une référence (médiane), Ridge et un gradient boosting, avec le MAE et le R². Ces résultats sont à relancer, je ne les ai pas encore vus.
4. **Profil des aéroports :** calculé dans DuckDB, sur 139 aéroports d'au moins 5 000 vols.
5. **Clustering :** silhouette de 0,255 à k = 2 et stabilité de 1,00. Groupe 1 (91 aéroports, grands hubs, retard hérité dominant à 0,420, retard de 7,2 min). Groupe 0 (48 aéroports, retard de 10,6 min, part météo de 0,110, compagnie de 0,373).
6. **Géographie :** le groupe 0 est plus au nord (39,0° contre 35,2°, p = 0,0025), sans différence est-ouest nette (p = 0,31). L'hypothèse de l'hiver n'est pas démontrée.
7. **Option :** cluster écrit dans Aura, pour la couleur dans Explore.
8. **Figures ML pour débutant (ML 1 à 9) :** comparaison des modèles, prédit contre réel, distribution des erreurs, erreur par heure, importance des variables par permutation, silhouette, ACP, portrait des groupes, stabilité. Chaque figure est précédée d'une explication « comment lire » et « à quoi s'attendre ». Nouveaux fichiers : `data/predictions_test.csv` et `data/importance_variables.csv`.

## 12. Notebook 4 : visualisations

| Figure | Contenu | Ce qu'elle montre |
|---|---|---|
| 01 | causes par mois (barres empilées) | saisonnalité des causes |
| 02 | causes par compagnie | responsabilité déclarée par compagnie |
| 03 | carte, cause dominante (deux versions) | « avion en retard » masque la cause première |
| 04 | heatmap heure × jour | accumulation des retards dans la journée |
| 05 | courbes de la simulation (LCC, efficacité) | dépendance du réseau aux hubs |
| 06 | aéroports perturbés par jour | épisodes du 7 au 13 et du 29 au 30 novembre, seuil, bruit d'octobre |
| 07 | causes par épisode | NAS contre météo |
| 08 | perte réelle contre perte au hasard | criticité des jours |
| 09 | carte des clusters | géographie des groupes |
| 10 | captures Neo4j | structure du graphe |

## 13. Limites à garder dans le README

- **Causes déclaratives :** les compagnies attribuent elles-mêmes les causes. La météo ordinaire est classée en NAS, et seule la météo extrême est dans `WeatherDelay`.
- **Avion en retard :** c'est un retard hérité d'un vol précédent, pas une cause indépendante.
- **Fuite d'information :** les causes ne servent pas de variables d'entrée.
- **Fenêtre météo :** NOAA couvre du 1er janvier au 20 août 2025. La résilience de novembre est donc étudiée sans météo. Les 3 aéroports sans station sont listés dans `metadata.json`.
- **Aura Free :** l'instance se met en pause sans activité, et les notebooks sont idempotents.
- **Rattachement :** les causes, qui portent sur l'arrivée, sont attribuées à l'aéroport de départ.
- **Interprétation :** il s'agit de corrélations. Le lien avec la réduction de vols de la FAA est une hypothèse cohérente avec la hausse des annulations, pas une preuve.
