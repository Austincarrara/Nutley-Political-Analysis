"""Pull campaign-finance records from the NJ Election Law Enforcement Commission's public e-file search (njelecefilesearch.com).

The site's pages are JavaScript front ends over JSON endpoints; this script calls the same endpoints a browser does, one request at a time
with a pause, and caches every response under WORKDIR/elec/ so reruns do not repeat requests.

usage:
  elec_pull.py recipients --work W [--out research/elec-recipients.csv] [--from-year 2016]
      Entities (candidates, joint committees, party committees, PACs) located in Nutley (ELEC location code 716).
  elec_pull.py received --work W [--recipients research/elec-recipients.csv] [--out research/elec-contributions-nutley.csv]
      Every itemized contribution reported by those recipients.
  elec_pull.py expenses --work W [--recipients research/elec-recipients.csv] [--out research/elec-expenses-nutley.csv]
      Every itemized expenditure reported by those recipients (payee, description, check date, amount; no street addresses).
  elec_pull.py search --work W --names research/elec-search-names.csv [--out research/elec-name-matches.csv] [--from 01/01/2019]
      Contributions by named businesses and people (any recipient in New Jersey); the recipient's location is kept so Nutley and Essex
      recipients can be separated.

Reports under the Campaign Finance Act itemize a contributor once the contributor's total exceeds the reporting threshold ($300 until the 2023
primary, $200 after it; P.L. 2023, c.30, s.4), and filers may report smaller gifts as one lump-sum row ('UNDER 200'). Names are as the filer typed
them; a match by name is a candidate match, not an identity.
"""
import argparse, csv, hashlib, json, os, sys, time

import requests

BASE = "https://www.njelecefilesearch.com"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36",
      "X-Requested-With": "XMLHttpRequest"}
NUTLEY, ESSEX = "716", "700"
PAUSE = 0.8

ECOLS = [("ENTITYNAME", "ENTITYNAME"), ("LOCATION", "LOCATION"), ("OFFICE", "OFFICE"), ("PARTY", "PARTY"), ("ELECTIONTYPE", "ELECTIONTYPE"), ("ELECTIONYEAR", "ELECTIONYEAR")]
CCOLS = [("CONTRIBUTOR", "CONTRIBUTOR"), ("Address", "STREET1"), ("EMP_NAME", "EMP_NAME"), ("EmployerAddress", "EMP_STREET1"), ("OccupationName", "OccupationName"),
         ("CAND_NAME", "CAND_NAME"), ("ContributorType", "ContributorType"), ("ContributionType", "ContributionType"), ("CONT_DATE", "CONT_DATE"),
         ("CONT_AMT", "CONT_AMT"), ("CONTRIB_S", "CONTRIB_S")]


class Client:
    def __init__(self, work):
        self.dir = os.path.join(work, "elec")
        os.makedirs(self.dir, exist_ok=True)
        self.s = requests.Session()
        self.s.headers.update(UA)
        self.ready = False
        self.calls = 0

    def _warm(self):
        if not self.ready:
            self.s.get(BASE + "/SearchContributionByContributor", timeout=40)
            self.ready = True

    def post(self, path, data):
        key = hashlib.sha1((path + json.dumps(data, sort_keys=True)).encode()).hexdigest()
        cp = os.path.join(self.dir, key + ".json")
        if os.path.exists(cp):
            return json.load(open(cp, encoding="utf-8"))
        self._warm()
        for attempt in range(4):
            time.sleep(PAUSE)
            r = self.s.post(BASE + path, data=data, timeout=120)
            self.calls += 1
            if r.status_code == 200:
                j = r.json()
                json.dump(j, open(cp, "w", encoding="utf-8"))
                return j
            time.sleep(3 * (attempt + 1))
        raise RuntimeError(f"{path} failed: {r.status_code} {r.text[:200]}")


def table_params(cols, order, start, length):
    d = {"draw": 1, "start": start, "length": length, "search[value]": "", "search[regex]": "false"}
    for k, (col, dirn) in enumerate(order):
        d[f"order[{k}][column]"] = col
        d[f"order[{k}][dir]"] = dirn
    for i, (dta, nm) in enumerate(cols):
        d[f"columns[{i}][data]"] = dta; d[f"columns[{i}][name]"] = nm
        d[f"columns[{i}][searchable]"] = "true"; d[f"columns[{i}][orderable]"] = "true"
        d[f"columns[{i}][search][value]"] = ""; d[f"columns[{i}][search][regex]"] = "false"
    return d


def entities(c, extra, page=100):
    out, start = [], 0
    while True:
        d = table_params(ECOLS, [(5, "desc"), (0, "asc")], start, page)
        d.update(extra)
        j = c.post("/api/VWEntity/Entities20", d)
        out += j["data"]
        start += page
        if start >= j["recordsTotal"] or not j["data"]:
            return out


def contributions(c, params, page=500):
    """All contribution rows for a search; returns (rows, recordsTotal)."""
    out, start, total = [], 0, 0
    base = {"ENTITY_S": "", "ContributorLastName": "", "ContributorFirstName": "", "ContributorMI": "", "ContributorSuffix": "", "ContributorNonIndName": "",
            "Street": "", "City": "", "State": "", "ZIP": "", "ContributorTypeCodes": "", "EMP_NAME": "", "OccupationCodes": "", "DateFrom": "", "DateTo": "",
            "AmountFrom": "", "AmountTo": ""}
    base.update(params)
    while True:
        d = table_params(CCOLS, [(8, "desc")], start, page)
        d.update(base)
        j = c.post("/api/VWContributionDetail/GetContBitsDataByObject", d)
        total = j["recordsTotal"]
        out += j["data"]
        start += page
        if start >= total or not j["data"]:
            return out, total


XCOLS = [("PAYEE", "PAYEE"), ("Address", "STREET1"), ("CAND_NAME", "CAND_NAME"), ("EXPENSE_DESC", "EXPENSE_DESC"), ("PAYEE_TYPE", "PAYEE_TYPE"), ("CHECK_NUM", "CHECK_NUM"),
         ("CK_DATE", "CK_DATE"), ("CK_AMT", "CK_AMT"), ("ENTITY_S", "ENTITY_S")]


def expenses(c, entity_s, page=500):
    """All expenditure rows reported by one committee; returns (rows, recordsTotal)."""
    out, start, total = [], 0, 0
    base = {"ENTITY_S": entity_s, "PayeeLastName": "", "PayeeFirstName": "", "PayeeMI": "", "PayeeSuffix": "", "PayeeNonIndName": "", "Street": "", "City": "", "State": "",
            "ZIP": "", "ExpenseDesc": "", "CheckNo": "", "DateFrom": "", "DateTo": "", "AmountFrom": "", "AmountTo": ""}
    while True:
        d = table_params(XCOLS, [(6, "desc")], start, page)
        d.update(base)
        j = c.post("/api/VWExpenseDetail/GetBitsDataByObject", d)
        total = j["recordsTotal"]
        out += j["data"]
        start += page
        if start >= total or not j["data"]:
            return out, total


EXP_COLS = ["committee_entity_s", "committee", "election_year", "payee", "payee_type", "description", "check_num", "date", "amount", "payee_city", "payee_state"]


def xrow_of(x):
    return {"committee_entity_s": x.get("ENTITY_S"), "committee": x.get("CAND_NAME"), "election_year": x.get("ELECTIONYEAR"), "payee": x.get("PAYEE"),
            "payee_type": x.get("PAYEE_TYPE"), "description": x.get("EXPENSE_DESC"), "check_num": x.get("CHECK_NUM"), "date": (x.get("CK_DATE") or "")[:10],
            "amount": x.get("CK_AMT"), "payee_city": x.get("CITY"), "payee_state": x.get("STATE")}


REC_COLS = ["entity_s", "name", "location", "office", "party", "election_type", "election_year", "entity_type", "kind"]
CON_COLS = ["recipient_entity_s", "recipient", "recipient_location", "recipient_office", "election_year", "contributor", "contributor_type", "contribution_type",
            "date", "amount", "city", "state", "employer", "occupation", "contrib_id"]


def row_of(x):
    return {"recipient_entity_s": x.get("ENTITY_S"), "recipient": x.get("CAND_NAME"), "recipient_location": x.get("LOCATION"), "recipient_office": x.get("OFFICE"),
            "election_year": x.get("ELECTIONYEAR"), "contributor": x.get("CONTRIBUTOR"), "contributor_type": x.get("ContributorType"),
            "contribution_type": x.get("ContributionType"), "date": (x.get("CONT_DATE") or "")[:10], "amount": x.get("CONT_AMT"),
            "city": x.get("CITY"), "state": x.get("STATE"), "employer": x.get("EMP_NAME"), "occupation": x.get("OccupationName"), "contrib_id": x.get("CONTRIB_S")}


def year_of(e):
    try:
        return int(e.get("ELECTIONYEAR") or 0)
    except (TypeError, ValueError):
        return 0


def cmd_recipients(a):
    c = Client(a.work)
    rows = []
    for kind, extra in (("candidate or joint committee", {"NONPACOnly": "true", "LocationCodes": NUTLEY}), ("party committee or PAC", {"PACOnly": "true", "LocationCodes": NUTLEY})):
        for e in entities(c, extra):
            if year_of(e) >= a.from_year:
                rows.append({"entity_s": e["ENTITY_S"], "name": e["ENTITYNAME"], "location": e.get("LOCATION"), "office": e.get("OFFICE"), "party": e.get("PARTY"),
                             "election_type": e.get("ELECTIONTYPE"), "election_year": e.get("ELECTIONYEAR"), "entity_type": e.get("ENTITY_TYPE", ""), "kind": kind})
    rows.sort(key=lambda r: (r["kind"], -(int(r["election_year"]) if str(r["election_year"]).isdigit() else 0), r["name"]))
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=REC_COLS); w.writeheader(); w.writerows(rows)
    print(len(rows), "recipient entities;", c.calls, "requests")


def cmd_received(a):
    c = Client(a.work)
    recips = list(csv.DictReader(open(a.recipients, encoding="utf-8")))
    out, summary = [], []
    for r in recips:
        rows, total = contributions(c, {"ENTITY_S": r["entity_s"]})
        out += [row_of(x) for x in rows]
        summary.append((r["name"], r["election_year"], total))
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=CON_COLS); w.writeheader(); w.writerows(out)
    print(len(out), "contribution rows from", len(recips), "recipient entities;", c.calls, "requests")


def cmd_expenses(a):
    c = Client(a.work)
    recips = list(csv.DictReader(open(a.recipients, encoding="utf-8")))
    out = []
    for r in recips:
        rows, total = expenses(c, r["entity_s"])
        out += [xrow_of(x) for x in rows]
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=EXP_COLS); w.writeheader(); w.writerows(out)
    print(len(out), "expenditure rows from", len(recips), "recipient entities;", c.calls, "requests")


def cmd_search(a):
    c = Client(a.work)
    names = list(csv.DictReader(open(a.names, encoding="utf-8")))
    out = []
    for n in names:
        p = {"State": n.get("state", "NJ") or "NJ", "DateFrom": a.date_from}
        if n["kind"] == "business":
            p["ContributorNonIndName"] = n["query"]
        else:
            p["ContributorLastName"], p["ContributorFirstName"] = n["last"], n["first"]
        rows, total = contributions(c, p, page=200)
        for x in rows:
            r = row_of(x); r["search_id"] = n["search_id"]; r["search_query"] = n["query"] or f'{n["last"]}, {n["first"]}'; r["records_total"] = total
            out.append(r)
        print(f'{n["search_id"]:6} {n["query"] or n["last"]:30} {total:5} rows', flush=True)
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["search_id", "search_query", "records_total"] + CON_COLS); w.writeheader(); w.writerows(out)
    print(len(out), "rows;", c.calls, "requests")


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("recipients"); p.add_argument("--work", required=True); p.add_argument("--out", default="research/elec-recipients.csv"); p.add_argument("--from-year", type=int, default=2016)
    p = sub.add_parser("received"); p.add_argument("--work", required=True); p.add_argument("--recipients", default="research/elec-recipients.csv"); p.add_argument("--out", default="research/elec-contributions-nutley.csv")
    p = sub.add_parser("expenses"); p.add_argument("--work", required=True); p.add_argument("--recipients", default="research/elec-recipients.csv"); p.add_argument("--out", default="research/elec-expenses-nutley.csv")
    p = sub.add_parser("search"); p.add_argument("--work", required=True); p.add_argument("--names", default="research/elec-search-names.csv"); p.add_argument("--out", default="research/elec-name-matches.csv")
    p.add_argument("--from", dest="date_from", default="01/01/2019")
    a = ap.parse_args()
    {"recipients": cmd_recipients, "received": cmd_received, "expenses": cmd_expenses, "search": cmd_search}[a.cmd](a)


if __name__ == "__main__":
    main()
