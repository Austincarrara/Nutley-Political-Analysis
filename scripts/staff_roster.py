"""Parse the Township's and School District's public staff directories into a roster.

Reads pages already downloaded into WORK/xcache (or WORK/cache) by cache_tool.py fetch.
Only names, titles, the unit heading and the source URL are kept: no phone numbers,
e-mail addresses or home addresses.

Usage: python3 -I staff_roster.py --work WORK_DIR [--out research/staff-roster.csv]
"""
import argparse, csv, datetime, html, json, os, re, sys
from html.parser import HTMLParser

PHONE = re.compile(r"\(?\d{3}\)?[ .-]\d{3}[ .-]\d{4}|x\d{3,4}|@")


class Page(HTMLParser):
    """Collects (heading, table rows) in document order."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ""
        self.h = []          # current headings by level
        self.tables = []     # dicts: heading, rows
        self._in_title = False
        self._hbuf = None
        self._tbl = None
        self._row = None
        self._cell = None
        self._last_strong_p = ""
        self._pbuf = None

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self._in_title = True
        elif re.fullmatch(r"h[1-6]", tag):
            self._hbuf = []
            self._hlevel = int(tag[1])
        elif tag == "table":
            self._tbl = {"heading": self._cur_heading(), "rows": []}
        elif tag == "tr" and self._tbl is not None:
            self._row = []
        elif tag in ("td", "th") and self._row is not None:
            self._cell = []
        elif tag == "br" and self._cell is not None:
            self._cell.append(" | ")
        elif tag == "p" and self._tbl is None:
            self._pbuf = []

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif re.fullmatch(r"h[1-6]", tag) and self._hbuf is not None:
            t = " ".join("".join(self._hbuf).split())
            if t:
                self.h = [x for x in self.h if x[0] < self._hlevel] + [(self._hlevel, t)]
            self._hbuf = None
        elif tag in ("td", "th") and self._cell is not None and self._row is not None:
            parts = [" ".join(x.split()) for x in "".join(self._cell).replace("\xa0", " ").split(" | ")]
            self._row.append("; ".join(x for x in parts if x))
            self._cell = None
        elif tag == "tr" and self._row is not None and self._tbl is not None:
            if any(self._row):
                self._tbl["rows"].append(self._row)
            self._row = None
        elif tag == "table" and self._tbl is not None:
            self.tables.append(self._tbl)
            self._tbl = None
        elif tag == "p" and self._pbuf is not None:
            t = " ".join("".join(self._pbuf).replace("\xa0", " ").split())
            if t and len(t) < 90 and not PHONE.search(t):
                self._last_strong_p = t
            self._pbuf = None

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._hbuf is not None:
            self._hbuf.append(data)
        if self._cell is not None:
            self._cell.append(data)
        if self._pbuf is not None:
            self._pbuf.append(data)

    def _cur_heading(self):
        hs = [t for lvl, t in self.h if lvl >= 3]
        return hs[-1] if hs else (self._last_strong_p or "")


def load_raw(work, url):
    for name in ("xcache", "cache"):
        p = os.path.join(work, name, "index.json")
        if os.path.exists(p):
            idx = json.load(open(p))
            if url in idx and idx[url].get("verdict") == "ok":
                f = os.path.join(work, name, idx[url]["key"] + ".bin")
                return open(f, "rb").read().decode("utf-8", "replace")
    return None


def rows_from_page(raw):
    pg = Page()
    pg.feed(raw)
    out = []
    for t in pg.tables:
        rows = t["rows"]
        if not rows:
            continue
        head = [c.lower() for c in rows[0]]
        if "name" not in head:
            continue
        ni = head.index("name")
        ti = next((i for i, c in enumerate(head) if "title" in c or c in ("position", "role")), None)
        ei = next((i for i, c in enumerate(head) if "term" in c or "expire" in c), None)
        for r in rows[1:]:
            name = r[ni].replace("; ", " ").strip() if ni < len(r) else ""
            if not name or PHONE.search(name) or name.lower() in ("vacant", "name"):
                continue
            title = r[ti].strip() if ti is not None and ti < len(r) else ""
            term = r[ei].strip() if ei is not None and ei < len(r) else ""
            out.append({"unit": t["heading"], "name": name, "title": title, "term": term})
    return " ".join(pg.title.split()), out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("urls", nargs="+")
    a = ap.parse_args()
    for u in a.urls:
        raw = load_raw(a.work, u)
        if raw is None:
            print("NOT CACHED", u)
            continue
        title, rows = rows_from_page(raw)
        print(f"== {u} | {title} | {len(rows)} rows")
        for r in rows:
            print("   ", r["unit"][:40], "|", r["name"], "|", r["title"], "|", r["term"])
