"""Assemble the draft page, as one self-contained file and as a claude.ai Artifact fragment.

usage: python3 -I scripts/build_site.py [--out site/dist/nutley-civic-map-draft.html] [--artifact site/dist/nutley-civic-map-artifact.html]

Both builds inline site/src/style.css and site/src/app.js and the data bundle site/data/site-data.json (made by scripts/build_graph.py)
into site/src/index.template.html.
  --out       the standalone file: D3 (site/vendor/d3.v7.9.0.min.js, ISC licence, kept with its header) is inlined as well, so the page needs
              no network access and makes no third-party requests; it opens from a file, an e-mail attachment or any static host.
  --artifact  the fragment the Artifact tool publishes: no html, head or body tags (the platform adds them), a title, the side-gutter meta, and
              D3 loaded from cdnjs at the same pinned version (the file there is byte-identical to the vendored one).
Pass --artifact "" to skip it.
"""
import argparse, base64, hashlib, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D3_CDN = "https://cdnjs.cloudflare.com/ajax/libs/d3/7.9.0/d3.min.js"


def read(*p):
    return open(os.path.join(ROOT, *p), encoding="utf-8").read()


def fill(page, parts):
    for k, v in parts.items():
        assert page.count(k) == 1, k
        page = page.replace(k, v)
    return page


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(ROOT, "site", "dist", "nutley-civic-map-draft.html"))
    ap.add_argument("--artifact", default=os.path.join(ROOT, "site", "dist", "nutley-civic-map-artifact.html"))
    a = ap.parse_args()
    tpl = read("site", "src", "index.template.html")
    data = read("site", "data", "site-data.json")
    data = data.replace("</", "<\\/").replace("<!--", "<\\!--")  # nothing in the data can close the script element
    parts = {"/*STYLE*/": read("site", "src", "style.css"), "/*DATA*/": data, "/*APP*/": read("site", "src", "app.js")}

    page = fill(tpl, dict(parts, **{"/*D3*/": read("site", "vendor", "d3.v7.9.0.min.js")}))
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    open(a.out, "w", encoding="utf-8").write(page)
    print(f"wrote {a.out} ({len(page):,} bytes)")

    if a.artifact:
        title = re.search(r"<title>(.*?)</title>", tpl).group(1)
        body = re.search(r"<body>(.*)</body>", tpl, re.S).group(1)
        fonts = re.search(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com[^>]*>', tpl)
        frag = f'<title>{title}</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n' + (fonts.group(0) + "\n" if fonts else "") + '<style>\n/*STYLE*/\n</style>\n' + body.strip() + "\n"
        # pin the CDN copy to the bytes we vendor: the browser refuses a changed file (subresource integrity)
        sri = "sha512-" + base64.b64encode(hashlib.sha512(open(os.path.join(ROOT, "site", "vendor", "d3.v7.9.0.min.js"), "rb").read()).digest()).decode()
        frag = frag.replace("<script>/*D3*/</script>", f'<script src="{D3_CDN}" integrity="{sri}" crossorigin="anonymous"></script>')
        frag = fill(frag, parts)
        assert not re.search(r"<(html|head|body)\b|<!doctype", frag, re.I), "an artifact fragment carries no document tags"
        assert frag.index(D3_CDN) < frag.index("window.__ready"), "D3 must load before the page script"
        os.makedirs(os.path.dirname(a.artifact), exist_ok=True)
        open(a.artifact, "w", encoding="utf-8").write(frag)
        print(f"wrote {a.artifact} ({len(frag):,} bytes)")


if __name__ == "__main__":
    main()
