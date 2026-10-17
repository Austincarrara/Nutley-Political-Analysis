"""Search and read the local document caches used for verification.

Usage: python3 -I cache_tool.py --work WORK_DIR COMMAND ...

WORK_DIR holds the caches built by fetch_sources.py:
  cache/    sources cited by the spreadsheet (index.json + <sha1>.txt)
  mcache/   Township meeting files (agendas, minutes, resolutions, ordinances,
            bill lists) listed in scout/meeting_files.csv
  xcache/   anything fetched later with the `fetch` command
and sheet.csv, the spreadsheet exported to CSV.

Commands:
  grep PATTERN [--scope cited|meetings|extra|all] [--url RE] [--body RE]
       [--kind RE] [--label RE] [--from YYYY-MM-DD] [--to YYYY-MM-DD]
       [-n MAX_HITS] [-w CONTEXT_CHARS] [-i]
      Regex search over extracted text. Each hit prints the document
      (meeting body, date and file label when known), the PDF page and
      the surrounding text.
  text URL_OR_KEY [--page N] [--offset N] [--chars N]
      Print a document's extracted text (one page, or a slice).
  files [--body RE] [--kind RE] [--label RE] [--from D] [--to D]
      List meeting files with their cache verdicts.
  fetch URL [URL ...]
      Download into xcache/ and print each verdict and the start of its text.
  record N [N ...]
      Print spreadsheet records with the cache verdict of each cited URL.
"""
import argparse
import csv
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SCOPES = {"cited": "cache", "meetings": "mcache", "extra": "xcache"}


def load_index(work, scope):
    names = SCOPES.values() if scope == "all" else [SCOPES[scope]]
    out = {}
    for name in names:
        path = os.path.join(work, name, "index.json")
        if os.path.exists(path):
            for url, e in json.load(open(path)).items():
                out[url] = dict(e, cache=name)
    return out


def meeting_meta(work):
    path = os.path.join(work, "scout", "meeting_files.csv")
    meta = {}
    if os.path.exists(path):
        for r in csv.DictReader(open(path)):
            meta.setdefault(r["url"], r)
    return meta


def describe(url, meta):
    m = meta.get(url)
    if m:
        return f"{m['body']} · {m['date']} · {m['label']}"
    return url


def doc_text(work, e):
    path = os.path.join(work, e["cache"], e["key"] + ".txt")
    return open(path, errors="replace").read() if os.path.exists(path) else ""


def keep(url, e, meta, a):
    if not str(e.get("verdict", "")).startswith(("ok", "scanned")):
        return False
    if a.url and not re.search(a.url, url):
        return False
    m = meta.get(url)
    for field, rx in (("body", a.body), ("kind", a.kind), ("label", a.label)):
        if rx and not (m and re.search(rx, m[field], re.I)):
            return False
    if (a.date_from or a.date_to) and not m:
        return False
    if a.date_from and m["date"] < a.date_from:
        return False
    if a.date_to and m["date"] > a.date_to:
        return False
    return True


def prefilter(work, idx, docs, pattern, ignore_case):
    """Narrow `docs` to files ripgrep says contain the pattern (fast path).

    Falls back to all `docs` when ripgrep is missing or can't parse the
    pattern (e.g. look-arounds); Python's re then does the real matching."""
    import shutil
    import subprocess
    if not shutil.which("rg") or not docs:
        return docs
    paths = {os.path.join(work, idx[u]["cache"], idx[u]["key"] + ".txt"): u for u in docs}
    cmd = ["rg", "-l", "--no-messages"] + (["-i"] if ignore_case else []) + ["-e", pattern, "--"] + list(paths)
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    except Exception:
        return docs
    if out.returncode not in (0, 1):
        return docs
    hit = set(out.stdout.split("\n"))
    return [u for u in docs if os.path.join(work, idx[u]["cache"], idx[u]["key"] + ".txt") in hit]


def cmd_grep(a):
    idx, meta = load_index(a.work, a.scope), meeting_meta(a.work)
    rx = re.compile(a.pattern, re.I if a.i else 0)
    docs = sorted((u for u, e in idx.items() if keep(u, e, meta, a)),
                  key=lambda u: (meta.get(u, {}).get("date", ""), u))
    searched = len(docs)
    docs = prefilter(a.work, idx, docs, a.pattern, a.i)
    hits = 0
    for url in docs:
        pages = doc_text(a.work, idx[url]).split("\f")
        for pno, page in enumerate(pages, 1):
            page = " ".join(page.split())
            for m in rx.finditer(page):
                s, t = max(0, m.start() - a.w), m.end() + a.w
                ocr = " | OCR text, may contain misreadings" if idx[url].get("ocr") else ""
                print(f"## {describe(url, meta)} | p{pno}{ocr} | {url}")
                print("   …" + page[s:t] + "…")
                hits += 1
                if hits >= a.n:
                    print(f"(stopped at {a.n} hits; raise -n for more)")
                    return
    print(f"({hits} hits in {searched} documents searched)")


def cmd_text(a):
    idx, meta = load_index(a.work, "all"), meeting_meta(a.work)
    e = idx.get(a.ref) or next((x for x in idx.values() if x["key"] == a.ref), None)
    if not e:
        sys.exit("not in any cache; use `fetch` first")
    text = doc_text(a.work, e)
    print(f"## {describe(e['url'], meta)} | verdict={e.get('verdict')} | pages={e.get('pages')}")
    if a.page:
        pages = text.split("\f")
        print(" ".join(pages[a.page - 1].split()) if a.page <= len(pages) else "(no such page)")
    else:
        print(text[a.offset:a.offset + a.chars])


def cmd_files(a):
    idx, meta = load_index(a.work, "meetings"), meeting_meta(a.work)
    a.url = None
    for url, m in sorted(meta.items(), key=lambda x: (x[1]["date"], x[1]["body"])):
        e = idx.get(url, {"verdict": "not fetched"})
        if not keep(url, dict(e, verdict="ok"), meta, a):
            continue
        print(f"{m['date']} | {m['body']} | {m['kind']} | {m['label']} | {e.get('verdict')} | {url}")


def cmd_fetch(a):
    import fcntl
    from fetch_sources import fetch
    cache = os.path.join(a.work, "xcache")
    os.makedirs(cache, exist_ok=True)
    path = os.path.join(cache, "index.json")
    for url in a.urls:
        done = json.load(open(path)) if os.path.exists(path) else {}
        e = done.get(url) or fetch(url, cache)
        # Several agents may fetch at once: merge under a lock, replace atomically.
        with open(path + ".lock", "w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            done = json.load(open(path)) if os.path.exists(path) else {}
            done[url] = e
            json.dump(done, open(path + ".tmp", "w"), indent=1)
            os.replace(path + ".tmp", path)
        text = doc_text(a.work, dict(e, cache="xcache"))
        print(f"## {url} | status={e.get('status')} | verdict={e.get('verdict')} | pages={e.get('pages')}")
        print("   " + " ".join(text[:1500].split()))


def cmd_record(a):
    rows = {}
    for r in csv.reader(open(os.path.join(a.work, "sheet.csv"))):
        m = re.match(r"#?(\d+)", r[0].strip()) if r else None
        if m:
            rows[int(m.group(1))] = r
    header = next(csv.reader(open(os.path.join(a.work, "sheet.csv"))))
    idx = load_index(a.work, "all")
    for n in a.ids:
        r = rows.get(n)
        if not r:
            print(f"#{n}: no such record")
            continue
        print(f"=== Record #{n}")
        for h, v in zip(header[1:], r[1:]):
            if v.strip():
                print(f"  {h}: {v}")
        for u in re.findall(r"https?://\S+", " ".join(r[10:12])):
            print(f"  -> {u} : {idx.get(u, {}).get('verdict', 'not cached')}")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--work", required=True)
    sub = p.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("grep")
    g.add_argument("pattern")
    g.add_argument("--scope", default="all", choices=["cited", "meetings", "extra", "all"])
    f = sub.add_parser("files")
    for q in (g, f):
        q.add_argument("--url")
        q.add_argument("--body")
        q.add_argument("--kind")
        q.add_argument("--label")
        q.add_argument("--from", dest="date_from")
        q.add_argument("--to", dest="date_to")
    g.add_argument("-n", type=int, default=12)
    g.add_argument("-w", type=int, default=250)
    g.add_argument("-i", action="store_true")
    t = sub.add_parser("text")
    t.add_argument("ref")
    t.add_argument("--page", type=int)
    t.add_argument("--offset", type=int, default=0)
    t.add_argument("--chars", type=int, default=6000)
    fe = sub.add_parser("fetch")
    fe.add_argument("urls", nargs="+")
    r = sub.add_parser("record")
    r.add_argument("ids", nargs="+", type=int)
    a = p.parse_args()
    {"grep": cmd_grep, "text": cmd_text, "files": cmd_files,
     "fetch": cmd_fetch, "record": cmd_record}[a.cmd](a)


if __name__ == "__main__":
    main()
