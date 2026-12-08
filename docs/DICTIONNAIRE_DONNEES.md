# Dictionnaire des données

## Vols : `parquet/flights/year=2025/month=MM.parquet` (source BTS, 21 colonnes)
| Colonne | Description |
|---|---|
| `FlightDate` | date du vol |
| `Reporting_Airline` | code de la compagnie |
| `Tail_Number`, `Flight_Number_Reporting_Airline` | immatriculation de l'avion et numéro de vol |
| `Origin`, `Dest` | aéroports de départ et d'arrivée (IATA) |
| `CRSDepTime`, `DepTime`, `CRSArrTime`, `ArrTime` | heures prévues et réelles (heure locale, format HHMM) |
| `DepDelay`, `ArrDelay` | retard au départ et à l'arrivée (minutes) |
| `Cancelled`, `CancellationCode` | annulation (A = compagnie, B = météo, C = NAS, D = sécurité) |
| `Diverted` | vol dérouté |
| `Distance` | distance en miles |
| `CarrierDelay` | minutes de retard dues à la compagnie |
| `WeatherDelay` | minutes dues à la météo extrême |
| `NASDelay` | minutes dues au système aérien national (trafic, météo ordinaire) |
| `SecurityDelay` | minutes dues à la sécurité |
| `LateAircraftDelay` | minutes dues à l'avion arrivé en retard d'un vol précédent |

Les causes ne sont renseignées que pour les vols arrivés avec au moins 15 minutes de retard.

## Météo : `parquet/weather.parquet` (source NOAA ISD)
| Colonne | Description |
|---|---|
| `sid` | identifiant de station USAF-WBAN (11 chiffres) |
| `hour` | heure ronde en UTC |
| `wind_ms` | vitesse du vent (m/s), moyenne horaire |
| `temp_c` | température (°C) |
| `vis_m` | visibilité (m) |

## Fichiers de résultats (`data/` sur Drive, copiés dans `resultats/`)
| Fichier | Contenu |
|---|---|
| `metadata.json` | périodes, seuils, comptes et scores (fichier de référence du projet) |
| `simulation_resilience.csv` | taille de la plus grande composante après chaque retrait de hub |
| `serie_novembre.csv`, `serie_octobre.csv` | nombre d'aéroports perturbés par jour |
| `parts_causes_groupes.csv` | part de chaque cause selon l'épisode |
| `impact_jours.csv` | z-score d'impact réseau par jour critique |
| `importance_variables.csv` | importance des variables (permutation) |
| `scores_regression.csv` | MAE et R² de chaque modèle |

Correspondance aéroport et station : `parquet/airport_station.parquet` (`iata`, `sid`, `dist_km`, `heures`).
