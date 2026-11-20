# TP3 — Jeu de dames

Jeu à deux joueurs dans le terminal, en Python 3.10 ou plus récent.
Les huit étapes du TP sont implémentées, avec les commandes bonus de sauvegarde.

## Jouer sous Windows

L'environnement `.venv` est prêt, avec Python 3.13 et pytest. Depuis ce dossier :

```powershell
.\.venv\Scripts\python.exe main.py
```

Pour activer l'environnement dans PowerShell si les scripts sont autorisés :

```powershell
.\.venv\Scripts\Activate.ps1
python main.py
```

L'appel direct à `.venv\Scripts\python.exe` fonctionne sans activation ni changement
de la politique d'exécution. VS Code est configuré pour cet interpréteur.

## Commandes

- `d4 e5`, `d4-e5` ou `c5xe7` : jouer un coup.
- `sauver` : enregistrer la position et le trait dans `partie.json`.
- `reprendre` : charger `partie.json` et poursuivre la partie.
- `quitter` : terminer le programme. Ctrl+C ou la fin de l'entrée terminent aussi la partie.

Les blancs commencent. `P` et `D` représentent les pions et dames blancs ;
`p` et `d`, les noirs. Les points indiquent les cases noires libres.
Les prises sont obligatoires, y compris en arrière pour les pions. Les dames
se déplacent et prennent à distance. Un pion devient dame sur la dernière ligne.
Un joueur qui ne peut plus jouer perd.

Conformément au TP : une seule prise par tour, sans rafle ni règle de majorité.
La sauvegarde contient la position et le trait, sans historique ; la numérotation
des coups recommence à 1 après une reprise.

## Tests

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Le dossier temporaire reste ainsi dans le projet. Les tests couvrent les huit
étapes, la sauvegarde/reprise dans le terminal et les erreurs de chargement.

## Recréer l'environnement

Avec Python 3.10+ installé :

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Sur cette machine, l'alias Windows Store `python` n'était pas utilisable.
Un runtime local se trouve donc dans `.python`, et uv dans `.tools`.
Pour recréer `.venv` avec ces outils :

```powershell
$env:UV_PYTHON_INSTALL_DIR = Join-Path $PWD '.python'
$env:UV_CACHE_DIR = Join-Path $PWD '.tools/cache'
.\.tools\uv.exe venv --python 3.13 .venv
.\.tools\uv.exe pip install --python .venv/Scripts/python.exe -r requirements.txt
```

Le jeu utilise uniquement la bibliothèque standard ; pytest sert aux tests.
Les environnements, outils locaux et sauvegardes sont exclus par `.gitignore`.
