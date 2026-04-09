# In‑Space Manufacturing — Research Brief

This folder contains a one‑page brief on in‑space manufacturing (ISM) intended for quick review and GitHub Pages deployment.

Files
- `index.html` — static one‑page brief (ready for GitHub Pages)
- `style.css` — styling for the brief
- `generate_brief.py` — small helper to fetch Crossref metadata for the cited DOIs and regenerate an updated `index.html` (optional)

Deploy to GitHub Pages
1. Commit this folder to your repository (root path `deep-space-research/`).
2. Option A (simple): In the repository Settings → Pages, set the source to the `main` branch and `/deep-space-research` folder (or move `index.html` to the repo root).
3. Option B (CI): Use the included GitHub Action to deploy `deep-space-research/` to the `gh-pages` branch on push to `main` (the action uses the default `GITHUB_TOKEN`).

Regenerating the brief (optional)
1. Ensure Python 3 and `requests` are installed: `pip install requests`
2. Run: `python3 generate_brief.py`
3. The script will fetch Crossref metadata for the hard-coded DOIs and write `index.generated.html` (you can then review/rename it).

Notes
- The static page already includes 5 cited DOIs required by the brief. The helper script is convenience only and does not require API keys to query Crossref.
