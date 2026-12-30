# Updating this website

Edit files in `content/` only, unless asked to change the design.

| To change | Edit |
|---|---|
| Publications | `content/publications.bib` |
| Topic labels | `content/topics.yml` (the list), `topics` in `publications.bib` (each paper) |
| Team members, alumni | `content/team.yml` |
| Datasets | `content/pages/datasets.md` |
| Page text | `content/pages/*.md` |
| Menu, old-address redirects | `content/site.yml` |
| Colours, layout | `static/style.css`, `templates/` |

## Adding a paper

1. Get the BibTeX from the official source (ACL Anthology, OpenReview, publisher, arXiv), not from Google Scholar, which often has errors. Never make up authors, venues, years, links or awards. If something can't be found, leave it out and say so.
2. Keep the author order exactly as on the paper.
3. Add it:
   - `python tools/add_paper.py --arxiv 2405.11804`
   - `python tools/add_paper.py --bib paper.bib --code https://github.com/...`
   - or paste the entry at the top of `content/publications.bib`.
4. Label it: follow `prompts/label-papers.md`, using only the labels in `content/topics.yml`.
5. Run `python build.py`. It stops if something is missing or a paper looks like a duplicate.
6. Show Reza the new entry before pushing to `master`. Pushing publishes the site.

## arXiv papers

One paper, one entry.

- Only on arXiv: add it with `--arxiv`. It appears in its year, after the published papers, with the venue shown as "arXiv preprint".
- Later accepted: edit that same entry. Change the type, venue, year, url, title and authors to the published version, and keep `arxiv = {NUMBER}`. It moves to its year and still links to arXiv. Titles can change on acceptance, so compare arXiv numbers, not only titles.
- Published first, arXiv later: add `arxiv = {NUMBER}` to the existing entry.

When asked to "check for new papers", compare DBLP (https://dblp.org/pid/57/5129.html) and arXiv with the file, including whether any listed preprint has now been published. Show the list first.

Site-only fields, not shown in the BibTeX popup: `arxiv`, `code`, `data`, `slides`, `video`, `website`, `award`, `topics`.

## Privacy

Don't add phone numbers, email addresses or home/office addresses to the site or the repo unless Reza asks for that himself.
