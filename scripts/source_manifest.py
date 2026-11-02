"""Fingerprint every document the page cites, so anyone can check later that a file is the one we read.

usage: python3 -I scripts/source_manifest.py --work <cache folder> [--out research/source-manifest.csv]

Walks site/data/site-data.json for every http(s) link, finds each in the document cache (cache/, mcache/, xcache/ under --work),
and writes one row per link: the URL, the URL it resolved to, the SHA-256 of the bytes we downloaded, their size, the content type
and the date the cached copy was saved. A document a link no longer serves, or serves changed, will not match its fingerprint.
Links not in the cache are listed with an empty fingerprint, so the gap is visible rather than hidden.
"""
import argparse, csv, datetime as dt, hashlib, json, os, re, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", default=os.path.join(ROOT, "research", "source-manifest.csv"))
    a = ap.parse_args()
    data = open(os.path.join(ROOT, "site", "data", "site-data.json"), encoding="utf-8").read()
    urls = sorted(set(u.rstrip(".,);:'") for u in re.findall(r'https?://[^\s"<>]+', data)))
    idx = {}
    for name in ("xcache", "mcache", "cache"):  # later caches win: the cited-sources cache is the one the quotes were checked against
        p = os.path.join(a.work, name, "index.json")
        if os.path.exists(p):
            for u, e in json.load(open(p, encoding="utf-8")).items():
                idx[u] = dict(e, folder=name)
    rows, found = [], 0
    for u in urls:
        e = idx.get(u) or idx.get(urllib.parse.unquote(u))  # the page encodes spaces; the cache keys keep them
        b = os.path.join(a.work, e["folder"], e["key"] + ".bin") if e else ""
        if e and os.path.exists(b):
            raw = open(b, "rb").read()
            found += 1
            rows.append(dict(url=u, final_url=e.get("final_url", u), sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw),
                             content_type=e.get("content_type", ""), saved=dt.date.fromtimestamp(os.path.getmtime(b)).isoformat()))
        else:
            rows.append(dict(url=u, final_url="", sha256="", bytes="", content_type="", saved=""))
    with open(a.out, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["url", "final_url", "sha256", "bytes", "content_type", "saved"])
        w.writeheader(); w.writerows(rows)
    print(f"{len(urls)} links on the page; {found} fingerprinted; {len(urls) - found} not in the cache -> {os.path.relpath(a.out, ROOT)}")


if __name__ == "__main__":
    main()
