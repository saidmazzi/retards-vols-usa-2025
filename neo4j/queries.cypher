// 0. Contrôle du volume (comparer aux limites Aura Free)
MATCH (n) RETURN labels(n)[0] AS type, count(*) AS n;
MATCH ()-[r]->() RETURN type(r) AS type, count(*) AS n;

// 1. Les 20 hubs par PageRank
MATCH (a:Airport) RETURN a.iata, a.name, round(a.pagerank*1000)/1000 AS pagerank, a.trafic
ORDER BY a.pagerank DESC LIMIT 20;

// 2. Réseau des routes principales (affichage graphe, < 1 000 nœuds)
MATCH (a:Airport)-[r:ROUTE {mois:'2025-11'}]->(b:Airport)
WHERE r.nb_vols >= 300 RETURN a, r, b LIMIT 1000;

// 3. Voisinage d'un hub
MATCH (a:Airport {iata:'ORD'})-[r:ROUTE]-(b) RETURN a, r, b;

// 4. Aéroports perturbés un jour critique
MATCH (a:Airport)-[p:PERTURBE]->(j:Jour {date:'2025-11-09'}) RETURN a, p, j;

// 5. Nombre de jours perturbés par aéroport et par épisode
MATCH (a:Airport)-[p:PERTURBE]->(:Jour)
RETURN a.iata, p.groupe, count(*) AS jours ORDER BY jours DESC LIMIT 25;

// 6. Routes entre deux aéroports perturbés le même jour (propagation)
MATCH (a)-[:PERTURBE]->(j:Jour {date:'2025-11-09'})<-[:PERTURBE]-(b), (a)-[r:ROUTE]->(b)
RETURN a.iata, b.iata, r.nb_vols, r.nb_annules ORDER BY r.nb_vols DESC LIMIT 25;

// 7. Routes les plus annulées en novembre
MATCH (a)-[r:ROUTE]->(b) WHERE r.nb_vols >= 100
RETURN a.iata, b.iata, r.nb_vols, r.nb_annules, round(100.0*r.nb_annules/r.nb_vols,1) AS pct
ORDER BY pct DESC LIMIT 20;

// 8. Aéroports par groupe de clustering
MATCH (a:Airport) WHERE a.cluster IS NOT NULL
RETURN a.cluster, count(*) AS n, collect(a.iata)[..10] AS exemples;
