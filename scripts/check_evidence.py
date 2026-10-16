"""Search cached source documents for the terms that would confirm each
relationship, and print the matching passages for review.

Usage: python3 check_evidence.py SHEET_XLSX CACHE_DIR CHECKS_CSV [REL_ID ...]

CHECKS_CSV has columns rel_id, records, extra_urls, terms. 'records' lists
spreadsheet record numbers whose cited URLs are searched; 'extra_urls' adds
other documents (fetched into the cache beforehand); 'terms' is a
';'-separated list where each term may hold '|' alternatives. A source
'supports' a relationship when every term is found in it. The passages are
printed so a person can judge whether the text actually says what the
relationship claims — a term match alone is not proof.
"""
import csv
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sources import load_sheet  # noqa: E402

URL_COLS = ("Primary Verified Source URL", "Secondary Verified Source URL")


def norm(text):
    return re.sub(r"\s+", " ", text.replace("’", "'").replace("–", "-").replace("—", "-"))


def find(text, alternatives):
    for alt in alternatives:
        m = re.search(re.escape(alt).replace(r"\ ", r"\s*"), text, re.I)
        if m:
            return m
    return None


def main():
    sheet = {r["id"]: r for r in load_sheet(sys.argv[1])}
    cache = sys.argv[2]
    index = json.load(open(os.path.join(cache, "index.json")))
    only = set(sys.argv[4:])
    for row in csv.DictReader(open(sys.argv[3])):
        if only and row["rel_id"] not in only:
            continue
        urls = []
        for rid in filter(None, re.split(r"[ ;,]+", row["records"])):
            rec = sheet[int(rid)]
            urls += [rec[c].strip() for c in URL_COLS]
        urls += [u for u in row.get("extra_urls", "").split() if u]
        terms = [[a.strip() for a in t.split("|")] for t in row["terms"].split(";") if t.strip()]
        print(f"\n=== {row['rel_id']}  terms: {row['terms']}")
        for url in dict.fromkeys(urls):
            entry = index.get(url)
            if not entry:
                print(f"  [not cached] {url[:100]}")
                continue
            verdict = entry["verdict"]
            text = ""
            path = os.path.join(cache, entry["key"] + ".txt")
            if os.path.exists(path):
                text = norm(open(path, errors="replace").read())
            hits = [find(text, alts) for alts in terms]
            found = sum(1 for h in hits if h)
            status = "SUPPORTS" if found == len(terms) and terms else f"{found}/{len(terms)} terms"
            print(f"  [{verdict} | {status}] {url[:100]}")
            for alts, h in zip(terms, hits):
                if h:
                    s = max(0, h.start() - 160)
                    print(f"      '{alts[0]}': …{text[s:h.end() + 160]}…")


if __name__ == "__main__":
    main()
