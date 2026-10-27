"""Run two contracting tests from published red-flag guides on the project's own tables.

1. Change-order growth. For every contract that later received a change order in the Clerk's posted
   notices (research/award-notices.csv, 2021 to 2026), find the original award amount in the Board's
   resolutions (research/vendor-awards.csv) and add up the change orders.
   -> research/change-order-growth.csv
2. Amounts just under the limit. The no-bid award amounts (the same unique new-award items and the same
   grouping as procurement_summary.py), counted in $2,500 bands and at round figures, and the awards
   between $12,500 and $20,000 listed one by one. $17,500 is the level above which the State's
   pay-to-play rules apply to a contract awarded without a fair and open process.
   -> research/award-amount-bands.csv, research/no-bid-awards-near-limit.csv

These are counts, not findings. A round contract figure has ordinary reasons, and a change order can be
proper; the guides treat a pattern as a reason to look closer, not as proof.

usage: python3 -I scripts/tactics_tests.py
"""
import collections
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from procurement_summary import GROUP  # noqa: E402  (same process grouping as the page's no-bid count)

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "research")
LIMIT = 17500.0
NOBID = "no-bid professional or other"
# Typos in the Clerk's posted notices, corrected from the notice's own wording. The notice for change order 351-22 cites
# "Resolution Number 346-2, adopted by the Board of Commissioners on Tuesday, December 7, 2021"; the award to the same firm
# that day for "compliance, procedural and general legal issues" is Resolution 346-21.
NOTICE_FIX = {"346-2": "346-21"}


def rows(name):
    return list(csv.DictReader(open(os.path.join(R, name), encoding="utf-8")))


def norm(num):
    m = re.match(r"0*(\d+)-(\d{2})$", num.strip())
    return f"{m.group(1)}-{m.group(2)}" if m else num.strip()


def write(name, out):
    with open(os.path.join(R, name), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0].keys()))
        w.writeheader()
        w.writerows(out)
    print(f"wrote research/{name} ({len(out)} rows)")


def unique_awards(aw):
    """New-award items, one per award, as procurement_summary.py counts them."""
    seen, uniq = set(), []
    for r in sorted(aw, key=lambda r: r["meeting_date"]):
        if r["is_award"] != "yes" or r["action_kind"] not in ("award", "contract", "agreement"):
            continue
        key = (r["ledger_payees"] or re.sub(r"\W+", "", r["title"])[:40], r["amount"], re.sub(r"\W+", "", r["title"].lower())[:45])
        if key in seen:
            continue
        seen.add(key)
        uniq.append(r)
    return uniq


def change_orders(aw):
    by_num = {}
    for r in aw:
        if r["is_award"] == "yes" and r["number"] and norm(r["number"]) not in by_num:
            by_num[norm(r["number"])] = r
    groups = collections.OrderedDict()
    for n in rows("award-notices.csv"):
        if n["notice_kind"] != "change order":
            continue
        found = re.findall(r"\b(\d{1,3}-\d{1,2})\b", n["original"])
        key = norm(NOTICE_FIX.get(found[0], found[0])) if found else n["original"].strip()
        groups.setdefault(key, []).append(n)
    out = []
    for key, lst in groups.items():
        o = by_num.get(key)
        orig = float(o["amount"]) if o and o["amount"] else None
        co = round(sum(float(x["amount"] or 0) for x in lst), 2)
        lst.sort(key=lambda x: (x["year"], int(x["change_order"] or 0)))
        out.append(dict(
            original_resolution=key, award_date=o["meeting_date"] if o else "", awardee=lst[0]["awardee"],
            process=GROUP.get(o["award_type"], "") if o else "", original_amount=f"{orig:.2f}" if orig is not None else "",
            change_orders=len(lst), change_order_total=f"{co:.2f}",
            total=f"{orig + co:.2f}" if orig is not None else "",
            growth_pct=f"{100 * co / orig:.0f}" if orig else "",
            under_limit_then_over="yes" if orig is not None and orig <= LIMIT < orig + co else "",
            change_order_resolutions="; ".join(x["resolution"] for x in lst),
            purpose=lst[-1]["nature"][:120], original_url=o["document_url"] if o else "",
            notice_urls="; ".join(dict.fromkeys(x["notice_url"] for x in lst))))
    out.sort(key=lambda d: -float(d["change_order_total"]))
    return out


def bands(uniq):
    nb = [r for r in uniq if GROUP[r["award_type"]] == NOBID and r["amount"]]
    edges = list(range(0, 30001, 2500))
    out = []
    for lo, hi in zip(edges, edges[1:]):
        n = sum(1 for r in nb if lo < float(r["amount"]) <= hi)
        out.append(dict(kind="band", low=lo, high=hi, label=f"${lo:,}-${hi:,}", awards=n))
    out.append(dict(kind="band", low=30000, high="", label="over $30,000", awards=sum(1 for r in nb if float(r["amount"]) > 30000)))
    exact = collections.Counter(float(r["amount"]) for r in nb)
    for v in (5000, 7500, 10000, 12500, 15000, 17500, 20000, 25000, 30000):
        out.append(dict(kind="exact", low=v, high=v, label=f"exactly ${v:,}", awards=exact.get(float(v), 0)))
    near = [dict(meeting_date=r["meeting_date"], resolution=r["number"], sponsor=r["sponsor"], amount=r["amount"],
                 payee=r["ledger_payees"].split(" | ")[0], title=r["title"][:160], document_url=r["document_url"])
            for r in sorted(nb, key=lambda r: (float(r["amount"]), r["meeting_date"])) if 12500 <= float(r["amount"]) <= 20000]
    return out, near, len(nb)


def main():
    aw = rows("vendor-awards.csv")
    co = change_orders(aw)
    write("change-order-growth.csv", co)
    band_rows, near, n = bands(unique_awards(aw))
    write("award-amount-bands.csv", band_rows)
    write("no-bid-awards-near-limit.csv", near)
    nb_co = [r for r in co if r["process"] == NOBID]
    print(f"no-bid award items with an amount: {n}")
    print(f"contracts with posted change orders: {len(co)}; no-bid ones: {len(nb_co)}, change orders ${sum(float(r['change_order_total']) for r in nb_co):,.0f}")
    print("started at or under $17,500 and ended above it:", [r["original_resolution"] for r in co if r["under_limit_then_over"]])


if __name__ == "__main__":
    main()
