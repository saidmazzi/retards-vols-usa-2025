"""Contrôles automatiques du dépôt (lancés par GitHub Actions à chaque push).

1. Le notebook est un JSON valide et chaque cellule de code est du Python correct.
2. Aucun secret n'est présent (mot de passe Neo4j, jeton GitHub, URI Aura réelle).
3. Aucun fichier trop lourd (> 20 Mo) ni fichier de données brutes.
Usage : python scripts/verifier_depot.py
"""
import ast, json, re, sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
erreurs = []

# 1. Notebooks
for nb_path in RACINE.glob("notebooks/*.ipynb"):
    nb = json.loads(nb_path.read_text(encoding="utf-8"))
    for i, c in enumerate(nb["cells"]):
        if c["cell_type"] != "code":
            continue
        src = "".join(c["source"])
        # on retire les commandes Colab (!pip, %time...) qui ne sont pas du Python
        code = "\n".join("" if l.lstrip().startswith(("!", "%")) else l for l in src.splitlines())
        try:
            ast.parse(code)
        except SyntaxError as e:
            erreurs.append(f"{nb_path.name} cellule {i} : erreur de syntaxe ligne {e.lineno}")
    print(f"OK notebook {nb_path.name} : {len(nb['cells'])} cellules")

# 2. Secrets
MOTIFS = {
    "jeton GitHub": r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}",
    "URI Aura réelle": r"neo4j\+s://[0-9a-f]{8}\.databases\.neo4j\.io",
    "mot de passe en clair": r"(NEO4J_PASSWORD|password)\s*=\s*['\"][^'\"]{8,}['\"]",
}
for f in RACINE.rglob("*"):
    if f.is_dir() or ".git" in f.parts or f.suffix in {".png", ".jpg", ".zip"}:
        continue
    if f.name.startswith("Neo4j-") and f.suffix == ".txt":
        erreurs.append(f"fichier d'identifiants Neo4j présent : {f.name}")
    texte = f.read_text(encoding="utf-8", errors="ignore")
    for nom, motif in MOTIFS.items():
        if re.search(motif, texte):
            erreurs.append(f"{nom} détecté dans {f.relative_to(RACINE)}")

# 3. Taille et données brutes
for f in RACINE.rglob("*"):
    if f.is_file() and ".git" not in f.parts:
        if f.stat().st_size > 20e6:
            erreurs.append(f"fichier trop lourd (> 20 Mo) : {f.relative_to(RACINE)}")
        if f.suffix in {".parquet", ".zip"}:
            erreurs.append(f"donnée brute à ne pas versionner : {f.relative_to(RACINE)}")

if erreurs:
    print("\n".join("ERREUR " + e for e in erreurs)); sys.exit(1)
print("Tous les contrôles sont passés.")
