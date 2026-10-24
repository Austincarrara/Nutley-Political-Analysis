"""Assemble the single-file draft page.

usage: python3 -I scripts/build_site.py [--out site/dist/nutley-civic-map-draft.html]

Inlines site/src/style.css and site/src/app.js, the D3 library (site/vendor/d3.v7.9.0.min.js, ISC licence, kept with its header)
and the data bundle site/data/site-data.json (made by scripts/build_graph.py) into site/src/index.template.html. The result needs
no network access and makes no third-party requests, so it opens from a file, an e-mail attachment or any static host.
"""
import argparse, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def read(*p):
    return open(os.path.join(ROOT, *p), encoding="utf-8").read()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ROOT, "site", "dist", "nutley-civic-map-draft.html"))
    a = ap.parse_args()
    page = read("site", "src", "index.template.html")
    data = read("site", "data", "site-data.json")
    data = data.replace("</", "<\\/").replace("<!--", "<\\!--")  # nothing in the data can close the script element
    parts = {"/*STYLE*/": read("site", "src", "style.css"), "/*DATA*/": data, "/*D3*/": read("site", "vendor", "d3.v7.9.0.min.js"), "/*APP*/": read("site", "src", "app.js")}
    for k, v in parts.items():
        assert page.count(k) == 1, k
        page = page.replace(k, v.replace("\\", "\\\\") if False else v)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    open(a.out, "w", encoding="utf-8").write(page)
    print(f"wrote {a.out} ({len(page):,} bytes)")


if __name__ == "__main__":
    main()
