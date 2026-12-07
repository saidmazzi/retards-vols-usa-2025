# Modèle du graphe Neo4j

```mermaid
graph LR
    A((Airport)) -- ROUTE --> B((Airport))
    A -- PERTURBE --> J((Jour))
```

## Nœuds
| Label | Propriété | Type | Description |
|---|---|---|---|
| Airport | `iata` | texte (unique) | code IATA, par exemple ATL |
| | `name` | texte | nom de l'aéroport |
| | `lat`, `lon` | décimal | coordonnées |
| | `pagerank` | décimal | importance dans le réseau (networkx) |
| | `betweenness` | décimal | rôle de passage obligé |
| | `trafic` | entier | nombre de vols |
| | `cluster` | entier ou null | groupe KMeans (1 = 91 grands hubs, 0 = 48 aéroports météo et compagnie), null si moins de 5 000 vols |
| Jour | `date` | texte (unique) | jour perturbé, par exemple '2025-11-09' |

## Relations
| Type | Sens | Propriétés |
|---|---|---|
| ROUTE | Airport → Airport | `mois`, `nb_vols`, `nb_annules`, `retard_moyen`, `min_compagnie`, `min_meteo`, `min_nas`, `min_securite`, `min_avion_retard` |
| PERTURBE | Airport → Jour | `z_ret` et `z_ann` (z-scores du retard et des annulations), `groupe` (épisode) |

## Contraintes
```cypher
CREATE CONSTRAINT airport_iata IF NOT EXISTS FOR (a:Airport) REQUIRE a.iata IS UNIQUE;
CREATE CONSTRAINT jour_date   IF NOT EXISTS FOR (j:Jour)    REQUIRE j.date IS UNIQUE;
```

## Pourquoi un graphe ?
Un réseau aérien est un graphe : les aéroports sont les nœuds et les routes les arêtes. Neo4j répond directement à des questions difficiles en SQL, par exemple : « quel est le plus court chemin entre deux aéroports ? », « quels aéroports voisins ont été perturbés le même jour ? » ou « que perd-on si un hub disparaît ? ».
