"""One row per merged payee: payments, how the Board awarded its work, which commissioner's department sponsored it, and what is known of the owners.

usage: vendor_summary.py [--top N]   (reads research/vendor-ledger.csv, vendor-awards.csv, vendor-owners.csv; writes research/vendor-summary.csv)
"""
import argparse, collections, csv, os, re, sys

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "research")
GROUP = {"non-fair-and-open": "no-bid", "non-fair-and-open (20.5 certification cited)": "no-bid", "professional services (process unstated)": "no-bid",
         "emergency": "emergency", "sole source / proprietary": "sole source", "competitive bid": "competitive bid", "fair and open": "fair and open",
         "cooperative / state contract": "cooperative/state", "public utility": "public utility", "shared / interlocal / municipal service agreement": "shared/interlocal",
         "unstated": "process not stated"}
SPONSOR_DEPT = {"Kelly": "Public Affairs & Health", "Evans": "Revenue & Finance", "Petracco": "Public Safety", "Scarpelli": "Public Works", "Tucci": "Parks & Public Property"}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--top", type=int, default=150); a = ap.parse_args()
    led = list(csv.DictReader(open(os.path.join(R, "vendor-ledger.csv"), encoding="utf-8")))
    aw = list(csv.DictReader(open(os.path.join(R, "vendor-awards.csv"), encoding="utf-8")))
    own = list(csv.DictReader(open(os.path.join(R, "vendor-owners.csv"), encoding="utf-8")))
    raw2led = {}
    for r in led:
        raw2led[r["payee"]] = r["payee"]
    # awards link by raw payee names; find the merged row whose variants contain it
    var = {}
    for r in led:
        for v in [x.strip() for x in r["variants"].split("|") if x.strip()]:
            for piece in v.split(";"):
                var[piece.strip()] = r["payee"]
    per = collections.defaultdict(list)
    seen = set()
    for x in sorted(aw, key=lambda x: x["meeting_date"]):
        if x["is_award"] != "yes":
            continue
        for p in [y.strip() for y in x["ledger_payees"].split("|") if y.strip()]:
            tgt = raw2led.get(p) or var.get(p)
            if not tgt:
                continue
            k = (tgt, re.sub(r"\W+", "", x["title"].lower())[:50], x["amount"])
            if k in seen:
                continue
            seen.add(k); per[tgt].append(x)
    ownmap = collections.defaultdict(list)
    for o in own:
        if o.get("ledger_payee"):
            ownmap[o["ledger_payee"]].append(o)
    out = []
    sup = [r for r in led if r["payee_kind"] == "supplier or service provider"][: a.top]
    for r in sup:
        items = per.get(r["payee"], [])
        mix = collections.Counter(GROUP.get(i["award_type"], i["award_type"]) for i in items if i["action_kind"] in ("award", "contract", "agreement"))
        spons = collections.Counter(i["sponsor"] for i in items if i["sponsor"])
        os_ = ownmap.get(r["payee"], [])
        people = "; ".join(sorted({o["person"] for o in os_ if o["person"]}))
        nature = "contracted supplier" if (items or int(r["lines"]) >= 10) else ("Revenue & Finance payee with no award (consistent with tax refund or lien redemption; purpose not stated)" if r["top_department"] == "Revenue & Finance" else "small or one-off payee")
        out.append({"payee": r["payee"], "total": r["total"], "lines": r["lines"], "first": r["first"], "last": r["last"],
                    **{k: r[k] for k in ("y2021", "y2022", "y2023", "y2024", "y2025", "y2026")},
                    "top_department": r["top_department"], "nature": nature, "award_items_unique": len(items),
                    "award_mix_new_awards": "; ".join(f"{k} {v}" for k, v in mix.most_common()),
                    "sponsors": "; ".join(f"{k} {v}" for k, v in spons.most_common()),
                    "owner_status": ("documented in vendor-owners.csv" if os_ else "not established from public sources reviewed"),
                    "principals_documented": people, "owner_rows": ", ".join(o["owner_id"] for o in os_)})
    cols = list(out[0].keys())
    with open(os.path.join(R, "vendor-summary.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(out)
    print(len(out), "rows")


if __name__ == "__main__":
    main()
