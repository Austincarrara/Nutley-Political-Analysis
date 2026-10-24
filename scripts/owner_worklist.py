"""Build research/owner-lookup-worklist.csv: for each large contracted supplier, what to look up and which documents to request to learn its owners.

The Township holds, for each contract, the ownership disclosure statement (N.J.S.A. 52:25-24.2, for corporations and partnerships), the Business
Entity Disclosure Certification (pay-to-play) and the business registration certificate. Those are not posted with the meeting files, so they are the
direct route to owners. The New Jersey Business Records Service (njportal.com) lists each entity's status and registered agent.
"""
import collections, csv, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vendor_awards import ALIASES, key_variants, match_tokens  # same name matching that links award items to bill-list payees

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "research")
ADDR = re.compile(r"(\d{1,5}(?:-\d{1,5})?\s+(?:[A-Za-z0-9\.]+\s+){0,3}(?:Avenue|Ave\.?|Street|St\.?|Road|Rd\.?|Drive|Dr\.?|Boulevard|Blvd\.?|Court|Ct\.?|Place|Pl\.?|Way|Lane|Ln\.?|Parkway|Pkwy|Highway|Hwy\.?|Terrace|Plaza)\b[^/]{0,70}?(?:New Jersey|N\.J\.|NJ|New York|NY|Pennsylvania|PA)\b[\s,\.]*\d{0,5})", re.I)


def num_key(num):
    try:
        n, y = num.split("-")
        return f"{int(n)}-{y}"
    except ValueError:
        return num


def payee_keys(payee):
    """Whole-name and alias keys only: a shared first word ('Turn Out Uniforms', 'Turn Out Fire & Safety') is not an identity."""
    keys = {" ".join(match_tokens(k)) for k in ALIASES.get(payee, [])}
    keys.add(" ".join(match_tokens(payee)))
    return [k for k in keys if k]


def names_payee(keys, text):
    ct = " ".join(match_tokens(text))
    return any(re.search(r"(?<![A-Z0-9])" + re.escape(k) + r"(?![A-Z0-9])", ct) for k in keys)


def main():
    notices = collections.defaultdict(list)
    all_notices = []
    path = os.path.join(R, "award-notices.csv")
    if os.path.exists(path):  # the Clerk's posted notices give the awardee's legal name and business address
        for n in csv.DictReader(open(path, encoding="utf-8")):
            if n["resolution"] and n["awardee"] and n["notice_kind"] in ("award", "renewal", "extension", "amendment", "change order"):
                notices[num_key(n["resolution"])].append(n)
                all_notices.append(n)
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
        seen_n = {}
        for a in items:
            for nt in notices.get(num_key(a["number"]), []):
                seen_n.setdefault((nt["awardee"], nt["awardee_address"]), nt)
        keys = payee_keys(s["payee"])
        for nt in all_notices:  # notices for resolutions outside my award table (for example the Oct 20, 2026 meeting)
            if names_payee(keys, nt["awardee"]):
                seen_n.setdefault((nt["awardee"], nt["awardee_address"]), nt)
        latest = max((v for v in seen_n.values() if v["awardee_address"]), key=lambda x: x["year"], default=None)  # newest entry that prints an address
        notice_addr = f"{latest['awardee']}, {latest['awardee_address']} (Res. {latest['resolution']}, notice {latest['notice_id']}, {latest['year']})" if latest else ""
        notice_names = " | ".join(dict.fromkeys(k[0] for k in seen_n))[:300]
        rows.append({"priority": n, "payee_in_bill_lists": s["payee"], "paid_2021_to_oct_2026": s["total"], "main_department": s["top_department"],
                     "business_address_in_award_title": addr, "name_and_address_in_clerk_notice": notice_addr,
                     "names_used_in_notices": notice_names, "award_items_to_request": res,
                     "owner_status": s["owner_status"],
                     "look_up": "NJ Business Records Service: business name search (status, registered agent, formation date); county deed records for any property owner",
                     "request_from_clerk": "ownership disclosure statement (N.J.S.A. 52:25-24.2), Business Entity Disclosure Certification, business registration certificate, executed contract, and (public works) certified payroll"})
    cols = list(rows[0].keys())
    with open(os.path.join(R, "owner-lookup-worklist.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)
    print(len(rows), "rows;", sum(1 for r in rows if r["business_address_in_award_title"]), "with an address from an award title;",
          sum(1 for r in rows if r["name_and_address_in_clerk_notice"]), "with a name and address from a Clerk's notice;",
          sum(1 for r in rows if r["business_address_in_award_title"] or r["name_and_address_in_clerk_notice"]), "with either")


if __name__ == "__main__":
    main()
