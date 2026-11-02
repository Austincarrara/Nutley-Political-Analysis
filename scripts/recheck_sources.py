"""Before a cited document is archived, check that the live copy is still the one we read.

usage: python3 -I scripts/recheck_sources.py --old <cache folder> --fresh <folder of fresh downloads>

Each fingerprinted link in research/source-manifest.csv is compared with a fresh download (cache_tool fetch into --fresh):
  same file             the bytes match our fingerprint exactly
  quotes still present  the file changed (web pages change their menus), but every passage the page quotes from it is still there
  text unchanged        no passage is quoted from it, and at least 90% of its text is the same as our copy
  changed               none of the above: held back, not archived, and reported
  unreachable           the fresh download failed: held back
Writes research/source-recheck.csv.
"""
import argparse, csv, hashlib, json, os, re, sys, urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
from check_quotes import squash, load_text  # noqa: E402  same matching rules as the quote check


def shingles(t, n=8):
    w = re.findall(r"[a-z0-9$%]+", t.lower())
    return {" ".join(w[i:i + n]) for i in range(max(0, len(w) - n + 1))}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--old", required=True)
    ap.add_argument("--fresh", required=True)
    a = ap.parse_args()
    data = json.load(open(os.path.join(ROOT, "site", "data", "site-data.json"), encoding="utf-8"))
    quotes = {}
    for e in data["evidence"].values():
        if e.get("url") and e.get("quote"):
            q = e["quote"].replace("[sic]", "")
            parts = [p for p in re.split(r"\.\.\.|…", q) if len(squash(p)) >= 12]
            for u in {e["url"], urllib.parse.unquote(e["url"])}:
                quotes.setdefault(u, []).extend(parts)
    fidx = json.load(open(os.path.join(a.fresh, "xcache", "index.json"), encoding="utf-8"))
    out = []
    for r in csv.DictReader(open(os.path.join(ROOT, "research", "source-manifest.csv"), encoding="utf-8")):
        if not r["sha256"]:
            continue
        u = r["url"]
        f = fidx.get(u) or fidx.get(urllib.parse.unquote(u))
        row = dict(url=u, status="", detail="")
        b = os.path.join(a.fresh, "xcache", f["key"] + ".bin") if f else ""
        if not f or f.get("status") != 200 or not os.path.exists(b) or str(f.get("verdict", "")).startswith(("placeholder", "broken")):  # a bot-check screen is not the page
            row.update(status="unreachable", detail=str((f or {}).get("verdict", "no download")))
        elif hashlib.sha256(open(b, "rb").read()).hexdigest() == r["sha256"]:
            row["status"] = "same file"
        else:
            new = open(os.path.join(a.fresh, "xcache", f["key"] + ".txt"), encoding="utf-8", errors="replace").read() if os.path.exists(os.path.join(a.fresh, "xcache", f["key"] + ".txt")) else ""
            qs = quotes.get(u) or quotes.get(urllib.parse.unquote(u)) or []
            if qs:
                missing = [q for q in qs if squash(q) not in squash(new)]
                row.update(status="changed" if missing else "quotes still present", detail=("missing: " + missing[0][:120]) if missing else f"{len(qs)} passages found")
            else:
                old = load_text(a.old, urllib.parse.unquote(u)) or load_text(a.old, u) or ""
                so, sn = shingles(old), shingles(new)
                share = len(so & sn) / len(so) if so else 0
                row.update(status="text unchanged" if share >= 0.9 else "changed", detail=f"{share:.0%} of our copy's text is still there")
        out.append(row)
    with open(os.path.join(ROOT, "research", "source-recheck.csv"), "w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["url", "status", "detail"]); w.writeheader(); w.writerows(out)
    from collections import Counter
    print(dict(Counter(r["status"] for r in out)))
    for r in out:
        if r["status"] in ("changed", "unreachable"):
            print(f"  {r['status']}: {r['url']} ({r['detail']})")


if __name__ == "__main__":
    main()
