# Scène Bloom : couleur = groupe, taille = PageRank

## Phrase de recherche (Perspective → Saved Cypher → Add)
- **Nom :** `Réseau par groupe`
```cypher
MATCH p = (a:Airport)-[r:ROUTE]->(b:Airport)
WHERE a.cluster IS NOT NULL AND b.cluster IS NOT NULL AND r.nb_vols >= 300
RETURN p
```

## Style des nœuds Airport
| Onglet | Réglage |
|---|---|
| Default | couleur gris clair, texte `iata` |
| Rule-based 1 | `cluster`, valeurs uniques, Apply color : 1 = bleu (91 grands hubs : ORD, DEN, ATL, DFW…), 0 = orange (48 aéroports météo et compagnie : DTW, MSP, HNL…) |
| Rule-based 2 | `pagerank`, plage (range), Apply size : de 0.5x à 4x |

## Style des relations ROUTE
| Onglet | Réglage |
|---|---|
| Default | gris clair |
| Rule-based | `nb_vols`, plage (range), Apply size : de 1x à 3x |

## Export
Menu « … » de la scène → Export visualization → PNG, à enregistrer sous `captures/figure10_bloom_groupes_pagerank.png`.

Vérification dans Query avant le style : `MATCH (a:Airport) WHERE a.cluster IS NOT NULL RETURN a.cluster, count(*)`. Résultat attendu : cluster 1 = 91, cluster 0 = 48. Les numéros 0 et 1 sont arbitraires (KMeans) : si une nouvelle exécution les inverse, inversez les couleurs.
