"""Save a public copy of each document the page cites to the Internet Archive (Wayback Machine), so the evidence outlives any change
to the Township's website. Sends each link to a public service: run it only with the project owner's approval.

Only documents that pass scripts/recheck_sources.py (the live copy still matches what we read) are sent.

usage: python3 -I scripts/archive_sources.py            # dry run: list what would be sent, send nothing
       python3 -I scripts/archive_sources.py --send     # check for an existing copy, save the rest, write research/source-archive.csv

Left out on purpose, and listed in the dry run:
  - State campaign-finance contributor pages (they print donors' home addresses; the page counts donors and keeps their figures in our tables);
  - the March 3, 2026 contract notice (it prints a private street address the page does not repeat);
  - the State's statewide tax-list and sale-record zip files (large State datasets the State keeps by year).
"""
import argparse, csv, json, os, sys, time, urllib.error, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, "research", "source-manifest.csv")
OUT = os.path.join(ROOT, "research", "source-archive.csv")
SKIP = [("njelecefilesearch.com/ViewContributorDetails", "campaign-finance contributor page: prints home addresses"),
        ("Contracts%20Awarded%20and%20Extended%20-%203-3-26", "notice prints a private street address"),
        (".zip", "statewide State dataset, kept by the State")]


def reason(u):
    for k, why in SKIP:
        if k in u or k in urllib.parse.quote(u, safe=":/?&=%"):
            return why
    return ""


def patiently(fn, u, tries=5):
    """The Archive answers 429 when asked too often: wait, longer each time, and try again."""
    wait = 60
    for n in range(tries):
        try:
            return fn(u)
        except urllib.error.HTTPError as ex:
            if ex.code != 429 or n == tries - 1:
                raise
            time.sleep(wait); wait = min(wait * 2, 600)


def existing(u):
    q = "https://archive.org/wayback/available?url=" + urllib.parse.quote(u, safe="")
    with urllib.request.urlopen(q, timeout=60) as r:
        snap = json.load(r).get("archived_snapshots", {}).get("closest") or {}
    return snap.get("url", "") if snap.get("available") and snap.get("timestamp", "") >= "20261001" else ""


def save(u):
    req = urllib.request.Request("https://web.archive.org/save/" + u, headers={"User-Agent": "nutley-civic-map source archiver"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return r.geturl() if "/web/" in r.geturl() else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--send", action="store_true")
    ap.add_argument("--pause", type=float, default=15.0, help="seconds between saves, to stay within the Archive's limits")
    a = ap.parse_args()
    urls = [r["url"] for r in csv.DictReader(open(MANIFEST, encoding="utf-8"))]
    # only what was verified: the live copy re-checked against what we read (scripts/recheck_sources.py)
    recheck = os.path.join(ROOT, "research", "source-recheck.csv")
    ok = {r["url"]: r["status"] for r in csv.DictReader(open(recheck, encoding="utf-8"))} if os.path.exists(recheck) else {}
    def why(u):
        return reason(u) or ("" if ok.get(u) in ("same file", "quotes still present", "text unchanged") else "not verified: " + (ok.get(u) or "never fingerprinted"))
    keep = [u for u in urls if not why(u)]
    left = [(u, why(u)) for u in urls if why(u)]
    print(f"{len(urls)} cited links; {len(keep)} to archive; {len(left)} left out:")
    for u, why in left:
        print(f"  - {why}: {u}")
    if not a.send:
        print("\nDry run: nothing was sent. Add --send to archive.")
        return
    done = {r["url"]: r for r in csv.DictReader(open(OUT, encoding="utf-8"))} if os.path.exists(OUT) else {}
    for i, u in enumerate(keep, 1):
        if done.get(u, {}).get("archive_url"):
            continue
        row = dict(url=u, archive_url="", how="", checked=time.strftime("%Y-%m-%d"))
        try:
            try:  # a refused lookup must not block the save: the two are separate Archive services
                row["archive_url"], row["how"] = existing(u), "existing copy"
            except (urllib.error.URLError, OSError, ValueError):
                row["archive_url"] = ""
            if not row["archive_url"]:
                row["archive_url"], row["how"] = patiently(save, u), "saved now"
            time.sleep(a.pause)
        except Exception as ex:  # keep going; a failed link is listed with its error and retried on the next run
            row["how"] = "failed: " + str(ex)[:120]
        done[u] = row
        print(f"[{i}/{len(keep)}] {row['how']}: {u}", flush=True)
        with open(OUT, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["url", "archive_url", "how", "checked"]); w.writeheader(); w.writerows(done.values())


if __name__ == "__main__":
    main()
