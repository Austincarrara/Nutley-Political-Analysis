"""Refine the procurement process of each award item by reading the resolution text itself.

For every contract-type agenda item in research/vendor-awards.csv, find the resolution's section in the
meeting's 'BOC Resolutions' bundle (cached text), and tag the process language it contains: fair and open,
non-fair-and-open (N.J.S.A. 19:44A-20.5), cooperative or state contract, emergency, extraordinary
unspecifiable services, sole source, competitive bids or quotes, professional services.

usage: award_process.py --work WORKDIR [--actions research/actions.csv] [--awards research/vendor-awards.csv] [--out research/vendor-awards.csv]

The tags are what the resolution text says, not a legal finding. 'text_found' is 'no' when the meeting's
resolution bundle is not in the cache or the resolution number could not be located in it.
"""
import argparse, csv, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))


def squash(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def bundles(work):
    out = subprocess.run([sys.executable, "-I", os.path.join(HERE, "cache_tool.py"), "--work", work, "files", "--kind", "resolution",
                          "--body", "Board of Commissioners"], capture_output=True, text=True).stdout
    m = {}
    for line in out.splitlines():
        p = [x.strip() for x in line.split(" | ")]
        if len(p) >= 6 and p[3].startswith("BOC Resolutions"):
            m[p[0]] = p[5]
    return m


def load_text(work, url):
    for name in ("cache", "mcache", "xcache"):
        ip = os.path.join(work, name, "index.json")
        if not os.path.exists(ip):
            continue
        e = json.load(open(ip)).get(url)
        if e:
            tp = os.path.join(work, name, str(e.get("key") or e.get("file")).split(".")[0] + ".txt")
            if os.path.exists(tp):
                return open(tp, encoding="utf-8", errors="replace").read()
    return None


HDR = re.compile(r"No\.?\s*(\d{1,3})\s*-\s*(\d{2})\b")


def section(text, num, yy):
    heads = []
    for m in HDR.finditer(text):
        pre = text[max(0, m.start() - 160):m.start()].lower()
        if "seconded" in pre or "introduced" in pre:
            heads.append((m.start(), m.group(1), m.group(2)))
    for i, (pos, n, y) in enumerate(heads):
        if int(n) == int(num) and y == yy:
            end = heads[i + 1][0] if i + 1 < len(heads) else pos + 9000
            return text[pos:min(end, pos + 9000)]
    return None


TAGS = [
    ("emergency", r"emergency\s+(contract|purchase|repair|procurement|work|replacement|situation|condition|award|order)|40A:11-6(?![.\d])"),
    ("extraordinary unspecifiable services", r"extraordinary\s+unspecifiable|40A:11-5\(1\)\(a\)\(ii\)"),
    ("sole source / proprietary", r"sole\s+source|proprietary|40A:11-5\(1\)\(d\)"),
    ("non-fair-and-open", r"non[\s\-–]*fair"),
    ("fair and open", r"(?<!non)(?<!non-)(?<!non )fair[\s\-–]*(and|an|&)[\s\-–]*open"),
    ("cooperative purchasing", r"cooperative|co-?op\b|purchasing\s+(program|alliance|council|network|system)|40A:11-11"),
    ("state contract", r"state\s+contract|40A:11-12|52:34"),
    ("competitive bids", r"sealed\s+bids?|lowest\s+(responsible\s+)?(bidder|bid)\b|public\s+bidding|solicited\s+(public\s+)?bids?|public\s+bid\s+opening|bid\s+opening|received\s+bids?|bids?\s+(were|was)\s+(publicly\s+)?(received|opened)|bids?\s+received"),
    ("quotes (40A:11-6.1)", r"quotations?|40A:11-6\.1|\bquotes\b"),
    ("professional services", r"40A:11-5\(1\)\(a\)\(i\)|professional\s+services?"),
    ("public utility", r"public\s+utility|40A:11-5\(1\)\(f\)"),
    ("pay-to-play certification cited (19:44A-20.5)", r"19:44A-20\.5"),
]
ORDER = ["emergency", "extraordinary unspecifiable services", "sole source / proprietary", "non-fair-and-open", "fair and open",
         "cooperative purchasing", "state contract", "competitive bids", "quotes (40A:11-6.1)",
         "pay-to-play certification cited (19:44A-20.5)", "professional services", "public utility"]
LABEL = {"cooperative purchasing": "cooperative / state contract", "state contract": "cooperative / state contract",
         "pay-to-play certification cited (19:44A-20.5)": "non-fair-and-open (20.5 certification cited)",
         "competitive bids": "competitive bid", "quotes (40A:11-6.1)": "competitive quotes",
         "professional services": "professional services (process unstated)"}


EXEMPT = re.compile(r"(without|exempt\s+from|not\s+(subject\s+to|require)|outside\s+(of\s+)?)\s+(the\s+)?(requirements\s+of\s+)?(public\s+|competitive\s+)*bidd?ing", re.I)


def classify(t):
    # 'exempt from public bidding' states the opposite of a bid process; drop it before looking for bid language
    t = EXEMPT.sub(" ", t)
    tags = [name for name, pat in TAGS if re.search(pat, t, re.I)]
    for name in ORDER:
        if name in tags:
            return LABEL.get(name, name), tags
    return "", tags


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--actions", default="research/actions.csv")
    ap.add_argument("--awards", default="research/vendor-awards.csv")
    ap.add_argument("--out", default="research/vendor-awards.csv")
    a = ap.parse_args()
    bund = bundles(a.work)
    texts = {}
    acts = {r["action_id"]: r for r in csv.DictReader(open(a.actions, encoding="utf-8"))}
    rows = list(csv.DictReader(open(a.awards, encoding="utf-8")))
    found = 0
    for r in rows:
        r["title_award_type"] = r.get("title_award_type") or r["award_type"]
        act = acts[r["action_id"]]
        url = bund.get(act["meeting_date"]) or act["document_url"]
        sec = None
        if url:
            if url not in texts:
                texts[url] = load_text(a.work, url)
            if texts[url]:
                num, yy = act["number"].split("-")
                sec = section(texts[url], num, yy[-2:])
        r["text_found"] = "yes" if sec else "no"
        if sec:
            found += 1
            label, tags = classify(sec)
            r["process_tags"] = "; ".join(tags)
            t_title = r["title_award_type"]
            # keep an explicit title statement when the text gives none; otherwise the full text decides
            r["award_type"] = label or t_title
        else:
            r["process_tags"] = ""
            r["award_type"] = r["title_award_type"]
        r["award_type_mine"] = r["award_type"]  # notice_check.py --merge may later replace award_type; this column keeps my own reading
    cols = list(rows[0].keys())
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    print(f"{len(rows)} items; resolution text located for {found}")
    import collections
    print(collections.Counter(r["award_type"] for r in rows).most_common())


if __name__ == "__main__":
    main()
