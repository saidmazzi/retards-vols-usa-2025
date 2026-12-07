# Résultats détaillés

Valeurs relevées dans l'exécution complète du notebook dans Colab (exports PDF du 7 décembre 2026). Une fois le notebook relancé, `metadata.json` et les CSV de ce dossier sont mis à jour automatiquement par la Partie 5.

## 1. Extraction et qualité
| Contrôle | Valeur |
|---|---|
| Vols | 7 001 619 |
| Non annulés | 6 898 743 |
| Avec causes | 1 534 638 |
| Retards ≥ 15 min sans cause | 0 |
| Somme des causes ≠ retard | 14 (les 14 vols dont toutes les causes valent 0) |
| Aéroports | 352, 0 sans coordonnées |
| Sans station candidate à 30 km | XWA |
| Station de test ABE | 5 715 heures, du 1er janvier au 27 août 2025 |

### Météo
| Mesure | Valeur |
|---|---|
| Aéroports avec météo | 349 |
| Sans météo | 3 : BQN, WYS, XWA |
| Distance à la station | médiane 0,7 km, moyenne 0,9 km, max 25,9 km (HDN) |
| Heures de mesure | médiane 5 542, min 4 860, max 5 545 |

| Mois | Vols non annulés joints | Sans météo |
|---|---|---|
| 1 | 523 435 | 0,2 % |
| 2 | 497 479 | 0,2 % |
| 3 | 593 949 | 0,2 % |
| 4 | 579 036 | 0,2 % |
| 5 | 599 304 | 0,2 % |
| 6 | 601 839 | 0,3 % |
| 7 | 615 955 | 0,2 % |
| 8 (jusqu'au 20) | 369 438 | 0,2 % |

## 2. Neo4j Aura et résilience
- **Graphe :** 365 nœuds (340 Airport, 25 Jour) et 6 215 relations (5 741 ROUTE, 474 PERTURBE).

### Centralités (top 10 par PageRank)
| IATA | PageRank | Intermédiarité | Trafic |
|---|---|---|---|
| ORD | 0,0492 | 0,407 | 57 420 |
| DEN | 0,0475 | 0,282 | 50 575 |
| DFW | 0,0473 | 0,248 | 50 066 |
| ATL | 0,0373 | 0,203 | 51 759 |
| PHX | 0,0252 | 0,059 | 33 799 |
| CLT | 0,0236 | 0,057 | 29 882 |
| LAX | 0,0211 | 0,073 | 30 844 |
| SEA | 0,0207 | 0,130 | 25 226 |
| LAS | 0,0204 | 0,029 | 28 880 |
| MCO | 0,0187 | 0,046 | 26 404 |

### Simulation de retrait (efficacité globale)
| Aéroports retirés | Aléatoire | Degré | Intermédiarité | PageRank |
|---|---|---|---|---|
| 0 | 0,458 | 0,458 | 0,458 | 0,458 |
| 10 | 0,451 | 0,245 | 0,224 | 0,245 |
| 30 | 0,431 | 0,117 | 0,116 | 0,116 |

### Jours perturbés de novembre
- **Référence :** 119 aéroports suivis. En octobre, 3,06 aéroports perturbés par jour en moyenne (écart type 4,58, médiane 1, maximum 23).
- **Seuil critique :** moyenne + 3 écarts types = 16,8 aéroports. Jours critiques : 7 au 13, 20, 29 et 30 novembre.

| Jour | Perturbés | Par retard | Par annulation | Annulations |
|---|---|---|---|---|
| 6 nov. | 1 | 1 | 0 | 115 |
| 7 nov. | 21 | 2 | 19 | 731 |
| 8 nov. | 55 | 22 | 46 | 1 161 |
| 9 nov. | 85 | 41 | 76 | 2 332 |
| 10 nov. | 70 | 27 | 65 | 1 817 |
| 11 nov. | 36 | 0 | 36 | 846 |
| 12 nov. | 23 | 0 | 23 | 573 |
| 13 nov. | 29 | 1 | 29 | 698 |
| 14 nov. | 13 | 0 | 13 | 415 |
| 15 nov. | 4 | 0 | 4 | 208 |
| 16 nov. | 0 | 0 | 0 | 62 |

### Parts des causes par épisode
| Groupe | Compagnie | Météo | NAS | Sécurité | Avion en retard | Lignes |
|---|---|---|---|---|---|---|
| normal | 0,332 | 0,024 | 0,252 | 0,001 | 0,390 | 3 096 |
| 7 au 13 nov. | 0,235 | 0,036 | 0,361 | 0,001 | 0,368 | 319 |
| 20 nov. | 0,134 | 0,255 | 0,181 | 0,000 | 0,430 | 17 |
| retours de Thanksgiving | 0,268 | 0,124 | 0,242 | 0,000 | 0,365 | 82 |
| autre | 0,186 | 0,101 | 0,208 | 0,006 | 0,500 | 56 |

### Codes d'annulation (A = compagnie, B = météo, C = NAS, D = sécurité)
| Groupe | A | B | C | D |
|---|---|---|---|---|
| 7 au 13 nov. | 1 044 | 679 | 3 650 | 0 |
| 20 nov. | 3 | 357 | 81 | 0 |
| retours de Thanksgiving | 99 | 1 390 | 69 | 0 |
| autre | 35 | 121 | 151 | 19 |

### Impact sur le réseau (8 jours les plus exposés)
| Jour | Aéroports perturbés | Exposition | Perte d'efficacité | Perte au hasard | z | Composante connexe |
|---|---|---|---|---|---|---|
| 9 nov. | 85 | 0,916 | 0,640 | 0,123 | 5,89 | 0,473 |
| 10 nov. | 70 | 0,832 | 0,565 | 0,103 | 6,75 | 0,545 |
| 8 nov. | 55 | 0,782 | 0,466 | 0,088 | 4,25 | 0,626 |
| 11 nov. | 36 | 0,529 | 0,418 | 0,032 | 8,97 | 0,668 |
| 13 nov. | 29 | 0,509 | 0,404 | 0,028 | 10,74 | 0,695 |
| 30 nov. | 38 | 0,452 | 0,233 | 0,064 | 2,48 | 0,786 |
| 12 nov. | 23 | 0,449 | 0,341 | 0,046 | 5,00 | 0,758 |
| 29 nov. | 44 | 0,427 | 0,222 | 0,047 | 3,63 | 0,778 |

## 3. Machine learning
- **Échantillon :** 1 494 944 vols et 11 colonnes, 0,34 Go en mémoire. Entraînement de janvier à juin, test sur juillet et août.

| Modèle | MAE (min) | R² |
|---|---|---|
| Référence (médiane) | 28,4 | – |
| Ridge | 30,1 | 0,006 |
| Gradient boosting | 29,8 | 0,042 |

- **Importance des variables (par ordre décroissant) :** heure de départ, visibilité, jour de la semaine, aéroport de départ, compagnie, distance, vent, mois, météo disponible, PageRank, température.

### Clustering
| Mesure | Valeur |
|---|---|
| Aéroports | 139 (7 variables) |
| Silhouette | k = 2 : 0,255 ; k = 3 : 0,246 ; k = 4 : 0,245 ; k = 5 : 0,232 |
| Stabilité ARI (7 graines) | 1,0 pour toutes |
| Axes de l'ACP | axe 1 : 33 % de l'information, axe 2 : 21 % |

| Groupe | Aéroports | Vols moyens | Retard moyen | Compagnie | Météo | NAS | Avion en retard |
|---|---|---|---|---|---|---|---|
| 0 | 48 | 15 239 | 10,6 min | 0,373 | 0,110 | 0,200 | 0,314 |
| 1 | 91 | 64 138 | 7,2 min | 0,306 | 0,052 | 0,222 | 0,420 |

- **Groupe 0 :** DTW, MSP, HNL, MKE, OKC, GRR, TUL, DSM. **Groupe 1 :** ORD, DEN, ATL, DFW, PHX, CLT, LAX, LAS.
- **Géographie :** latitude médiane de 39,0° (groupe 0) contre 35,2° (groupe 1), p = 0,0025. Longitude médiane de −92,7° contre −86,7°, p = 0,31.
- **Écriture dans Aura :** cluster 1 = 91 aéroports, cluster 0 = 48.

## 4. Point technique : export PNG
Toutes les figures ont donné « PNG ignoré » : Colab fournit Plotly 5.24.1, incompatible avec kaleido 1.5.2. Les HTML sont bien sur Drive. La cellule 0 met désormais à jour Plotly (6.1.1 ou plus) et kaleido, et la cellule « Réparer l'export PNG » recrée les PNG à partir des HTML, sans refaire les calculs.
