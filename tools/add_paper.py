#!/usr/bin/env python3
"""Adds a paper to content/publications.bib.

    python tools/add_paper.py --arxiv 2405.11804
    python tools/add_paper.py --bib paper.bib            (use - to paste BibTeX)
Optional: --code URL --slides URL --video URL --website URL --data URL --award "Best Paper Award"
          --topics "First label; Second label"   (see prompts/label-papers.md)
"""
import argparse, re, sys, urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import build

BIB = build.ROOT / "content/publications.bib"
STOP = {"a", "an", "the", "on", "of", "for", "in", "is", "to", "from", "towards", "with", "can"}
FIELDS = ("code", "data", "slides", "video", "website", "award", "topics")


def from_arxiv(ref):
    m = re.search(r"\d{4}\.\d{4,5}", ref)
    if not m:
        sys.exit(f"No arXiv number found in {ref!r}")
    with urllib.request.urlopen(f"https://export.arxiv.org/api/query?id_list={m[0]}", timeout=30) as r:
        return parse_arxiv(r.read(), m[0])


def parse_arxiv(xml, num):
    ns = {"a": "http://www.w3.org/2005/Atom"}
    entry = ET.fromstring(xml).find("a:entry", ns)
    if entry is None or entry.find("a:author", ns) is None:
        sys.exit(f"arXiv has no paper {num}")
    text = lambda tag: re.sub(r"\s+", " ", entry.find(tag, ns).text).strip()
    esc = lambda s: re.sub(r"(?<!\\)([&%#])", r"\\\1", s)
    title = text("a:title")
    names = [re.sub(r"\s+", " ", a.text).strip() for a in entry.findall("a:author/a:name", ns)]
    year = text("a:published")[:4]
    first = next((w for w in re.findall(r"[a-z0-9]+", title.lower()) if w not in STOP), "paper")
    key = re.sub(r"\W", "", names[0].split()[-1].lower()) + year + first
    return {"type": "misc", "key": key, "fields": {
        "title": esc(title), "author": " and ".join(names), "howpublished": f"arXiv preprint arXiv:{num}",
        "year": year, "url": f"https://arxiv.org/abs/{num}", "arxiv": num}}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument("--arxiv")
    src.add_argument("--bib")
    for k in FIELDS:
        p.add_argument("--" + k)
    a = p.parse_args()
    if a.arxiv:
        new = [from_arxiv(a.arxiv)]
    else:
        new = build.parse_bib(sys.stdin.read() if a.bib == "-" else Path(a.bib).read_text("utf-8"))
    if not new:
        sys.exit("No BibTeX entry found")
    for e in new:
        e["fields"].pop("abstract", None)
        for k in FIELDS:
            if getattr(a, k):
                e["fields"][k] = getattr(a, k)
    _, old = build.load()
    if errors := build.check(old + new):
        sys.exit("Nothing was added:\n  - " + "\n  - ".join(errors))
    text = "\n".join(f"@{e['type']}{{{e['key']},\n" + ",\n".join(f"  {k} = {{{v}}}" for k, v in e["fields"].items())
                     + "\n}\n" for e in new)
    current = BIB.read_text("utf-8")
    at = m.start() if (m := re.search(r"(?m)^@", current)) else len(current)
    BIB.write_text(current[:at] + text + "\n" + current[at:], "utf-8")
    print("Added " + ", ".join(e["key"] for e in new))


if __name__ == "__main__":
    main()
