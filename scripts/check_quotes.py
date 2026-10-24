"""Check that every quoted passage in an evidence CSV occurs in the cached text of its source URL.

usage: check_quotes.py --work WORKDIR CSV [--url-col source_url] [--quote-col quote]

A quote may hold several fragments separated by ' ... '; each fragment must be found. Matching ignores case,
whitespace, punctuation and curly quotes, so OCR spacing and the line numbers in transcripts (stand-alone 1-2 digit tokens) do not cause misses,
but wording must match. Rows with an empty quote are listed as 'no quote'.
"""
import argparse, csv, json, os, re, sys


def squash(s):
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    # transcripts carry line numbers (1-25) between words; drop stand-alone one- and two-digit tokens on both sides
    s = re.sub(r"(?<![\w$.,/-])\d{1,2}(?![\w%.,/-])", " ", s)
    return re.sub(r"[^a-z0-9$%]", "", s.lower())


def load_text(work, url):
    """All cached copies of the URL joined: a scanned PDF can have an empty copy in one cache and the OCR text in another."""
    found = []
    for name in ("cache", "mcache", "xcache"):
        p = os.path.join(work, name, "index.json")
        if not os.path.exists(p):
            continue
        idx = json.load(open(p))
        e = idx.get(url)
        if not e:
            continue
        key = e.get("key") or e.get("file")
        t = os.path.join(work, name, str(key).split(".")[0] + ".txt")
        if os.path.exists(t):
            found.append(open(t, encoding="utf-8", errors="replace").read())
    return "\n".join(found) if found else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv"); ap.add_argument("--work", required=True)
    ap.add_argument("--url-col", default="source_url"); ap.add_argument("--quote-col", default="quote")
    a = ap.parse_args()
    ok = bad = nq = nc = 0
    cache = {}
    for i, r in enumerate(csv.DictReader(open(a.csv, encoding="utf-8")), 2):
        url, q = r.get(a.url_col, "").strip(), r.get(a.quote_col, "").strip()
        rid = next((r[k] for k in r if k.endswith("_id") or k == "id"), str(i))
        if not q:
            nq += 1; print(f"  no quote   {rid}"); continue
        if url not in cache:
            cache[url] = load_text(a.work, url)
        t = cache[url]
        if t is None:
            nc += 1; print(f"  NOT CACHED {rid} {url[:90]}"); continue
        st = squash(t)
        miss = [f for f in re.split(r"\s+\.\.\.\s+", q) if squash(f) not in st]
        if miss:
            bad += 1; print(f"  MISSING    {rid}: {miss[0][:100]!r}")
        else:
            ok += 1
    print(f"{ok} verified, {bad} missing, {nc} not cached, {nq} without quote")
    sys.exit(1 if bad or nc else 0)


if __name__ == "__main__":
    main()
