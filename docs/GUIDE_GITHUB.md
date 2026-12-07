# Publier le projet sur GitHub, étape par étape

Ce guide part de zéro et ne demande **aucune installation sur votre PC**. Tout se fait dans le navigateur et dans Google Colab. Comptez environ 1 h 30 la première fois.

---

## Étape 0 : ce qu'un recruteur regarde en 30 secondes
1. Votre **profil** : photo, bio claire, dépôts épinglés.
2. Le **haut du README** : titre, phrase de résumé, schéma, résultats chiffrés.
3. Un dépôt **propre** : dossiers rangés, aucun mot de passe, aucun fichier de 500 Mo, une coche verte (contrôles réussis).

Le dépôt fourni (`retards-vols-usa-2025.zip`) remplit déjà les points 2 et 3. Il ne reste qu'à le mettre en ligne et à le personnaliser.

---

## Étape 1 : préparer le compte GitHub (15 min)
1. Allez sur [github.com](https://github.com) → *Sign up* (ou connectez-vous).
2. **Pseudo** : choisissez un pseudo professionnel, par exemple `said-mazzi` ou `smazzi-data`. Évitez les chiffres au hasard. Il apparaîtra dans toutes vos URL.
3. Cliquez sur votre avatar → *Settings* → *Public profile* :
   - **Name** : Said Mazzi
   - **Bio** : `Data Analyst en formation · SQL, Python, Neo4j, Power BI · Big Data cloud`
   - **Location** : Île-de-France, France
   - **Social accounts** : votre lien LinkedIn
   - **Photo** : une photo professionnelle, la même que sur LinkedIn
4. *Settings → Password and authentication* → activez la **double authentification (2FA)**. GitHub l'exige pour publier.
5. *Settings → Emails* → cochez **Keep my email addresses private**. Vos commits utiliseront alors une adresse `@users.noreply.github.com`.

---

## Étape 2 : créer le dépôt (5 min)
1. En haut à droite, cliquez sur **+** → *New repository*.
2. Remplissez :
   | Champ | Valeur |
   |---|---|
   | Repository name | `retards-vols-usa-2025` |
   | Description | `Pipeline Big Data cloud : 7 M de vols US 2025, météo NOAA, Neo4j Aura, ML (causes de retard et résilience du réseau)` |
   | Visibilité | **Public** |
   | Add a README / .gitignore / license | **ne rien cocher**, ces fichiers sont déjà dans le zip |
3. Cliquez sur *Create repository*. GitHub affiche une page vide avec le lien « uploading an existing file ».

---

## Étape 3 : personnaliser les fichiers avant l'envoi (10 min)
1. Décompressez `retards-vols-usa-2025.zip`. Il pèse moins de 1 Mo et tient sans problème sur votre PC, mais vous pouvez aussi le décompresser dans Google Drive.
2. Ouvrez `README.md` avec le Bloc-notes et faites *Édition → Remplacer* :
   - `VOTRE_PSEUDO` → votre pseudo GitHub (le texte apparaît 4 fois)
   - `VOTRE-PROFIL` → la fin de votre URL LinkedIn
3. Faites de même dans le notebook : la variable `REPO` de la Partie 5 doit correspondre au nom du dépôt choisi à l'étape 2.

> Vous pouvez aussi faire ces remplacements après l'envoi, directement sur GitHub : ouvrez le fichier, cliquez sur le crayon, modifiez, puis *Commit changes*.

---

## Étape 4 : envoyer les fichiers

### Méthode A, la plus simple : glisser-déposer dans le navigateur
1. Sur la page du dépôt vide, cliquez sur **uploading an existing file**.
2. Sélectionnez **le contenu** du dossier décompressé (pas le dossier lui-même) et glissez-le dans la page : `README.md`, `LICENSE`, `CHANGELOG.md`, `requirements.txt`, ainsi que les dossiers `notebooks/`, `neo4j/`, `docs/`, `figures/`, `captures/`, `resultats/` et `scripts/`.
3. En bas, dans *Commit changes*, saisissez le message `Version 2.0 du projet`, puis cliquez sur **Commit changes**.
4. **Vérifiez les fichiers cachés.** Windows et macOS n'envoient pas toujours les fichiers qui commencent par un point. Si `.gitignore` ou `.github/` n'apparaissent pas dans la liste :
   - *Add file → Create new file* → tapez le nom `.gitignore` → collez le contenu du fichier du zip → *Commit changes*.
   - *Add file → Create new file* → tapez `.github/workflows/verification.yml`. La barre oblique crée les dossiers automatiquement. Collez le contenu, puis *Commit changes*.

### Méthode B, plus professionnelle : Git depuis Colab
Ouvrez un nouveau notebook Colab, puis :
```python
from google.colab import userdata
USER, TOKEN = userdata.get("GITHUB_USER"), userdata.get("GITHUB_TOKEN")   # voir l'étape 6
!git clone https://{USER}:{TOKEN}@github.com/{USER}/retards-vols-usa-2025.git
# importez le zip dans /content (icône dossier), puis :
!unzip -o -q retards-vols-usa-2025.zip -d /content
%cd /content/retards-vols-usa-2025
!git config user.name "{USER}"
!git config user.email "{USER}@users.noreply.github.com"
!git add -A && git commit -m "Version 2.0 du projet" && git push
```
Les commandes `git add`, `git commit` et `git push` sont les gestes de base attendus en entreprise. Savoir les expliquer est un plus en entretien.

---

## Étape 5 : vérifier les contrôles automatiques (2 min)
1. Ouvrez l'onglet **Actions** du dépôt. Le workflow « Vérification du dépôt » se lance tout seul.
2. Une **coche verte** signifie que le notebook est valide, sans secret ni fichier trop lourd. Le badge « Vérification » du README devient vert.
3. Une **croix rouge** signifie un problème : cliquez dessus et lisez la ligne `ERREUR ...`, qui indique le fichier en cause. Corrigez-le, puis faites un nouveau commit.

---

## Étape 6 : créer le jeton pour publier depuis Colab (5 min)
1. GitHub → avatar → *Settings* → *Developer settings* → *Personal access tokens* → **Fine-grained tokens** → *Generate new token*.
2. Remplissez :
   - **Token name** : `colab-vols`
   - **Expiration** : 90 jours
   - **Repository access** : *Only select repositories* → `retards-vols-usa-2025`
   - **Permissions → Repository permissions → Contents** : *Read and write*
3. Cliquez sur *Generate token* et copiez le jeton (`github_pat_...`). Il ne s'affiche qu'une seule fois.
4. Dans Colab, ouvrez l'icône **clé** (Secrets) → *Add new secret* :
   - `GITHUB_TOKEN` = le jeton
   - `GITHUB_USER` = votre pseudo
   - Activez « Notebook access ».

> Ne collez jamais le jeton dans une cellule. Le contrôle automatique de l'étape 5 bloquerait d'ailleurs le dépôt s'il en trouvait un.

---

## Étape 7 : exécuter le projet et publier les résultats (environ 1 h, surtout de l'attente)
1. Sur GitHub, ouvrez `notebooks/projet_vols_2025_complet.ipynb` et cliquez sur le badge **Open in Colab** du README.
2. Exécutez la cellule 0, puis les Parties 1 à 4.
   - **Si les figures affichent « PNG ignoré »** (déjà exécuté avec l'ancienne cellule 0) : inutile de tout relancer. Exécutez la nouvelle cellule 0, redémarrez la session si elle l'affiche, relancez la cellule 0, puis lancez la cellule « Réparer l'export PNG ». Elle recrée les 18 PNG à partir des HTML de Drive.
   - **Solution manuelle :** survolez une figure dans Colab, cliquez sur l'icône appareil photo (« Download plot as a png »), renommez le fichier comme la figure (par exemple `01_causes_par_mois.png`), puis envoyez-le dans `figures/` sur GitHub (*Add file → Upload files*).
3. Exécutez la **Partie 5**. Elle copie les PNG de `figures/`, `metadata.json` et les petits CSV dans `resultats/`, puis fait le push. Rafraîchissez GitHub : les figures sont en ligne.
4. **Enregistrer le notebook avec ses résultats :** dans Colab, *Fichier → Enregistrer une copie dans GitHub* → dépôt `retards-vols-usa-2025`, chemin `notebooks/projet_vols_2025_complet.ipynb`, message `Notebook exécuté`. Décochez « Include a link to Colaboratory » si vous préférez garder le badge du README.
   - Si GitHub affiche « Sorry, something went wrong » sur le notebook, il est probablement trop lourd à cause des sorties Plotly. Dans Colab, effacez la sortie des seules cellules de figures (clic droit → *Effacer la sortie*), puis enregistrez de nouveau. Les PNG du dossier `figures/` suffisent pour montrer les graphiques.

---

## Étape 8 : ajouter les captures Neo4j (10 min)
1. Faites les captures dans Aura : Query (schéma), Bloom (scène groupes × PageRank), Dashboards. **Floutez l'URL de l'instance** (`xxxx.databases.neo4j.io`).
2. Nommez les fichiers `figure10_bloom_groupes_pagerank.png`, `neo4j_schema.png` et `neo4j_dashboard.png`.
3. Sur GitHub, ouvrez le dossier `captures/` → *Add file → Upload files* → glissez les images → *Commit changes*.

---

## Étape 9 : finaliser le README (10 min)
1. Les **scores de régression réels** sont écrits automatiquement par la Partie 5 dans le tableau « Scores de régression » du README, entre les balises `SCORES_DEBUT` et `SCORES_FIN`. Vérifiez qu'ils ne contiennent plus « à venir ». Sinon, relancez la Partie 3, puis la Partie 5.
2. Ouvrez `README.md` → crayon :
   - Supprimez les balises `<!--` et `-->` autour des 3 images pour qu'elles s'affichent.
3. Commit avec le message `README : résultats et figures`.
4. Vérifiez sur la page du dépôt que le schéma **Mermaid** s'affiche bien sous forme de diagramme (GitHub le dessine automatiquement).

---

## Étape 10 : la fiche « About » et les topics (3 min)
Sur la page du dépôt, cliquez sur la roue dentée à côté de **About** :
- **Description** : celle de l'étape 2.
- **Topics** (mots-clés qui rendent le dépôt trouvable) : `data-analysis` `big-data` `neo4j` `duckdb` `google-colab` `machine-learning` `scikit-learn` `plotly` `graph-database` `aviation` `parquet` `data-engineering`
- Décochez *Packages* et *Deployments* s'ils sont vides.

---

## Étape 11 : créer une release v2.0.0 (3 min)
1. Colonne de droite → *Releases* → *Create a new release*.
2. Remplissez :
   - **Tag** : `v2.0.0` (*Create new tag*)
   - **Titre** : `Version 2.0 – notebook unique et architecture Big Data`
   - **Description** : collez la section v2.0.0 de `CHANGELOG.md`.
3. Cliquez sur *Publish release*. Une version datée montre une démarche de livraison professionnelle.

---

## Étape 12 : la vitrine de votre profil (15 min)
1. Créez un dépôt **portant exactement le nom de votre pseudo** (par exemple `said-mazzi/said-mazzi`), public, avec la case *Add a README* cochée.
2. Remplacez son contenu par :
```markdown
# Said Mazzi – Data Analyst

Data Analyst en formation (AJC Formation, 399 h). J'aime transformer de gros volumes de données publiques en décisions claires.

### Projets phares
| Projet | Stack | Résumé |
|---|---|---|
| [Retards et résilience du réseau aérien US 2025](https://github.com/VOTRE_PSEUDO/retards-vols-usa-2025) | Colab · DuckDB · Neo4j · scikit-learn · Plotly | 7 M de vols, météo NOAA, jours critiques, clustering d'aéroports |
| Tableau de bord IRVE | SQL · Tableau | Nettoyage open data et bornes de recharge |
| TP Velib | MongoDB Atlas · Folium · Tableau | Requêtes géospatiales |

### Compétences
SQL (MySQL, DuckDB) · Python (pandas, scikit-learn) · Neo4j / Cypher · MongoDB · Spark · Power BI · Tableau · Qlik Sense · MicroStrategy · Git

[LinkedIn](https://www.linkedin.com/in/VOTRE-PROFIL)
```
3. Sur votre profil → *Customize your pins* → épinglez `retards-vols-usa-2025` en premier.

---

## Étape 13 : faire vivre le dépôt
- **Un commit = une modification claire**, avec un message à l'infinitif : `Ajouter la carte des clusters`, `Corriger l'échantillon ML 2`.
- Pour une évolution importante, créez une branche (*branch → New branch* `amelioration-meteo`), puis ouvrez une *Pull request* vers `main` : les contrôles automatiques s'y lancent aussi.
- Utilisez l'onglet *Issues* pour noter les idées (« Ajouter les mois de septembre à décembre quand NOAA sera à jour »). Cela montre une démarche de suivi de projet.
- Mettez à jour `CHANGELOG.md` à chaque version.

---

## Étape 14 : le partager sur LinkedIn
Modèle de publication :
> J'ai terminé un projet Big Data 100 % cloud sur **7 millions de vols** américains de 2025 : jointure avec la météo NOAA, base graphe Neo4j Aura et machine learning.
> Résultat marquant : du 7 au 13 novembre, la part des retards dus au système aérien (NAS) est passée de 25 % à 36 %, et le 9 novembre, 85 aéroports étaient perturbés.
> Stack : Colab, DuckDB, Parquet, Neo4j, scikit-learn, Plotly. Coût : 0 €.
> Code et architecture : [lien du dépôt]

Ajoutez la capture Bloom ou le schéma d'architecture comme image.

---

## Liste de contrôle finale
- [ ] Profil complet (photo, bio, LinkedIn, 2FA)
- [ ] Dépôt public `retards-vols-usa-2025` avec la description et les topics
- [ ] `VOTRE_PSEUDO` et `VOTRE-PROFIL` remplacés partout
- [ ] `.gitignore` et `.github/workflows/verification.yml` présents
- [ ] Coche verte dans *Actions*
- [ ] Figures PNG dans `figures/`, captures floutées dans `captures/`
- [ ] Scores de régression réels dans le README (remplis par la Partie 5)
- [ ] Release `v2.0.0`
- [ ] Dépôt épinglé sur le profil

## Erreurs fréquentes
| Symptôme | Cause | Solution |
|---|---|---|
| `remote: Permission denied` ou erreur 403 au push | jeton sans le droit *Contents : write* ou expiré | recréer le jeton (étape 6) |
| `fatal: could not read Username` | secret `GITHUB_USER` absent ou accès au notebook non activé | icône clé → activer l'accès |
| `Updates were rejected` | le dépôt a changé sur GitHub (modification dans le navigateur) | lancer `git pull`, puis `git push` (la Partie 5 fait le pull automatiquement) |
| Fichier refusé (> 25 Mo dans le navigateur, > 100 Mo en Git) | Parquet ou zip envoyé par erreur | le supprimer : les données restent sur Drive |
| Notebook non affiché sur GitHub | sorties Plotly trop lourdes | effacer les sorties des figures (étape 7) |
| Croix rouge dans *Actions* | secret ou erreur de syntaxe détectés | lire la ligne `ERREUR` et corriger |
| Mot de passe publié par erreur | — | **changer immédiatement** le mot de passe Aura ou révoquer le jeton. Supprimer le fichier ne suffit pas, car il reste dans l'historique Git. |
