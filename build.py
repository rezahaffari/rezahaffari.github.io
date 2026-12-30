#!/usr/bin/env python3
"""Builds the website into _site/.

    python build.py            check the content, then build
    python build.py --check    only check the content
    python build.py --serve    build, then preview at http://localhost:8000
"""
import collections, difflib, html, re, shutil, sys
from pathlib import Path

import jinja2, markdown, yaml

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "_site"
# Fields used by the website only; they are left out of the BibTeX shown to visitors.
SITE_FIELDS = {"arxiv", "code", "slides", "video", "website", "award", "data", "topics"}
VENUE_FIELDS = ("journal", "booktitle", "howpublished", "school", "publisher")
LINK_FIELDS = {"code": "Code", "data": "Data", "slides": "Slides", "video": "Video", "website": "Website"}
ACCENTS = {"'": "\u0301", "`": "\u0300", '"': "\u0308", "^": "\u0302", "~": "\u0303",
           "=": "\u0304", ".": "\u0307", "c": "\u0327", "v": "\u030c", "u": "\u0306", "H": "\u030b", "k": "\u0328"}


class BibError(Exception):
    pass


def parse_bib(text):
    """Returns a list of entries: {type, key, fields}. Text outside entries is a comment."""
    text = re.sub(r"(?m)^\s*%.*$", "", text)
    entries, pos = [], 0
    while (m := re.compile(r"@(\w+)\s*\{").search(text, pos)):
        i, depth = m.end(), 1
        while i < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[i], 0) if text[i - 1] != "\\" else 0
            i += 1
        body, pos = text[m.end():i - 1], i
        if depth:
            raise BibError(f"unbalanced braces in the entry starting: {text[m.start():m.start() + 60]!r}")
        if m[1].lower() in ("comment", "string", "preamble"):
            continue
        key, _, rest = body.partition(",")
        if re.search(r"(?m)^\s*@\w+\s*\{", rest):
            raise BibError(f"{key.strip()}: a closing brace is missing before the next entry")
        entries.append({"type": m[1].lower(), "key": key.strip(), "fields": parse_fields(rest, key.strip())})
    return entries


def parse_fields(s, key):
    fields, i = {}, 0
    name = re.compile(r"[\s,]*([\w-]+)\s*=\s*")
    while (m := name.match(s, i)):
        i, start = m.end(), m.end()
        if i < len(s) and s[i] in '{"':
            quote, depth = s[i] == '"', 0
            i += 1
            while i < len(s):
                c = s[i] if s[i - 1] != "\\" else ""
                if (c == '"' and quote and depth == 0) or (c == "}" and not quote and depth == 0):
                    break
                depth += {"{": 1, "}": -1}.get(c, 0)
                i += 1
            value, i = s[start + 1:i], i + 1
        else:
            i = s.find(",", start) if "," in s[start:] else len(s)
            value = s[start:i]
        fields[m[1].lower()] = re.sub(r"\s+", " ", value).strip()
    if s[i:].strip(" ,\n\t\r"):
        raise BibError(f"{key}: cannot read the text near {s[i:].strip()[:50]!r} (missing comma?)")
    return fields


def plain(s):
    """LaTeX to readable text."""
    import unicodedata
    s = re.sub(r"\\([`'\"^~=.]|[cvuHk](?=[\s{]))\s*\{?\\?([A-Za-z])\}?",
               lambda m: unicodedata.normalize("NFC", m[2] + ACCENTS[m[1]]), s)
    s = re.sub(r"\\(?:text\w+|emph)\s*", "", s)
    s = s.replace(r"\ss", "ß").replace(r"\o", "ø").replace("~", " ").replace("--", "–")
    return re.sub(r"\\([&%$#_])", r"\1", s).replace("{", "").replace("}", "")


def author_names(s):
    out = []
    for a in re.split(r"\s+and\s+", s):
        parts = [p.strip() for p in plain(a).split(",")]
        out.append(" ".join(reversed(parts)) if len(parts) == 2 else ", ".join(parts))
    return out


def to_bibtex(e):
    body = ",\n".join(f"  {k} = {{{v}}}" for k, v in e["fields"].items() if k not in SITE_FIELDS)
    return f"@{e['type']}{{{e['key']},\n{body}\n}}"


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def paper_topics(e):
    return [t.strip() for t in e["fields"].get("topics", "").split(";") if t.strip()]


def load_topics():
    return yaml.safe_load((ROOT / "content/topics.yml").read_text("utf-8"))


def topic_warnings(entries):
    return [f"{e['key']}: no topic labels yet (see prompts/label-papers.md)" for e in entries if not paper_topics(e)]


def check_topics(entries):
    """Labels must come from topics.yml, and the Research page must show the ones marked for it."""
    groups, errors = load_topics(), []
    names = [t["name"] for g in groups for t in g["topics"]]
    slugs = [g["id"] for g in groups] + [slug(n) for n in names]
    errors += [f"topics.yml: {s!r} is used twice" for s, n in collections.Counter(slugs).items() if n > 1]
    for e in entries:
        mine = paper_topics(e)
        for t in mine:
            if t not in names:
                near = difflib.get_close_matches(t, names, 1)
                errors.append(f"{e['key']}: {t!r} is not a label in topics.yml" + (f"; did you mean {near[0]!r}?" if near else ""))
        if len(mine) > 3 or len(set(mine)) < len(mine):
            errors.append(f"{e['key']}: use one to three different topic labels")
    text = (ROOT / "content/pages/research.md").read_text("utf-8")
    shown = dict(re.findall(r'(?s)\{#([\w-]+) \.area\}.*?<div class="tags"[^>]*>(.*?)</div>', text))
    for g in groups:
        page = set(re.findall(r"(?m)^- (.+?)\s*$", shown.get(g["id"], "")))
        want = {t["name"] for t in g["topics"] if t["research_page"]}
        if page != want:
            errors.append(f"research.md and topics.yml differ for {g['name']}: {', '.join(sorted(page ^ want))}")
    return errors


def check(entries):
    errors, keys, titles, arxiv = [], set(), {}, {}
    for e in entries:
        f, k = e["fields"], e["key"]
        if k in keys:
            errors.append(f"{k}: this key is used twice")
        keys.add(k)
        for need in ("title", "author", "year"):
            if not f.get(need):
                errors.append(f"{k}: missing '{need}'")
        if not re.fullmatch(r"(19|20)\d\d", f.get("year", "2000")):
            errors.append(f"{k}: year should be four digits, not {f['year']!r}")
        if not any(f.get(v) for v in VENUE_FIELDS):
            errors.append(f"{k}: missing a venue (journal, booktitle or howpublished)")
        for u in ("url", *LINK_FIELDS):
            if f.get(u) and not re.match(r"https?://", f[u]):
                errors.append(f"{k}: '{u}' should start with http:// or https://")
        t = re.sub(r"\W+", " ", plain(f.get("title", "")).lower()).strip()
        for other, k2 in titles.items():
            m = difflib.SequenceMatcher(None, t, other)
            if t == other or (m.quick_ratio() > 0.93 and m.ratio() > 0.93):
                errors.append(f"{k}: looks like the same paper as {k2}; keep one entry (update {k2} instead)")
        titles[t] = k
        num = f.get("arxiv", "")
        if num and not re.fullmatch(r"\d{4}\.\d{4,5}", num):
            errors.append(f"{k}: arxiv should be a number like 2405.11804, not {num!r}")
        elif num and num in arxiv:
            errors.append(f"{k}: same arXiv number as {arxiv[num]}; update that entry instead")
        arxiv[num] = k
    return errors + check_topics(entries)


def load():
    site = yaml.safe_load((ROOT / "content/site.yml").read_text("utf-8"))
    entries = parse_bib((ROOT / "content/publications.bib").read_text("utf-8"))
    return site, entries


def view(e, me):
    f = e["fields"]
    names = [{"name": n, "me": me.lower() in n.lower()} for n in author_names(f["author"])]
    venue = plain(next(f[v] for v in VENUE_FIELDS if f.get(v)))
    if e["type"] in ("phdthesis", "mastersthesis"):
        venue = {"phdthesis": "PhD Thesis, ", "mastersthesis": "MSc Thesis, "}[e["type"]] + venue
    title, url = plain(f["title"]), f.get("url") or (f.get("doi") and "https://doi.org/" + f["doi"])
    links = [(label, f[k]) for k, label in LINK_FIELDS.items() if f.get(k)]
    if f.get("arxiv") and "arxiv.org" not in (url or ""):
        links.insert(0, ("arXiv", "https://arxiv.org/abs/" + f["arxiv"]))
    topics = paper_topics(e)
    words = " ".join([title, venue, f["year"], *(n["name"] for n in names), *topics])
    return {"key": e["key"], "title": title, "url": url, "authors": names, "venue": venue, "year": int(f["year"]),
            "award": plain(f.get("award", "")), "note": plain(f.get("note", "")),
            "bibtex": to_bibtex(e),
            "topics": [(t, slug(t)) for t in topics], "links": links, "search": words.lower(),
            "preprint": e["type"] in ("misc", "unpublished") or "arxiv" in venue.lower()}


def load_team():
    return yaml.safe_load((ROOT / "content/team.yml").read_text("utf-8"))


def team_view(pubs, topics, used):
    """Adds paper counts, topic links and the summary of next positions to content/team.yml."""
    team, errors = load_team(), []
    ids = {g["name"].lower(): g["id"] for g in topics if any(t["research_page"] for t in g["topics"])}
    ids.update({t["name"].lower(): slug(t["name"]) if t["name"] in used else "" for g in topics for t in g["topics"]})
    counts = collections.Counter(n for p in pubs for n in {a["name"] for a in p["authors"]})
    for text, label in team["topic_links"].items():
        if label.lower() not in ids:
            errors.append(f"team.yml: {text!r} links to {label!r}, which is not in topics.yml")
    for g in team["current"]:
        for p in g["people"]:
            bare = re.sub(r"^Dr\.\s+|\s*\(.*?\)", "", p["name"])
            p["author"] = p.get("papers", bare)
            p["count"] = counts[p["author"]]
            if "papers" in p and not p["count"]:
                errors.append(f"team.yml: no papers by {p['papers']!r}")
            if p.get("photo") and not (ROOT / "static/images/team" / p["photo"]).exists():
                errors.append(f"team.yml: static/images/team/{p['photo']} is missing")
            words = bare.split()
            p["initials"] = words[0][0] + words[-1][0]
            p["topic_ids"] = [(t, ids.get(team["topic_links"].get(t, t).lower())) for t in p["topics"]]
    for a in team["alumni"]:
        if ("place" in a) != ("group" in a) or a.get("group", "university") not in ("university", "industry"):
            errors.append(f"team.yml: {a['name']} needs both place and group (university or industry)")
    if errors:
        sys.exit("Please fix the content first:\n  - " + "\n  - ".join(errors))
    places = [(title, collections.Counter(a["place"] for a in team["alumni"] if a.get("group") == kind).most_common())
              for title, kind in (("Universities", "university"), ("Industry and institutes", "industry"))]
    # The table opens with the people who left in the latest years; the rest are one click away.
    last = lambda a: int(re.findall(r"\d{4}", str(a["years"]))[-1])
    newest = max(map(last, team["alumni"]))
    recent = [a for a in team["alumni"] if last(a) >= newest - 2]
    return dict(team=team, places=places, recent=recent, earlier=[a for a in team["alumni"] if a not in recent])


def build():
    site, entries = load()
    if errors := check(entries):
        sys.exit("Please fix the content first:\n  - " + "\n  - ".join(errors))
    env = jinja2.Environment(loader=jinja2.FileSystemLoader(ROOT / "templates"), autoescape=True,
                             trim_blocks=True, lstrip_blocks=True)
    pubs = [view(e, site["highlight_author"]) for e in entries]
    years = collections.OrderedDict()
    # Newest year first; within a year, arXiv-only papers come last. Stable: otherwise keeps the file's order.
    for p in sorted(pubs, key=lambda p: (-p["year"], p["preprint"])):
        years.setdefault(p["year"], []).append(p)
    sections = list(years.items())
    groups = load_topics()
    used = {t for p in pubs for t, _ in p["topics"]}
    areas = [g for g in groups if any(t["research_page"] for t in g["topics"])]
    area_of = {t["name"]: g["id"] for g in areas for t in g["topics"]}
    for p in pubs:
        p["topic_ids"] = " ".join([s for _, s in p["topics"]] + sorted({area_of[t] for t, _ in p["topics"] if t in area_of}))

    shutil.rmtree(OUT, ignore_errors=True)
    shutil.copytree(ROOT / "static", OUT / "static")
    for src in sorted((ROOT / "content/pages").glob("*.md")):
        _, front, body = src.read_text("utf-8").split("---\n", 2)
        page, home = yaml.safe_load(front), src.stem == "index"
        root = "./" if home else "../"
        body = body.replace("](/", "](" + root).replace('src="/', f'src="{root}')
        content = markdown.markdown(body, extensions=["extra", "sane_lists"])
        # On the Research page, a label opens the papers that have it.
        content = re.sub(r'(?s)<div class="tags">.*?</div>', lambda d: re.sub(r"<li>(.+?)</li>", lambda m: (
            f'<li><a href="{root}publications/?topic={slug(html.unescape(m[1]))}">{m[1]}</a></li>'
            if html.unescape(m[1]) in used else m[0]), d[0]), content)
        if "[[team]]" in content:
            people = env.get_template("team.html").render(root=root, **team_view(pubs, groups, used))
            content = content.replace("<p>[[team]]</p>", people)
        ctx = dict(site=site, page=page, slug="" if home else src.stem, root=root,
                   content=content, sections=sections, areas=areas)
        dest = OUT / ("index.html" if home else f"{src.stem}/index.html")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(env.get_template(page.get("template", "page") + ".html").render(ctx), "utf-8")
    for old, new in site["redirects"].items():
        dest, target = OUT / old, html.escape("../" + new)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(f'<!DOCTYPE html><meta charset="utf-8"><title>Moved</title>'
                        f'<link rel="canonical" href="{target}"><meta http-equiv="refresh" content="0; url={target}">'
                        f'<p>This page has moved <a href="{target}">here</a>.</p>\n', "utf-8")
    print(f"Built {len(pubs)} publications into {OUT.name}/", *topic_warnings(entries), sep="\n  - ")


if __name__ == "__main__":
    try:
        if "--check" in sys.argv:
            _, entries = load()
            errors = check(entries)
            sys.exit("\n".join(errors) if errors else print(f"OK: {len(entries)} publications", *topic_warnings(entries), sep="\n  - "))
        build()
    except BibError as e:
        sys.exit(f"Please fix content/publications.bib: {e}")
    if "--serve" in sys.argv:
        import functools, http.server
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=OUT)
        print("Preview: http://localhost:8000")
        http.server.ThreadingHTTPServer(("127.0.0.1", 8000), handler).serve_forever()
