"""Summarise how new contract awards were made, by year, from research/vendor-awards.csv.

Counts unique new-award agenda items (awards, contracts, agreements; not change orders, extensions or renewals), collapsing repeats of the same
award across agendas. 'process' is what the resolution text says (see award_process.py), or the Clerk's posted notice where the text is silent
(notice_check.py --merge), not a legal finding. Stated amounts are the first dollar
figure in the item (usually a not-to-exceed amount, sometimes for several years) and are not payments.

usage: procurement_summary.py   -> research/procurement-summary.csv
"""
import collections, csv, os, re

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "research")
GROUP = {"non-fair-and-open": "no-bid professional or other", "non-fair-and-open (20.5 certification cited)": "no-bid professional or other",
         "professional services (process unstated)": "no-bid professional or other", "emergency": "emergency", "sole source / proprietary": "sole source",
         "competitive bid": "competitive bid", "fair and open": "fair and open (RFP or bid)", "cooperative / state contract": "cooperative or state contract",
         "public utility": "public utility exemption", "public utility exemption": "public utility exemption",
         "extraordinary unspecifiable services": "no-bid professional or other", "competitive quotes": "competitive quotes",
         "shared / interlocal / municipal service agreement": "shared or interlocal service", "unstated": "process not stated"}
ORDER = ["competitive bid", "fair and open (RFP or bid)", "competitive quotes", "cooperative or state contract", "no-bid professional or other", "sole source",
         "emergency", "public utility exemption", "shared or interlocal service", "process not stated"]


def main():
    aw = list(csv.DictReader(open(os.path.join(R, "vendor-awards.csv"), encoding="utf-8")))
    seen, uniq = set(), []
    for r in sorted(aw, key=lambda r: r["meeting_date"]):
        if r["is_award"] != "yes" or r["action_kind"] not in ("award", "contract", "agreement"):
            continue
        key = (r["ledger_payees"] or re.sub(r"\W+", "", r["title"])[:40], r["amount"], re.sub(r"\W+", "", r["title"].lower())[:45])
        if key in seen:
            continue
        seen.add(key); uniq.append(r)
    cnt = collections.defaultdict(collections.Counter); amt = collections.defaultdict(collections.Counter)
    for r in uniq:
        g = GROUP[r["award_type"]]
        cnt[r["year"]][g] += 1
        if r["amount"]:
            amt[r["year"]][g] += float(r["amount"])
    rows = []
    for y in sorted(cnt):
        for g in ORDER:
            rows.append({"year": y, "process": g, "items": cnt[y][g], "stated_amount": f"{amt[y][g]:.0f}"})
    for g in ORDER:
        rows.append({"year": "2021-2026", "process": g, "items": sum(cnt[y][g] for y in cnt), "stated_amount": f"{sum(amt[y][g] for y in amt):.0f}"})
    with open(os.path.join(R, "procurement-summary.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["year", "process", "items", "stated_amount"]); w.writeheader(); w.writerows(rows)
    tot = len(uniq)
    print(tot, "unique new-award items;", sum(1 for r in uniq if r.get("award_type_source") == "Clerk's notice"), "take their process from the Clerk's notice")
    for g in ORDER:
        n = sum(cnt[y][g] for y in cnt); a = sum(amt[y][g] for y in amt)
        print(f"  {g:32} {n:4} ({100*n/tot:4.1f}%)  stated ${a:>12,.0f}")


if __name__ == "__main__":
    main()
