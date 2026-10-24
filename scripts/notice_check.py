"""Compare how the Township's posted notices say each contract was awarded with how I labelled the same resolution,
and (with --merge) fill labels I could not read from the agenda or resolution text with the notice's wording.

usage: notice_check.py [--notices research/award-notices.csv] [--awards research/vendor-awards.csv]
                       [--out research/notice-check.csv] [--merge]

Run order: vendor_awards.py, award_process.py, award_notices.py, notice_check.py --merge.

Join key: resolution number and year (for example 313-22). 'mine' is award_type in vendor-awards.csv (agenda title and the
resolution's own text); 'notice' is the Clerk's posted notice (research/award-notices.csv). Both are readings of wording,
not legal findings.

result values
  agree       same process family, or my label is one of the processes the notice names together (IPS Group: proprietary and cooperative)
  compatible  different words for the same arrangement (a shared-services agreement the notice files under professional services;
              a quotation under N.J.S.A. 40A:11-6.1 that the resolution also certifies under the pay-to-play law)
  differ      the notice and the resolution describe different processes
  filled      my label was silent or generic and the notice states a process
  notice gives no process / resolution not in my award table
"""
import argparse, collections, csv

MINE = {"non-fair-and-open": "no-bid", "non-fair-and-open (20.5 certification cited)": "no-bid", "sole source / proprietary": "no-bid",
        "professional services (process unstated)": "generic", "fair and open": "competitive", "competitive bid": "competitive",
        "competitive quotes": "competitive", "cooperative / state contract": "cooperative", "emergency": "emergency",
        "shared / interlocal / municipal service agreement": "shared", "public utility": "no-bid", "public utility exemption": "no-bid",
        "extraordinary unspecifiable services": "no-bid", "unstated": "silent", "": "silent"}
NOTICE = {"non-fair-and-open": "no-bid", "sole source": "no-bid", "professional services (basis not stated)": "generic",
          "fair-and-open": "competitive", "quotes": "competitive", "cooperative/state": "cooperative", "emergency": "emergency",
          "shared-service": "shared", "surplus sale": "other", "other": "other"}
# notice class -> the vocabulary used in vendor-awards.csv
TO_LABEL = {"non-fair-and-open": "non-fair-and-open", "sole source": "sole source / proprietary", "fair-and-open": "fair and open",
            "quotes": "competitive quotes", "cooperative/state": "cooperative / state contract", "emergency": "emergency",
            "shared-service": "shared / interlocal / municipal service agreement",
            "professional services (basis not stated)": "professional services (process unstated)"}
FAMILY_OF_CLASS = {"cooperative/state": "cooperative", "emergency": "emergency", "sole source": "no-bid", "non-fair-and-open": "no-bid",
                   "fair-and-open": "competitive", "quotes": "competitive", "shared-service": "shared"}


def key(num):
    try:
        n, y = num.split("-")
        return f"{int(n)}-{y}"
    except ValueError:
        return num


def judge(mine_label, n):
    mf, nf = MINE.get(mine_label, "silent"), NOTICE.get(n["stated_class"], "other")
    named = {FAMILY_OF_CLASS[c.strip()] for c in (n.get("stated_classes") or "").split(";") if c.strip() in FAMILY_OF_CLASS}
    if nf == "other":
        return "notice gives no process"
    if nf == "generic":  # 'professional services' with no award-process wording
        return "compatible" if mf in ("no-bid", "generic", "shared") else "notice gives no process"
    if mf in ("silent", "generic"):
        return "filled" if nf != "generic" else "notice gives no process"
    if mf == nf or mf in named:
        return "agree"
    if (mf == "no-bid" and n["stated_class"] == "quotes") or (mf == "shared" and nf in ("no-bid", "generic")):
        return "compatible"
    return "differ"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--notices", default="research/award-notices.csv")
    ap.add_argument("--awards", default="research/vendor-awards.csv")
    ap.add_argument("--out", default="research/notice-check.csv")
    ap.add_argument("--merge", action="store_true", help="write notice columns and fill silent labels in the awards file")
    a = ap.parse_args()
    kinds = ("award", "renewal", "shared services agreement", "municipal / shared services agreement")
    notices = [r for r in csv.DictReader(open(a.notices, encoding="utf-8")) if r["stated_class"] and r["notice_kind"] in kinds]
    award_rows = list(csv.DictReader(open(a.awards, encoding="utf-8")))
    for r in award_rows:
        r["award_type_mine"] = r.get("award_type_mine") or r["award_type"]
    by_num = collections.defaultdict(list)
    for r in award_rows:
        by_num[key(r["number"])].append(r)
    rows, c, hit = [], collections.Counter(), {}
    for n in notices:
        k = key(n["resolution"])
        match = by_num.get(k, [])
        base = dict(notice_id=n["notice_id"], resolution=n["resolution"], awardee=n["awardee"], notice_class=n["stated_class"],
                    notice_classes=n.get("stated_classes", ""), notice_wording=n["stated_award_type"][:240], notice_url=n["notice_url"])
        if not match:
            rows.append(dict(base, my_label="", result="resolution not in my award table", agenda_title=""))
            c["resolution not in my award table"] += 1
            continue
        m = match[0]
        res = judge(m["award_type_mine"], n)
        c[res] += 1
        rows.append(dict(base, my_label=m["award_type_mine"], result=res, agenda_title=m["title"][:200]))
        hit.setdefault(k, (n, res))
    cols = ["notice_id", "resolution", "awardee", "notice_class", "notice_classes", "my_label", "result", "agenda_title", "notice_wording", "notice_url"]
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    print(f"{len(notices)} award-type notice entries")
    for kk, v in c.most_common():
        print(f"  {v:4d}  {kk}")
    both = c["agree"] + c["compatible"] + c["differ"]
    if both:
        print(f"where both state a process: {c['agree']} agree, {c['compatible']} compatible, {c['differ']} differ (of {both})")
    if a.merge:
        added = ["notice_id", "notice_class", "notice_check", "award_type_source"]
        filled = 0
        for r in award_rows:
            n_res = hit.get(key(r["number"]))
            r["award_type"] = r["award_type_mine"]
            r["award_type_source"] = "resolution text" if r.get("process_tags") else ("agenda title" if r["award_type"] not in ("", "unstated") else "none")
            r["notice_id"], r["notice_class"], r["notice_check"] = "", "", ""
            if n_res:
                n, res = n_res
                r["notice_id"], r["notice_class"], r["notice_check"] = n["notice_id"], n["stated_class"], res
                if res == "filled":
                    r["award_type"] = TO_LABEL.get(n["stated_class"], r["award_type_mine"])
                    r["award_type_source"] = "Clerk's notice"
                    filled += 1
        cols = [c_ for c_ in award_rows[0].keys() if c_ not in added and c_ != "award_type_mine"] + ["award_type_mine"] + added
        with open(a.awards, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            w.writerows(award_rows)
        print(f"merged into {a.awards}: {filled} labels filled from the Clerk's notice")
        print(collections.Counter(r["award_type"] for r in award_rows).most_common())


if __name__ == "__main__":
    main()
