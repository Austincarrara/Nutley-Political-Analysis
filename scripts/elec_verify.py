"""Check each contribution row against ELEC's per-record endpoint, and keep a text snapshot of the record for quote checking.

usage: elec_verify.py --work WORKDIR [--rows research/elec-contributions-nutley.csv] [--out research/elec-record-check.csv] [--only IDS_CSV]

For every contrib_id the script asks the e-file site's detail endpoint (the one the record link's page calls) for the record and compares it with the
row in the table: contributor, contributor type, contribution type, date, amount, recipient and recipient entity, city, employer. Responses are cached
under WORKDIR/elec/detail/. A snapshot of each record, written as one line of text, is stored in WORKDIR/xcache under the record link, so that
check_quotes.py can confirm a table's record_text against what the site returned (see record_text() in elec_crossmatch.py for the wording).

Output columns: contrib_id, status ('match' or 'differs'), differing_fields, record_link.
"""
import argparse, csv, hashlib, json, os, sys, time

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from elec_crossmatch import record_text, LINK  # noqa: E402

BASE = "https://www.njelecefilesearch.com"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36", "X-Requested-With": "XMLHttpRequest"}
PAUSE = 0.7


def api_row(j):
    """The detail record in the same field names as the table rows."""
    return {"contributor": j.get("CONTRIBUTOR") or "", "contributor_type": j.get("ContributorType") or "", "contribution_type": j.get("ContributionType") or "",
            "date": (j.get("CONT_DATE") or "")[:10], "amount": j.get("CONT_AMT"), "recipient": j.get("CAND_NAME") or "", "recipient_entity_s": str(j.get("ENTITY_S") or ""),
            "election_year": str(j.get("ELECTIONYEAR") or ""), "recipient_office": j.get("OFFICE") or "", "city": j.get("CITY") or "", "state": j.get("STATE") or "",
            "employer": j.get("EMP_NAME") or "", "occupation": j.get("OccupationName") or ""}


def same(field, a, b):
    if field == "amount":
        try:
            return abs(float(a) - float(b)) < 0.005
        except (TypeError, ValueError):
            return False
    return (str(a or "").strip().upper() == str(b or "").strip().upper())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--rows", default="research/elec-contributions-nutley.csv")
    ap.add_argument("--out", default="research/elec-record-check.csv")
    a = ap.parse_args()
    rows = list(csv.DictReader(open(a.rows, encoding="utf-8")))
    cache = os.path.join(a.work, "elec", "detail")
    os.makedirs(cache, exist_ok=True)
    xdir = os.path.join(a.work, "xcache")
    os.makedirs(xdir, exist_ok=True)
    idx_path = os.path.join(xdir, "index.json")
    idx = json.load(open(idx_path)) if os.path.exists(idx_path) else {}
    s = requests.Session(); s.headers.update(UA)
    warmed = False
    out, n_new = [], 0
    for r in rows:
        cid = r["contrib_id"]
        cp = os.path.join(cache, cid + ".json")
        if os.path.exists(cp):
            j = json.load(open(cp, encoding="utf-8"))
        else:
            if not warmed:
                s.get(BASE + "/ViewContributorDetails2?cid=" + cid, timeout=40); warmed = True
            for attempt in range(4):
                time.sleep(PAUSE)
                resp = s.get(BASE + "/api/VWContributionDetail/GetDataByHeaderId", params={"Id": cid}, timeout=60)
                if resp.status_code == 200:
                    j = resp.json(); break
                time.sleep(3 * (attempt + 1))
            else:
                out.append({"contrib_id": cid, "status": "not fetched", "differing_fields": "", "record_link": LINK + cid}); continue
            json.dump(j, open(cp, "w", encoding="utf-8")); n_new += 1
        ar = api_row(j)
        diff = [f for f in ("contributor", "contributor_type", "contribution_type", "date", "amount", "recipient", "recipient_entity_s", "city", "employer")
                if not same(f, r.get(f), ar.get(f))]
        out.append({"contrib_id": cid, "status": "match" if not diff else "differs", "differing_fields": "; ".join(diff), "record_link": LINK + cid})
        url = LINK + cid
        text = record_text(ar)
        key = hashlib.sha1(url.encode()).hexdigest()
        open(os.path.join(xdir, key + ".txt"), "w", encoding="utf-8").write(text)
        idx[url] = {"url": url, "key": key, "status": 200, "final_url": url, "content_type": "application/json", "size": len(text), "kind": "json", "pages": 1,
                    "text_len": len(text), "verdict": "ok", "note": "text rendering of the ELEC detail endpoint's JSON fields"}
    json.dump(idx, open(idx_path + ".tmp", "w"), indent=1); os.replace(idx_path + ".tmp", idx_path)
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["contrib_id", "status", "differing_fields", "record_link"]); w.writeheader(); w.writerows(out)
    bad = [o for o in out if o["status"] != "match"]
    print(f"{len(out)} records checked ({n_new} fetched now); {len(out) - len(bad)} match, {len(bad)} differ or were not fetched")
    for o in bad[:20]:
        print("  ", o["contrib_id"], o["status"], o["differing_fields"])


if __name__ == "__main__":
    main()
