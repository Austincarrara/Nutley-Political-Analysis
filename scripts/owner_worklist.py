"""Build research/owner-lookup-worklist.csv: for each large contracted supplier, what to look up and which documents to request to learn its owners.

The Township holds, for each contract, the ownership disclosure statement (N.J.S.A. 52:25-24.2, for corporations and partnerships), the Business
Entity Disclosure Certification (pay-to-play) and the business registration certificate. Those are not posted with the meeting files, so they are the
direct route to owners. The New Jersey Business Records Service (njportal.com) lists each entity's status and registered agent.
"""
import collections, csv, os, re

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "research")
ADDR = re.compile(r"(\d{1,5}(?:-\d{1,5})?\s+(?:[A-Za-z0-9\.]+\s+){0,3}(?:Avenue|Ave\.?|Street|St\.?|Road|Rd\.?|Drive|Dr\.?|Boulevard|Blvd\.?|Court|Ct\.?|Place|Pl\.?|Way|Lane|Ln\.?|Parkway|Pkwy|Highway|Hwy\.?|Terrace|Plaza)\b[^/]{0,70}?(?:New Jersey|N\.J\.|NJ|New York|NY|Pennsylvania|PA)\b[\s,\.]*\d{0,5})", re.I)


def main():
    summ = list(csv.DictReader(open(os.path.join(R, "vendor-summary.csv"), encoding="utf-8")))
    aw = list(csv.DictReader(open(os.path.join(R, "vendor-awards.csv"), encoding="utf-8")))
    led = {r["payee"]: r for r in csv.DictReader(open(os.path.join(R, "vendor-ledger.csv"), encoding="utf-8"))}
    var = {}
    for r in led.values():
        for v in [x.strip() for x in r["variants"].split("|") if x.strip()]:
            for piece in v.split(";"):
                var[piece.strip()] = r["payee"]
    per = collections.defaultdict(list)
    for a in sorted(aw, key=lambda x: x["meeting_date"]):
        if a["is_award"] != "yes":
            continue
        for p in [y.strip() for y in a["ledger_payees"].split("|") if y.strip()]:
            tgt = p if p in led else var.get(p)
            if tgt:
                per[tgt].append(a)
    rows = []
    n = 0
    for s in summ:
        if s["nature"] != "contracted supplier":
            continue
        n += 1
        if n > 60:
            break
        items = per.get(s["payee"], [])
        addr = ""
        for a in items:
            m = ADDR.search(re.sub(r"\s+", " ", a["title"]))
            if m:
                addr = re.sub(r"\s+", " ", m.group(1)).strip(" ,"); break
        res = ", ".join(f"{a['action_id']} ({a['meeting_date']})" for a in items[:3])
        rows.append({"priority": n, "payee_in_bill_lists": s["payee"], "paid_2021_to_oct_2026": s["total"], "main_department": s["top_department"],
                     "business_address_in_award_title": addr, "award_items_to_request": res,
                     "owner_status": s["owner_status"],
                     "look_up": "NJ Business Records Service: business name search (status, registered agent, formation date); county deed records for any property owner",
                     "request_from_clerk": "ownership disclosure statement (N.J.S.A. 52:25-24.2), Business Entity Disclosure Certification, business registration certificate, executed contract, and (public works) certified payroll"})
    cols = list(rows[0].keys())
    with open(os.path.join(R, "owner-lookup-worklist.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    print(len(rows), "rows;", sum(1 for r in rows if r["business_address_in_award_title"]), "with an address from an award title")


if __name__ == "__main__":
    main()
