# rezahaffari.github.io

Source of https://rezahaffari.github.io. Papers live in `content/publications.bib`, page text in `content/pages/`.

**Easiest way to update:** ask an agent (e.g. Claude Code) in this repo: "add this paper: <arXiv or ACL link>". It follows `AGENTS.md`.

**By hand:** edit `content/publications.bib` on GitHub, paste the BibTeX and commit. The site rebuilds itself.

**Preview locally:** `pip install -r requirements.txt && python build.py --serve`

One-time setup: Settings > Pages > Source: **GitHub Actions**.
