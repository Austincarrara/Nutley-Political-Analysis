"""Build the data bundle behind the draft site from the research tables.

usage: python3 -I scripts/build_graph.py [--out site/data/site-data.json] [--report build/report.md]

Reads research/*.csv and the curated data/cases.json, data/cards.json and data/network.json. Writes one JSON bundle (summary
numbers, the money split, the five committees, the featured cases with their gifts, awards and payments, the 19 cards with
their verified quotations, and the tie network) and a short report of counts and checks. Every number on the page comes from
the tables; the curated files hold wording and the choice of rows only. Exits 1 if a check fails.

Also reads research/resident-facts.csv (the tax bill and rules, from the Township's 2026 budget documents and State texts), research/family-ties.csv with
data/family.json (documented family ties), data/plain.json (start-here panel, glossary, what-you-can-do), data/one_nutley.json, and, for the department cards and the
records scorecard, data/departments.json, data/records.json, data/government-web.json, research/area-review-facts.csv, research/area-coverage.csv and
research/minutes-posting.csv (every part of the government web must land in a card). The household figures are cross-checked here: the four
parts of the average bill add to the total, the eleven municipal-tax lines add to the municipal tax, and assessed value x rate reproduces the total.

Checks: every evidence ID a card cites resolves to a verified row; every card's text avoids the words the page does not use
about named parties; the case payments add up to the vendor ledger; the gifts-before/inside counts recomputed here agree with
research/elec-award-windows.csv; the money split adds up to the ledger total.
"""
import argparse, collections, csv, datetime as dt, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from elec_crossmatch import parse_term, nkey  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANNED = re.compile(r"\b(corrupt\w*|brib\w*|kickback\w*|illegal\w*|violat\w*|scheme\w*|cover-?up)\b", re.I)
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
SEATS = [("Kelly", "Public Affairs & Health", "Mayor"), ("Evans", "Revenue & Finance", "Deputy Mayor"), ("Petracco", "Public Safety", ""),
         ("Scarpelli", "Public Works", ""), ("Tucci", "Parks & Public Property", "")]
SECTIONS = [("dept_public_affairs_health", "Public Affairs & Health"), ("dept_revenue_finance", "Revenue & Finance"), ("dept_public_safety", "Public Safety"),
            ("dept_public_works", "Public Works"), ("dept_parks_public_property", "Parks & Public Property"), ("dept_water_utility", "Water Utility")]
problems = []


def path(*p):
    return os.path.join(ROOT, *p)


def rows(name):
    return list(csv.DictReader(open(path("research", name), encoding="utf-8", newline="")))


def num(x, default=0.0):
    try:
        return float(x)
    except (TypeError, ValueError):
        return default


def day(s):
    try:
        return dt.date.fromisoformat((s or "")[:10])
    except ValueError:
        return None


def usd(x, cents=False):
    return ("${:,.2f}" if cents else "${:,.0f}").format(x)


ALIASES = {"777NUTLEY": "777 Nutley, LLC", "INGLESINO WEBSTER WYCISKALA": "Inglesino Taylor (billed as Inglesino Webster Wyciskala)",
           "F BASSO JR RUBBISH REMOVAL": "F. Basso Jr. Rubbish Removal", "D L S CONTRACTING": "D.L.S. Contracting", "CIFELLI & SON GENERAL CONTRACT": "Cifelli & Son General Contracting"}


def nice(name):
    """Readable form of an upper-case bill-list payee name."""
    if name in ALIASES:
        return ALIASES[name]
    keep = {"LLC", "INC", "PC", "NJ", "DLS", "II", "III", "JR", "SR", "PMC", "FAR", "DMR", "USA", "HVAC", "AT", "P", "S", "E", "G", "N", "F", "A", "L", "C", "V"}
    out = []
    for w in re.split(r"(\s+)", name.strip()):
        if not w.strip():
            out.append(w); continue
        u = w.upper()
        if u in keep or "&" in u or any(c.isdigit() for c in u):
            out.append(u if len(u) <= 3 or any(c.isdigit() for c in u) else u.title())
        else:
            out.append(u.title())
    s = "".join(out)
    return re.sub(r"\bOf\b", "of", re.sub(r"\bAnd\b", "and", s))


def check(cond, msg):
    if not cond:
        problems.append(msg)
    return cond


# ---------------------------------------------------------------- evidence
class EvidenceIndex(dict):
    """Evidence by ID. Two tables may not use the same ID: a later table would silently replace the earlier row."""
    def __setitem__(self, k, v):
        if k in self and self[k]["table"] != v["table"]:
            check(False, f"evidence ID {k} is used in both {self[k]['table']} and {v['table']}")
        super().__setitem__(k, v)


def load_evidence():
    ev = EvidenceIndex()
    for r in rows("key-statements.csv"):
        ev[r["statement_id"]] = dict(id=r["statement_id"], table="key-statements.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date=r["meeting_date"],
                                     who=r["speaker"], note=r["why_it_matters"], page=r["page"])
    for r in rows("money-flows.csv"):
        ev[r["flow_id"]] = dict(id=r["flow_id"], table="money-flows.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date=r["period"],
                                who=(r["payer"] + " to " + r["payee"]).strip(), note=r["note"], page="", what=r["mechanism"], amount=r["amount"])
    for r in rows("vote-log.csv"):
        ev[r["vote_id"]] = dict(id=r["vote_id"], table="vote-log.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date=r["meeting_date"],
                                who=r["commissioner"], note=r["note"], page=r["page"], what=r["item"], vote=r["recorded_vote"])
    for r in rows("vendor-owners.csv"):
        ev[r["owner_id"]] = dict(id=r["owner_id"], table="vendor-owners.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date="",
                                 who=r["person"] or r["entity"], note=r["note"], page="", what=r["role"])
    for r in rows("dual-roles.csv"):
        urls = [u.strip() for u in r["source_urls"].split(" | ") if u.strip()]
        quotes = [q.strip() for q in r["key_quotes"].split(" | ") if q.strip()]
        ev[r["id"]] = dict(id=r["id"], table="dual-roles.csv", quote=" … ".join(quotes), url=urls[0] if urls else "", urls=urls, grade=r["grade"], date="",
                           who=r["person"], note=r["assessment_and_open_question"], page="", what=r["role_a"] + " / " + r["role_b"])
    for r in rows("salary-ordinances.csv"):
        i = "SO" + r["ordinance_id"]
        ev[i] = dict(id=i, table="salary-ordinances.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date=r["adopted"], who="Ordinance " + r["ordinance_id"],
                     note=f"Adopted {r['adopted']}; effective {r['effective_from']}" + (f" through {r['effective_through']}" if r["effective_through"] else "") +
                          f"; {r['months_after_effective_date']} months after the effective date.", page="")
    for r in rows("family-ties.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="family-ties.csv", quote=r["quote"].replace(" ... ", " … "), url=r["source_url"], grade=r["grade"], date="",
                                who=" · ".join(x for x in (r["official"], r["relative"]) if x), note=r["note"], page="", what=r["claim"])
    for r in rows("resident-facts.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="resident-facts.csv", quote=r["quote"].replace(" ... ", " … "), url=r["source_url"], grade=r["grade"], date="",
                                who=r["topic"], note=r["note"], page="", what=r["fact"])
    for r in rows("family-file-claims.csv"):
        # the claim file grades the claim; a claim nothing supports is graded X, but the passage it quotes is an official page, so it is shown as A
        g = r["grade"] if r["grade"] and r["grade"] in "ABCD" else ("A" if r["quote"] else "")
        if g:
            ev[r["claim_id"]] = dict(id=r["claim_id"], table="family-file-claims.csv", quote=r["quote"].replace(" ... ", " … "), url=r["source_url"], grade=g, date="",
                                     who=r["subject"], note=r["records_show"], page="", what="The chart says: " + r["file_says"])
    for r in rows("one-nutley-facts.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="one-nutley-facts.csv", quote=r["quote"].replace(" ... ", " … "), url=r["source_url"], grade=r["grade"], date="",
                                who=r["topic"], note=r["note"], page="", what=r["fact"])
    for r in rows("case-777-timeline.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="case-777-timeline.csv", quote=r["quote"].replace(" ... ", " … "), url=r["source_url"], grade=r["grade"], date="",
                                who=r["topic"], note=r["note"], page="", what=r["fact"])
    for r in rows("case-on3-timeline.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="case-on3-timeline.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date="",
                                who=r["topic"], note=r["note"], page="", what=r["fact"])
    for r in rows("tactics-facts.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="tactics-facts.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date="",
                                who=r["topic"], note=r["note"], page="", what=r["fact"])
    for r in rows("resident-concerns.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="resident-concerns.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date="",
                                who=r["topic"], note=r["note"], page="", what=r["fact"])
    for r in rows("area-review-facts.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="area-review-facts.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date="",
                                who=r["topic"], note=r["note"], page="", what=r["fact"])
    for r in rows("budget-facts.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="budget-facts.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date="",
                                who=r["topic"], note=r["note"], page="", what=r["fact"])
    for r in rows("meeting-2026-12-01.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="meeting-2026-12-01.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date="",
                                who=r["topic"], note=r["note"], page="", what=r["fact"])
    for r in rows("boe-facts.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="boe-facts.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date="",
                                who="Board of Education: " + r["topic"], note=r["note"], page="", what=r["fact"])
    for r in rows("tie-replication.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="tie-replication.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date="",
                                who=r["method"], note=r["note"], page="", what=r["fact"])
    for r in rows("data-center-actions.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="data-center-actions.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date="",
                                who=r["topic"], note=r["note"], page="", what=r["fact"])
    for r in rows("data-center-facts.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="data-center-facts.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date="",
                                who=r["topic"], note=r["note"], page="", what=r["fact"])
    for r in rows("oversight-facts.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="oversight-facts.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date="",
                                who=r["topic"], note=r["note"], page="", what=r["fact"])
    for r in rows("owner-ties.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="owner-ties.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date="",
                                who="Owner ties: " + r["topic"], note=r["note"], page="", what=r["fact"])
    for r in rows("kingsland-property.csv"):
        ev[r["fact_id"]] = dict(id=r["fact_id"], table="kingsland-property.csv", quote=r["quote"], url=r["source_url"], grade=r["grade"], date="",
                                who="Kingsland Street site: " + r["topic"], note=r["note"], page="", what=r["fact"])
    # the government web: GW-<node> is the document that places a part of the government, GB-<node> its 2026 budget line
    for n in json.load(open(path("data", "government-web.json"), encoding="utf-8"))["nodes"]:
        if n.get("evidence"):
            e = n["evidence"][0]
            ev["GW-" + n["id"]] = dict(id="GW-" + n["id"], table="government-web.json", quote=e["quote"], url=e["url"], grade=n.get("grade") or "A", date=e.get("date", ""),
                                       who=n["name"], note=" ".join(x for x in (e.get("doc", ""), n.get("appointed_by", "")) if x), page="", what=n.get("function", ""))
        if n.get("budget"):
            b = n["budget"]
            ev["GB-" + n["id"]] = dict(id="GB-" + n["id"], table="government-web.json", quote=b["quote"], url=b["url"], grade="A", date="2026",
                                       who=n["name"], note=f"{b.get('doc', '2026 adopted budget')}: {b.get('where', '')}", page="", what="2026 budget line: " + b["label"])
    return ev


def cut(quote, until):
    """The part of a quotation up to and including `until` (the full quotation if `until` is empty or absent)."""
    if until and until in quote:
        return quote[:quote.index(until) + len(until)]
    return quote


# ---------------------------------------------------------------- money
def money_bundle():
    L = rows("vendor-ledger.csv")
    total = sum(num(r["total"]) for r in L)
    school_county = sum(num(r["total"]) for r in L if r["pass_through"] in ("school tax levy", "county tax levy"))
    pt_all = sum(num(r["total"]) for r in L if r["payee_kind"] == "pass-through")
    rest = sum(num(r["total"]) for r in L if r["payee_kind"] != "pass-through")
    check(abs(total - (pt_all + rest)) < 1, "money split does not add to the ledger total")
    split = [dict(id="taxes", label="School and county taxes", amount=school_county, per100=round(100 * school_county / total)),
             dict(id="other", label="Other pass-through: benefits, pensions, debt, utilities, insurance", amount=pt_all - school_county, per100=round(100 * (pt_all - school_county) / total)),
             dict(id="suppliers", label="Suppliers and individuals", amount=rest, per100=round(100 * rest / total))]
    check(sum(s["per100"] for s in split) == 100, "per-$100 figures do not add to 100")
    sections = []
    for col, label in SECTIONS:
        sections.append(dict(label=label, amount=sum(num(r[col]) for r in L if r["payee_kind"] != "pass-through")))
    check(abs(sum(s["amount"] for s in sections) - rest) < 1, "section totals do not add to the supplier-and-individual total")
    # top suppliers and how they were chosen
    S = {r["payee"]: r for r in rows("vendor-summary.csv")}
    label_map = {"competitive bid": "Competitive bid", "fair and open": "Fair and open", "no-bid": "No-bid", "cooperative/state": "Cooperative or State contract",
                 "process not stated": "Process not stated", "sole source": "Sole source", "emergency": "Emergency", "quotes": "Quotations", "shared": "Shared service"}
    sup = sorted([r for r in L if r["payee_kind"] == "supplier or service provider"], key=lambda r: -num(r["total"]))
    top = []
    for r in sup[:20]:
        s = S.get(r["payee"], {})
        mix = []
        for part in (s.get("award_mix_new_awards") or "").split(";"):
            m = re.match(r"\s*(.+?)\s+(\d+)\s*$", part)
            if m:
                mix.append([label_map.get(m.group(1), m.group(1).capitalize()), int(m.group(2))])
        items = int(num(s.get("award_items_unique", r.get("award_items", 0))))
        focus = None
        if r["payee"] == "777NUTLEY":
            how = [["Property purchase by ordinance and resolutions", 0]]
            focus = dict(note="The company that sold the Township 777 Bloomfield Avenue. Gerard Tucci owns a quarter of it, and Commissioner Tucci has said a brother is one of its investors.",
                         refs=["TL10", "TL11", "F014"])
        elif mix:
            how = mix
        elif items == 0:
            how = [["No award item found", 0]]
        else:
            how = [["Only extensions or change orders", 0]]
        top.append(dict(name=nice(r["payee"]), total=num(r["total"]), first=r["first"], last=r["last"], section=r["top_department"], how=how, award_items=items,
                        sponsors=s.get("sponsors", ""), owner=s.get("owner_status", ""), focus=focus))
    big = [r for r in sup if num(r["total"]) >= 100000]
    with_item = [r for r in big if int(num(r["award_items"])) > 0]
    coverage = dict(suppliers_100k=len(big), dollars_100k=sum(num(r["total"]) for r in big), with_award_item=len(with_item),
                    dollars_with_award_item=sum(num(r["total"]) for r in with_item), without=len(big) - len(with_item),
                    dollars_without=sum(num(r["total"]) for r in big if r not in with_item))
    first = min(r["first"] for r in L if r["first"]); last = max(r["last"] for r in L if r["last"])
    top_title = ("The largest supplier paid since 2021 is the company that sold the Township 777 Bloomfield Avenue" if sup[0]["payee"] == "777NUTLEY"
                 else "The 20 largest suppliers")
    return dict(total=total, first=first, last=last, split=split, sections=sections, suppliers=top, coverage=coverage, top_title=top_title,
                payees=len(L), suppliers_n=len(sup), individuals_n=sum(1 for r in L if r["payee_kind"] == "individual payee"))


# ---------------------------------------------------------------- committees
def committees_bundle():
    D = rows("elec-donor-summary.csv")
    X = rows("elec-expense-summary.csv")
    in_map = {"individual": "Individuals", "business entity": "Businesses", "trade, professional or regulated-industry PAC": "PACs and unions", "other PAC": "PACs and unions",
              "union or union PAC": "PACs and unions", "party committee": "Party and other candidates’ funds", "other candidate's committee or fund": "Party and other candidates’ funds",
              "the candidate (same name as recipient)": "The candidate’s own money", "lump sum of small gifts": "Lump sums, type not stated", "type not stated": "Lump sums, type not stated"}
    in_order = ["Individuals", "Businesses", "PACs and unions", "Party and other candidates’ funds", "The candidate’s own money", "Lump sums, type not stated"]
    out_map = {"printing, mail and postage": "Printing, mail, postage", "media and advertising": "Media and ads", "fundraising events (food, hall, entertainment)": "Fundraising events",
               "charitable gifts, sponsorships and event tickets": "Gifts, sponsorships, tickets", "transfers, loan repayments and reimbursements to the candidate": "Transfers and repayments to the candidate"}
    out_order = ["Printing, mail, postage", "Media and ads", "Fundraising events", "Gifts, sponsorships, tickets", "Transfers and repayments to the candidate", "Other"]
    res = []
    for surname, dept, tag in SEATS:
        g = f"sitting commissioner: {surname}"
        cls = collections.OrderedDict((k, 0.0) for k in in_order); n = 0; donors = 0
        for r in D:
            if r["recipient_group"] == g:
                cls[in_map[r["donor_class"]]] += num(r["dollars"]); n += int(num(r["rows"])); donors += int(num(r["distinct_donors"]))
        out = collections.OrderedDict((k, 0.0) for k in out_order); m = 0
        for r in X:
            if r["committee_group"] == g:
                out[out_map.get(r["category"], "Other")] += num(r["dollars"]); m += int(num(r["rows"]))
        res.append(dict(surname=surname, dept=dept, tag=tag, gifts=n, money_in=sum(cls.values()), classes=cls, payments=m, money_out=sum(out.values()), uses=out))
    fives = {f"sitting commissioner: {x[0]}" for x in SEATS}
    pool = sum(num(r["dollars"]) for r in D if r["recipient_group"] in fives and r["donor_class"] not in ("the candidate (same name as recipient)", "lump sum of small gifts"))
    shares = {k: sum(num(r["dollars"]) for r in D if r["recipient_group"] in fives and in_map[r["donor_class"]] == k) for k in in_order}
    return dict(in_order=in_order, out_order=out_order, committees=res, gifts=sum(c["gifts"] for c in res), money_in=sum(c["money_in"] for c in res),
                payments=sum(c["payments"] for c in res), money_out=sum(c["money_out"] for c in res), pool=pool, class_totals=shares)


# ---------------------------------------------------------------- cases
def case_bundle(ev):
    spec = json.load(open(path("data", "cases.json"), encoding="utf-8"))
    dom0, dom1 = day(spec["domain"]["start"]), day(spec["domain"]["end"])
    thr = spec["threshold"]
    V = rows("elec-vendor-contributions.csv")
    W = rows("elec-award-windows.csv")
    A = {r["action_id"]: r for r in rows("actions.csv")}
    Lg = {r["payee"]: r for r in rows("vendor-ledger.csv")}
    SW = rows("elec-name-matches.csv")
    pay = collections.defaultdict(list)
    for p in rows("payments.csv"):
        pay[nkey(p["vendor"])].append((day(p["meeting_date"]), num(p["amount"])))
    cases = []
    for c in spec["cases"]:
        keys = [k.upper() for k in c["gift_keys"]]
        gifts, seen = [], set()
        for r in V:
            if any(k in r["township_name_matched"].upper() for k in keys) and r["contrib_id"] not in seen:
                seen.add(r["contrib_id"])
                gifts.append(dict(id=r["contrib_id"], date=r["date"], amount=num(r["amount"]), to=r["recipient_group"].split(": ")[-1], donor=r["donor_as_filed"], donor_type=r["donor_type"],
                                  employer=r["donor_employer"], basis=r["match_basis"], strength=r["match_strength"], link=r["record_link"], text=r["record_text"]))
        gifts.sort(key=lambda g: g["date"])
        awards = []
        for r in W:
            if any(k in r["awardee_names"].upper() for k in [x.upper() for x in c["award_keys"]]):
                vote = day(r["meeting_date"])
                start, end = parse_term(r["term_wording"])
                if not start and re.search(r"twelve \(12\) months", r["term_wording"], re.I):
                    start, end = vote, vote + dt.timedelta(days=365)
                amt = num(r["stated_amount"], None) if r["stated_amount"] else None
                act = A.get("R-" + r["number"], {})
                before = [g for g in gifts if vote - dt.timedelta(days=365) <= day(g["date"]) < vote]
                inside = [g for g in gifts if start and end and start <= day(g["date"]) <= end]
                # the table's own counts must agree with the recomputation
                check(len(before) == int(num(r["gifts_in_12_months_before"])), f"case {c['id']} R-{r['number']}: gifts before differ ({len(before)} vs {r['gifts_in_12_months_before']})")
                check(len(inside) == int(num(r["gifts_inside_stated_term"])) or not (start and end), f"case {c['id']} R-{r['number']}: gifts inside term differ ({len(inside)} vs {r['gifts_inside_stated_term']})")
                ref = c["recital_refs"].get(r["number"], "")
                awards.append(dict(id="R-" + r["number"], res=r["number"], vote=r["meeting_date"], start=start.isoformat() if start else "", end=end.isoformat() if end else "",
                                   amount=amt, sponsor=r["sponsor"], dept=r["department"], process=r["process_as_labelled"], over=(amt or 0) > thr,
                                   title=shown_title(act.get("title", "")), doc=act.get("document_url", "") or r["document_url"], agenda=act.get("agenda_url", "") or r["agenda_url"],
                                   gifts_before=[g["id"] for g in before], gifts_inside=[g["id"] for g in inside], recital=ref))
        awards.sort(key=lambda a: a["vote"])
        # payments by month; must add up to the ledger
        lp = Lg[c["ledger_payee"]]
        mp = collections.Counter()
        pkeys = {nkey(c["ledger_payee"])} | {nkey(v) for v in re.split(r"\s*[;|]\s*", lp["variants"]) if v.strip()}
        for k in pkeys:
            for d, a in pay[k]:
                if d:
                    mp[d.strftime("%Y-%m")] += a
        check(abs(sum(mp.values()) - num(lp["total"])) < 1, f"case {c['id']}: monthly payments {sum(mp.values()):.2f} differ from ledger {lp['total']}")
        # statewide giving context
        sw = None
        if c["statewide_key"]:
            rr = [r for r in SW if r["matched_to"] == c["statewide_key"]]
            tot = sum(num(r["amount"]) for r in rr)
            nut = [r for r in rr if r["recipient_scope"] == "Nutley committee"]
            sw = dict(gifts=len(rr), dollars=tot, since=min(r["date"] for r in rr)[:4], nutley_gifts=len(nut), nutley_dollars=sum(num(r["amount"]) for r in nut))
        window = [g for g in gifts if day(g["date"]) >= dom0]
        earlier = [g for g in gifts if day(g["date"]) < dom0]
        e_note = ""
        if earlier:
            parts = collections.OrderedDict()
            for g in earlier:
                parts.setdefault((g["date"][:4], g["to"]), 0.0)
                parts[(g["date"][:4], g["to"])] += g["amount"]
            e_note = "Before 2021 (ELEC): " + "; ".join(f"{usd(v)} to Commissioner {k[1]} in {k[0]}" for k, v in parts.items()) + "."
        cases.append(dict(id=c["id"], card=c["card"], title=c["title"], role=c["role"], sponsors=c["sponsors"], gifts=window, awards=awards, earlier_note=e_note,
                          payments=[dict(m=k, a=round(v, 2)) for k, v in sorted(mp.items())], paid_total=num(lp["total"]), paid_first=lp["first"], paid_last=lp["last"],
                          gifts_total=sum(g["amount"] for g in window), statewide=sw, domain=[dom0.isoformat(), dom1.isoformat()], threshold=thr))
    return cases


def case_numbers(c):
    sw = c["statewide"]
    d = dict(gifts_total=usd(c["gifts_total"]), paid_total=usd(c["paid_total"]), statewide_dollars="", statewide_gifts="", nutley_share="")
    if sw:
        d.update(statewide_dollars=usd(sw["dollars"]), statewide_gifts=str(sw["gifts"]), nutley_share="{:.1f}%".format(100 * sw["nutley_dollars"] / sw["dollars"]))
    return d


# ---------------------------------------------------------------- cards
def cards_bundle(ev, cases):
    spec = json.load(open(path("data", "cards.json"), encoding="utf-8"))
    byid = {c["id"]: c for c in cases}
    used = set()
    cards = []

    def resolve(ref):
        if not check(ref in ev, f"evidence ID {ref} not found"):
            return None
        used.add(ref)
        return ev[ref]

    for c in spec["cards"]:
        nums = case_numbers(byid[c["case"]]) if c.get("case") else {}
        out = {k: v for k, v in c.items() if k not in ("left", "right")}
        for k in ("headline", "scale", "also", "shows"):
            if k in out:
                try:
                    out[k] = out[k].format_map(collections.defaultdict(str, nums))
                except (KeyError, ValueError) as e:
                    check(False, f"card {c['id']} field {k}: {e}")
        out["refs"] = [r for r in c.get("refs", []) if resolve(r)]
        for side in ("left", "right"):
            if side not in c:
                continue
            s = dict(c[side])
            if "refs" in s:
                s["quotes"] = []
                for ref in s["refs"]:
                    e = resolve(ref)
                    if e:
                        s["quotes"].append(dict(id=ref, text=cut(e["quote"], s.get("until", "")), what=e.get("what", ""), grade=e["grade"], url=e["url"], date=e["date"]))
            if "votes" in s:
                s["lines"] = []
                for ref in s["votes"]:
                    e = resolve(ref)
                    if e:
                        s["lines"].append(dict(id=ref, date=e["date"], what=e["what"], vote=e["vote"], who=e["who"], grade=e["grade"], url=e["url"], text=e["quote"]))
            if s.get("gifts") and c.get("case"):
                s["gift_ids"] = [g["id"] for g in byid[c["case"]]["gifts"]]
            out[side] = s
        cards.append(out)
        # banned words in the page's own wording (not in quotations)
        for k in ("headline", "scale", "also", "shows", "settle", "ask"):
            check(not BANNED.search(out.get(k, "") or ""), f"card {c['id']} field {k} uses a word the page does not use about named parties")
        for r in out.get("reconcile", []):
            check(not BANNED.search(r), f"card {c['id']} reconcile uses a banned word")
    for n in spec["nothing_found"]:
        check(not BANNED.search(n["text"]), "nothing_found text uses a banned word")
    evidence = {i: ev[i] for i in sorted(used)}
    return dict(kinds=spec["kinds"], base_rate=spec["base_rate"], cards=cards, nothing_found=spec["nothing_found"]), evidence


# ---------------------------------------------------------------- summary tiles
def summary_bundle(money, comm, cases):
    P = [r for r in rows("procurement-summary.csv") if r["year"] == "2021-2026"]
    d = {}
    for r in P:
        d[r["process"]] = d.get(r["process"], 0) + int(num(r["items"]))
    total_items = sum(d.values())
    nobid = sum(v for k, v in d.items() if k.lower().startswith("no-bid"))
    check(total_items == 228, f"procurement summary has {total_items} items, expected 228")
    W = rows("elec-award-windows.csv")
    nine = [r for r in W if r["over_17500"] == "yes" and (int(num(r["gifts_in_12_months_before"])) > 0 or int(num(r["gifts_inside_stated_term"])) > 0)]
    firms = {re.sub(r"\W+", " ", r["awardee_names"].split("|")[0]).strip().upper()[:12] for r in nine}
    M = rows("vendor-mentions.csv")
    unnamed = [r for r in M if all(int(num(r[c])) == 0 for c in ("docs_resolution", "docs_agenda", "docs_minutes", "docs_ordinance"))]
    SO = rows("salary-ordinances.csv")
    late = [r for r in SO if int(num(r["months_after_effective_date"])) >= 6]
    ind = comm["class_totals"]["Individuals"]; bus = comm["class_totals"]["Businesses"]; pool = comm["pool"]
    check(abs(pool - 353659) < 2, f"pool of named-donor money is {pool:.0f}, expected about 353,659")
    tiles = [
        dict(id="paid", value="$%.1fM" % (money["total"] / 1e6), label="paid out in the bill lists, January 2021 to October 2026",
             sub="%d of every $100 passes through to school and county taxes, benefits, pensions and debt; $%d went to suppliers and individuals." % (money["split"][0]["per100"] + money["split"][1]["per100"], money["split"][2]["per100"]),
             grades=[["A", "Bill lists"], ["C", "My grouping"]], to="money"),
        dict(id="nobid", value="%d%%" % round(100 * nobid / total_items), label="of new awards were made without bidding", sub="%d of %d agenda items since 2021. State law permits this for professional services." % (nobid, total_items),
             grades=[["A", "Resolution text"], ["C", "My classification"]], to="cards"),
        dict(id="gifts", value=usd(comm["money_in"]), label="in itemized gifts to the five commissioners’ committees", sub="%d gifts. Of the money from named donors, individuals gave %d%% and businesses %d%%." % (comm["gifts"], round(100 * ind / pool), round(100 * bus / pool)),
             grades=[["A", "ELEC filings"]], to="committees"),
        dict(id="nine", value=str(len(nine)), label="no-bid awards over $17,500 have a same-name gift in the prior year or term",
             sub="%d of the %d no-bid awards since 2021 are in this group, all to four firms. Each resolution recites that the firm made no reportable gift." % (len(nine), len(W)),
             grades=[["A", "Both records"], ["C", "Same entity"]], to="names"),
        dict(id="unnamed", value=str(len(unnamed)), label="suppliers paid $150,000 or more are named in no Board document", sub="$%.2f million together. Many are probably cooperative-contract purchases." % (sum(num(r["paid_total"]) for r in unnamed) / 1e6),
             grades=[["A", "The gap"], ["C", "The reason"]], to="cards"),
        dict(id="salary", value="%d of %d" % (len(late), len(SO)), label="salary ordinances were adopted six or more months after they took effect", sub="The 2026 ordinance gives ranges, not pay.", grades=[["A", "Ordinances"]], to="cards"),
    ]
    facts = dict(nine=len(nine), nine_firms=len(firms), unnamed=len(unnamed), unnamed_dollars=sum(num(r["paid_total"]) for r in unnamed), late=len(late), ordinances=len(SO),
                 nobid=nobid, items=total_items, windows=len(W))
    return tiles, facts


# ---------------------------------------------------------------- household numbers (the tax bill, from the Township's own 2026 budget documents)
MUNI_LABELS = {"Parks": "Parks, buildings and recreation", "Reserve": "Cushion for unpaid taxes (State-required)", "Admin": "Administration", "Roads": "Roads and streetlights",
               "Garbage": "Garbage and recycling", "Debt": "Debt payments", "Insurance": "Insurance (other than health)", "Health": "Health and veterans",
               "Planning": "Planning and zoning", "Capital/water": "Capital projects; town and school water use"}


def household_bundle(used):
    F = {r["fact_id"]: r for r in rows("resident-facts.csv")}

    def pair(fid):
        m = re.match(r"\s*(\d+)\s*\(up (\d+)\)", F[fid]["value"])
        check(m, f"{fid}: value {F[fid]['value']!r} is not 'amount (up change)'")
        used.add(fid)
        return (int(m.group(1)), int(m.group(2))) if m else (0, 0)

    assessed = int(F["RF01"]["value"]); used.add("RF01")
    school, muni, county, library = pair("RF04"), pair("RF02"), pair("RF05"), pair("RF03")
    total, total_chg = pair("RF06")
    parts = [dict(id="school", label="Schools", who="set by the Board of Education", amount=school[0], change=school[1], ref="RF04"),
             dict(id="muni", label="Town (the five commissioners)", who="set by the Board of Commissioners", amount=muni[0], change=muni[1], ref="RF02"),
             dict(id="county", label="Essex County", who="set by the county", amount=county[0], change=county[1], ref="RF05"),
             dict(id="library", label="Library", who="set by a State formula", amount=library[0], change=library[1], ref="RF03")]
    check(sum(p["amount"] for p in parts) == total, "the four parts of the average bill do not add to the total")
    check(sum(p["change"] for p in parts) == total_chg, "the four changes do not add to the total change")
    rate = float(F["RF07"]["value"]); used.add("RF07")
    check(abs(assessed / 100 * rate - total) < 5, f"assessed value x rate = {assessed / 100 * rate:.0f}, deck total is {total}")
    # where the average municipal tax goes
    m1 = re.match(r"([\d.]+)% / (\d+)", F["RF10"]["value"])
    lines = [dict(label="Police, fire, EMS and courts", pct=float(m1.group(1)), dollars=int(m1.group(2)), ref="RF10")]
    for lab, pc, dl in re.findall(r"([A-Za-z/]+) ([\d.]+)% (\d+)", F["RF11"]["value"]):
        check(lab in MUNI_LABELS, f"unknown municipal-tax line {lab}")
        lines.append(dict(label=MUNI_LABELS.get(lab, lab), pct=float(pc), dollars=int(dl), ref="RF11"))
    used.update(["RF10", "RF11"])
    check(sum(l["dollars"] for l in lines) == muni[0], f"municipal lines add to {sum(l['dollars'] for l in lines)}, not {muni[0]}")
    check(abs(sum(l["pct"] for l in lines) - 100) < 0.35, "municipal percentages do not add to 100")
    check(len(lines) == 11, "expected eleven municipal-tax lines")
    valuation = float(F["RF17"]["value"]); used.add("RF17")
    per_million = assessed / valuation * 1e6
    check(95 < per_million < 105, f"per-million rule of thumb is {per_million:.1f}")
    # the Township's own five-town comparison
    q = F["RF20"]["quote"]
    nums = re.findall(r"\$?[\d,]+", q.split("Home Value", 1)[1])
    nums = [int(n.replace("$", "").replace(",", "")) for n in nums]
    check(len(nums) == 20, f"peer table has {len(nums)} numbers, expected 20")
    names = ["Belleville", "Bloomfield", "Nutley", "West Orange", "Montclair"]
    aid = [int(x) for x in F["RF23"]["value"].split(";")]
    peers = [dict(name=n, bill=nums[i], income=nums[5 + i], pop=nums[10 + i], home=nums[15 + i], aid=aid[i]) for i, n in enumerate(names)]
    check(peers[2]["bill"] == 13316 and peers[2]["home"] == 493362, "Nutley row of the peer table does not match the 2025 post")
    used.update(["RF20", "RF21", "RF22", "RF23", "RF24"])
    parcels = re.match(r"(\d+); ([\d.]+)%", F["RF16"]["value"]); used.add("RF16")
    return dict(year=2026, assessed=assessed, valuation=valuation, rate=rate, parts=parts, total=total, total_change=total_chg, per_month_change=round(total_chg / 12),
                muni_lines=lines, muni_total=muni[0], per_million=round(per_million, 1), residential_parcels=int(parcels.group(1)), residential_share=float(parcels.group(2)),
                peers=peers, peer_ref="RF20", refs=dict(rate="RF07", formula="RF08", levies="RF09", deck="RF14", bid="RF30", users="RF15"))


# ---------------------------------------------------------------- family section
def weakest(grade):
    """Index of the weakest grade letter in a grade field; some tables grade a row as "A (record); C (the link)"."""
    letters = re.findall(r"\b([ABCD])\b", grade or "")
    return max("ABCD".index(g) for g in letters) if letters else 0


def checked_facts(ev, used, items, where, banned=None):
    """Statements with a stated grade and evidence IDs: every ID must resolve, no banned word, and the stated grade may not be stronger than the weakest source."""
    banned = banned or BANNED
    out = []
    for f in items:
        refs = []
        for r in f["refs"]:
            if check(r in ev, f"{where}: evidence ID {r} not found"):
                used.add(r); refs.append(r)
        check(not banned.search(f["text"]), f"{where} uses a banned word")
        check(f["grade"] in "ABCD", f"{where}: bad grade")
        lowest = max(weakest(ev[r]["grade"]) for r in refs) if refs else 0
        check("ABCD".index(f["grade"]) >= lowest, f"{where}: stated grade {f['grade']} is stronger than its weakest source")
        out.append(dict(grade=f["grade"], text=f["text"], refs=refs))
    return out


def family_bundle(ev, used):
    spec = json.load(open(path("data", "family.json"), encoding="utf-8"))
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from family_leads import scan  # noqa: E402
    _, s = scan()
    nums = dict(people=s["people"], shared=s["shared_surnames"], pairs=s["nameable_pairs"], documented=s["documented"], leads=s["leads"], one_only=s["one_nameable_only"])

    def res(refs, where):
        out = []
        for r in refs:
            if check(r in ev, f"family section {where}: evidence ID {r} not found"):
                used.add(r); out.append(r)
        return out

    blocks = []
    for b in spec["blocks"]:
        facts = [dict(grade=f["grade"], text=f["text"], refs=res(f["refs"], b["id"])) for f in b["facts"]]
        for f in facts:
            check(not BANNED.search(f["text"]), f"family block {b['id']} uses a banned word")
            check(f["grade"] in "ABCD", f"family block {b['id']}: bad grade")
            lowest = max("ABCD".index(ev[r]["grade"]) for r in f["refs"]) if f["refs"] else 0
            check("ABCD".index(f["grade"]) >= lowest, f"family block {b['id']}: stated grade {f['grade']} is stronger than its weakest source")
        blocks.append(dict(id=b["id"], title=b["title"], dept=b["dept"], teaser=b.get("teaser", ""), facts=facts, not_shown=b["not_shown"], settle=b["settle"]))
        for k in ("not_shown", "settle", "teaser"):
            check(not BANNED.search(b.get(k, "")), f"family block {b['id']} {k} uses a banned word")
    d = spec["definitions"]
    defs = dict(title=d["title"], state=dict(d["state"], refs=res(d["state"]["refs"], "definitions")), town=dict(d["town"], refs=res(d["town"]["refs"], "definitions")),
                so_what=d["so_what"], example_title=d["example_title"], example=d["example"], example_refs=res(d["example_refs"], "definitions"))
    o = spec["others"]
    others = dict(title=o["title"], text=o["text"].format_map(nums), more=o["more"].format_map(nums), checked=o["checked"], counts=nums, lead_surnames_n=len(s["lead_surnames"]))
    for t in (spec["lede"], defs["so_what"], defs["example"], others["text"], others["more"], others["checked"]):
        check(not BANNED.search(t), "family section text uses a banned word")
    # the chart check: verdict counts come from research/family-file-claims.csv, so the page and the table cannot disagree
    ch = spec["chart"]
    tally = collections.Counter(r["verdict"] for r in rows("family-file-claims.csv"))
    counts = dict(total=sum(tally.values()), holds=tally["confirmed"], part=tally["partly confirmed"], fails=tally["contradicted"] + tally["misread"] + tally["unsupported"],
                  open=tally["unverified"] + tally["lead only"] + tally["legal reading"])
    check(counts["holds"] + counts["part"] + counts["fails"] + counts["open"] == counts["total"], "chart check: the four verdict groups do not add to the total")
    m = ch["main"]
    main_refs = []
    for r in m["refs"]:
        if check(r in ev, f"chart check main: evidence ID {r} not found"):
            used.add(r); main_refs.append(r)
    chart = dict(title=ch["title"], intro=ch["intro"].format_map(counts), bar_label=ch["bar_label"].format_map(counts), counts=counts, keys=ch["keys"],
                 holds_title=ch["holds_title"], holds=checked_facts(ev, used, ch["holds"], "chart check holds"), fails_title=ch["fails_title"], fails_note=ch["fails_note"],
                 fails=checked_facts(ev, used, ch["fails"], "chart check fails"), main=dict(title=m["title"], text=m["text"], refs=main_refs))
    for t in (chart["title"], chart["intro"], m["title"], m["text"], ch["fails_note"], *[v for k in ch["keys"].values() for v in k]):
        check(not BANNED.search(t), "chart check text uses a banned word")
    return dict(lede=spec["lede"], definitions=defs, blocks=blocks, others=others, chart=chart)


# ---------------------------------------------------------------- One Nutley section
def one_nutley_bundle(ev, used):
    spec = json.load(open(path("data", "one_nutley.json"), encoding="utf-8"))
    blocks = []
    for b in spec["blocks"]:
        blocks.append(dict(id=b["id"], title=b["title"], dept=b["dept"], facts=checked_facts(ev, used, b["facts"], "One Nutley " + b["id"]), not_shown=b["not_shown"], settle=b["settle"]))
        for k in ("not_shown", "settle", "title", "dept"):
            check(not BANNED.search(b[k]), f"One Nutley {b['id']} {k} uses a banned word")
    for k in ("title", "lede", "short"):
        check(not BANNED.search(spec[k]), f"One Nutley {k} uses a banned word")
    return dict(title=spec["title"], lede=spec["lede"], short=spec["short"], blocks=blocks)


# ---------------------------------------------------------------- department by department
def resolve_refs(ev, used, refs, where):
    out = []
    for r in refs:
        if check(r in ev, f"{where}: evidence ID {r} not found"):
            used.add(r); out.append(r)
    return out


def departments_bundle(ev, used):
    """One card per department (plus the Board's professionals and the outside bodies). Every part of data/government-web.json must land in a card;
    the budget sum and the coverage counts are computed here from the web and research/area-coverage.csv."""
    spec = json.load(open(path("data", "departments.json"), encoding="utf-8"))
    nodes = json.load(open(path("data", "government-web.json"), encoding="utf-8"))["nodes"]
    cov = {r["node_id"]: r["coverage"] for r in rows("area-coverage.csv")}
    check(set(cov) == {n["id"] for n in nodes}, "departments: research/area-coverage.csv does not cover exactly the parts of the government web")
    who = [dict(to=w["to"], k=w["k"], t=w["t"], refs=resolve_refs(ev, used, w["refs"], "who decides " + w["to"])) for w in spec["who"]]
    for w in spec["who"]:
        check(not BANNED.search(w["k"] + " " + w["t"]), f"who decides {w['to']} uses a banned word")
    cards, placed = [], set()
    for c in spec["cards"]:
        mine = [n for n in nodes if n["portfolio"] == c["portfolio"]]
        placed |= {n["id"] for n in mine}
        parts = [n for n in mine if n["kind"] not in ("commissioner", "department", "governing_body", "electorate")]
        amount = sum((n.get("budget") or {}).get("amount", 0) for n in mine)
        dept = next((n for n in mine if n["kind"] == "department"), None)
        if dept and dept.get("wedge_budget"):
            check(abs(amount - dept["wedge_budget"]["amount"]) < 1, f"departments {c['id']}: budget lines add to {amount}, the web says {dept['wedge_budget']['amount']}")
        tally = collections.Counter(cov[n["id"]] for n in parts)
        for k in ("plain", "not_shown", "ask", "settle", "title", "who"):
            check(not BANNED.search(c[k]), f"departments {c['id']} {k} uses a banned word")
        cards.append(dict(id=c["id"], title=c["title"], who=c["who"], plain=c["plain"], plain_refs=resolve_refs(ev, used, c["plain_refs"], "departments " + c["id"]),
                          facts=checked_facts(ev, used, c["facts"], "departments " + c["id"]), not_shown=c["not_shown"], ask=c["ask"], settle=c["settle"],
                          budget=round(amount), lines=sum(1 for n in mine if n.get("budget")), read=tally["deep"] + tally["partial"], total=len(parts),
                          parts=sorted(({"name": n["name"], "budget": (n.get("budget") or {}).get("amount", 0), "inactive": n.get("status") == "assigned"} for n in parts),
                                       key=lambda p: (-p["budget"], p["name"]))))
    check(placed == {n["id"] for n in nodes}, "departments: some parts of the government web are in no card: " + ", ".join(sorted({n["id"] for n in nodes} - placed)))
    for t in (spec["title"], spec["lede"], spec["who_title"], spec["money_note"]):
        check(not BANNED.search(t), "departments text uses a banned word")
    return dict(title=spec["title"], lede=spec["lede"], who_title=spec["who_title"], who=who, money_note=spec["money_note"], cards=cards, parts=len(nodes))


# ---------------------------------------------------------------- what the Township posts
def records_bundle(ev, used):
    """The minutes grid comes from research/minutes-posting.csv and is checked against the AR facts that quote it."""
    spec = json.load(open(path("data", "records.json"), encoding="utf-8"))
    M = rows("minutes-posting.csv")
    held = [r for r in M if r["status"] == "held"]
    bodies = ["Board of Commissioners", "Planning Board", "Zoning Board of Adjustment", "Historic Preservation Committee", "Rent Leveling Board", "Shade Tree Committee"]
    check({r["body"] for r in M} == set(bodies), "records: unexpected body in research/minutes-posting.csv")
    years = sorted({r["meeting_date"][:4] for r in held})
    grid = []
    for b in bodies:
        cells = []
        for y in years:
            hy = [r for r in held if r["body"] == b and r["meeting_date"][:4] == y]
            cells.append(dict(year=y, held=len(hy), minutes=sum(r["minutes_posted"] == "yes" for r in hy)))
        grid.append(dict(body=b, cells=cells))
    boc = {c["year"]: c for c in grid[0]["cells"]}
    check((boc["2024"]["minutes"], boc["2024"]["held"]) == (9, 25), "records: the 2024 Commissioners' cell does not match AR01")
    boc["2024"]["focus"] = True
    takeaway = (f"In 2024, the year the 777 deal took shape, the Board of Commissioners posted minutes for {boc['2024']['minutes']} of its {boc['2024']['held']} meetings. "
                "The Planning Board, on the same website, posted nearly all of its own.")
    old = [r for r in held if r["body"] == "Board of Commissioners" and r["meeting_date"] < "2026-08-27"]
    check((sum(r["minutes_posted"] == "no" for r in old), len(old)) == (35, 141), "records: the Commissioners' totals do not match AR02")
    pb = [r for r in held if r["body"] == "Planning Board"]
    check((sum(r["minutes_posted"] == "yes" for r in pb), len(pb)) == (137, 138), "records: the Planning Board totals do not match AR03")
    # neighboring towns: posted minutes for the governing body, from research/minutes-benchmark.csv; Nutley's rows must match the grid
    bench = {}
    for r in rows("minutes-benchmark.csv"):
        t = bench.setdefault(r["town"], {})
        c = t.setdefault(r["meeting_date"][:4], [0, 0])
        c[0] += r["minutes_posted"] == "yes"; c[1] += 1
    for y, c in bench["Nutley"].items():
        check(tuple(c) == (boc[y]["minutes"], boc[y]["held"]), f"records: benchmark Nutley {y} {c} does not match the minutes grid")
    check((bench["Belleville"]["2024"], bench["Lyndhurst"]["2024"]) == ([17, 17], [14, 14]), "records: benchmark 2024 counts do not match AR35")
    LIST = {"Nutley": "https://www.nutleynj.org/meetingdashboard", "Belleville": "https://www.bellevillenj.org/Meetings", "Lyndhurst": "https://www.lyndhurstnj.org/Meetings"}
    bench_rows = [dict(town=t, y2024=bench[t]["2024"], all=[sum(c[0] for c in bench[t].values()), sum(c[1] for c in bench[t].values())], url=LIST[t])
                  for t in ("Nutley", "Belleville", "Lyndhurst")]
    check(not BANNED.search(spec["bench_title"] + spec["bench_note"]), "records benchmark text uses a banned word")
    labels = spec["status_labels"]
    out_rows = []
    for r in spec["rows"]:
        check(r["status"] in labels, f"records row {r['record']}: unknown status")
        f = checked_facts(ev, used, [dict(grade=r["grade"], text=r["text"], refs=r["refs"])], "records " + r["record"])[0]
        check(not BANNED.search(r["record"] + " " + r["where"]), f"records row {r['record']} uses a banned word")
        out_rows.append(dict(record=r["record"], where=r["where"], status=r["status"], **f))
    co = spec["callout"]
    callout = dict(title=co["title"], **checked_facts(ev, used, [dict(grade=co["grade"], text=co["text"], refs=co["refs"])], "records callout")[0])
    # outside checks: each card's short quotation must be in one of its own records
    outside = []
    for o in spec["outside"]:
        f = checked_facts(ev, used, [dict(grade=o["grade"], text=o["text"], refs=o["refs"])], "records outside " + o["who"])[0]
        check(any(squash_quotes(o["said"]) in squash_quotes(ev[r]["quote"]) for r in f["refs"]), f"records outside {o['who']}: the quotation is not in its records")
        check(not BANNED.search(o["who"] + " " + o["when"]), f"records outside {o['who']} uses a banned word")
        outside.append(dict(who=o["who"], when=o["when"], said=o["said"], links=o["links"], **f))
    cleared = checked_facts(ev, used, [spec["outside_cleared"]], "records outside cleared")[0]
    for t in (spec["title"], spec["lede"], spec["grid_title"], spec["grid_note"], co["title"], spec["rows_title"], spec["ask"], spec["outside_title"], spec["outside_lede"]):
        check(not BANNED.search(t), "records text uses a banned word")
    return dict(title=spec["title"], lede=spec["lede"], grid_title=spec["grid_title"], grid_takeaway=takeaway, grid_note=spec["grid_note"], grid_refs=resolve_refs(ev, used, spec["grid_refs"], "records grid"),
                years=years, grid=grid, checked_on=M[0]["checked_on"], callout=callout, rows_title=spec["rows_title"], labels=labels, rows=out_rows,
                ask=spec["ask"], ask_refs=resolve_refs(ev, used, spec["ask_refs"], "records ask"),
                outside_title=spec["outside_title"], outside_lede=spec["outside_lede"], outside=outside, outside_cleared=cleared,
                bench=dict(title=spec["bench_title"], note=spec["bench_note"], refs=resolve_refs(ev, used, spec["bench_refs"], "records benchmark"),
                           years=sorted(bench["Nutley"]), rows=bench_rows))


# ---------------------------------------------------------------- our view (opinion)
# The opinion section may say "corruption" in its everyday sense; it may never allege a crime.
VIEW_BANNED = re.compile(r"\b(brib\w*|kickback\w*|illegal\w*|violat\w*|scheme\w*|cover-?up|crim\w*|fraud\w*|stole|steal\w*|theft)\b", re.I)


QUOTED = re.compile(r"“[^”]*”|\"[^\"]*\"|(?<=[\s:(])'[^']*?'(?=[\s.,;)]|$)")
WE = [(re.compile(r"\bMy (arithmetic|count|reading|total|sum|inference|classification|grouping|note)\b"), r"Our \1"),
      (re.compile(r"\bmy (arithmetic|count|reading|total|sum|inference|classification|grouping)\b"), r"our \1"),
      (re.compile(r"(^|[.!?]\s+)I (found|reached|hold|could|searched|read|checked|counted|matched|used|did|have|see)\b"), r"\1We \2"),
      (re.compile(r"\bI (found|reached|hold|could|searched|read|checked|counted|matched|used|did|have|see)\b"), r"we \1"),
      (re.compile(r"\b(Count|count|Total|total|Reading|reading|Sum|sum) is mine\b"), lambda m: ("Our " if m.group(1)[0].isupper() else "our ") + m.group(1).lower()),
      (re.compile(r"\bis mine\b"), "is ours")]


# what a reader sees of a quotation. The stored quote stays exactly as the cached text reads, so it can be checked word for word;
# on the page, scanning marks are removed and the source's own typos are flagged, never silently fixed.
QUOTE_SIC = {"delated certain": "delated [sic] certain", "Changer Order": "Changer [sic] Order", "To Commission Tucci": "To Commission [sic] Tucci"}
QUOTE_SCAN = [(re.compile(r"\s*\.\s?\.\s?\.\s?\.\s*I\s*$"), "."),   # a roll-call column read into the end of a sentence
              (re.compile(r"\btoa political\b"), "to a political"), (re.compile(r"\bL LC\b"), "LLC")]
TRANSCRIPT_LINE = re.compile(r"(?<=[A-Za-z.,?!:]) \d{1,2} (?=[A-Za-z])")  # a court reporter's margin line number


TITLE_SCAN = [(re.compile(r"\$(\d{1,3}) (\d),(\d{3}\.\d\d)"), r"$\1\2,\3"), (re.compile(r"\$(\d{1,3}),(\d{2}) (\d)\.(\d\d)"), r"$\1,\2\3.\4"),
              (re.compile(r"\bAmou nt\b"), "Amount"), (re.compile(r"\bMachtem es\b"), "Machtemes"), (re.compile(r"\bDass a-Haines"), "Dassa-Haines"),
              (re.compile(r"(\w) ?- ?(Haines|fair)\b"), r"\1-\2"), (re.compile(r"(\d) ,"), r"\1,")]


# a count or a search across many documents has no single source file; the reader gets the place to repeat it
PORTAL = ["the Township's meeting files: agendas, minutes, resolutions and bill lists", "https://www.nutleynj.org/meetingdashboard"]
ELEC = ["the State's campaign-finance search (ELEC)", "https://www.njelecefilesearch.com/"]
SALES = ["the State's sale records for July 2025 to June 2026 (a zip file)", "https://www.nj.gov/treasury/taxation/lpt/statdata/YTDSR1A2026.zip"]
TAXLIST = ["the State's 2023 tax list (a zip file)", "https://www.nj.gov/treasury/taxation/pdf/lpt/modiv-2023.zip"]
CHECK_AT = {**{i: PORTAL for i in ("AR33", "AR38", "F014", "FT01j", "OC25", "RC18", "RC19", "TL13", "TX10", "TX11", "TX12", "TX13", "TX14", "TX19", "TX20", "TX21")},
            "RC13": ELEC, "FT05c": ELEC, "TL31": TAXLIST, "TL34": SALES, "TL36": SALES}


# a public copy of each cited document, saved to the Internet Archive by scripts/archive_sources.py (only with the owner's approval)
_arch = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "research", "source-archive.csv")
ARCHIVED = {r["url"]: r["archive_url"] for r in csv.DictReader(open(_arch, encoding="utf-8"))} if os.path.exists(_arch) else {}
ARCHIVED = {k: v for k, v in ARCHIVED.items() if v.startswith("https://web.archive.org/")}


def shown_paths(t):
    """A reader of the page cannot open our working files, so their paths read as plain names: 'our payments table', 'our notes'."""
    t = re.sub(r"\bresearch/([\w-]+)\.csv\b", lambda m: "the " + m.group(1).replace("-", " ") + " table", t)
    t = re.sub(r"\banalysis/[\w/-]+\.md\b", "our notes", t)
    t = re.sub(r"\bscripts/[\w-]+\.py\b", "our checking script", t)
    return t


def shown_title(t):
    """An award title as the agenda prints it, without the spaces that text extraction puts inside words and amounts."""
    for pat, rep in TITLE_SCAN:
        t = pat.sub(rep, t)
    return t


def shown_quote(e):
    q = e["quote"]
    for pat, rep in QUOTE_SCAN:
        q = pat.sub(rep, q)
    if e.get("table") == "vote-log.csv":  # only the vote transcripts: elsewhere a small number can be real ("50 feet")
        q = TRANSCRIPT_LINE.sub(" ", q)
    for a, b in QUOTE_SIC.items():
        q = q.replace(a, b)
    return q


def we_voice(t):
    """The page speaks as 'we'. Our own notes on the records are converted when the page is built; quotations are left exactly as spoken."""
    if not t:
        return t
    out, last = [], 0
    for m in QUOTED.finditer(t):
        out.append(("plain", t[last:m.start()])); out.append(("quote", m.group(0))); last = m.end()
    out.append(("plain", t[last:]))
    res = []
    for kind, seg in out:
        if kind == "plain":
            for pat, rep in WE:
                seg = pat.sub(rep, seg)
        res.append(seg)
    return "".join(res)


def squash_quotes(t):
    return " ".join(t.replace("“", '"').replace("”", '"').replace("’", "'").replace("‘", "'").split())


def view_figures():
    """The two charts in the tactic cards, computed from the research tables so every bar traces to a record."""
    tl = {r["fact_id"]: r for r in rows("case-777-timeline.csv")}
    ratio = {"2023": float(tl["TL29"]["value"]), "2024": float(tl["TL28"]["value"]), "2025": float(tl["TL26"]["value"]), "2026": float(tl["TL27"]["value"])}
    assessed = collections.Counter()
    for r in rows("state-property-records.csv"):
        if r["record"].startswith("tax list") and r["block"] == "2304" and (r["lot"] in ("17", "18.01") or (r["lot"] == "18" and r["qual"] in ("C0001", "C0002", "C0003", "C0203"))):
            assessed[r["tax_year"]] += float(r["net"] or 0)
    eq = {y: assessed[y] / ratio[y] for y in ratio}
    deeds = sum(float(r["price"]) for r in rows("state-property-records.csv")
                if r["record"].startswith("deed sale") and r["deed_book"] == "20230" and r["deed_page"] in ("76853", "76854"))
    check(abs(deeds - 1800000) < 1, "Our view ladder: the December 2023 deeds for 777 and the corner lot should total $1.8 million")
    check(abs(eq["2025"] - 2266704) < 1000 and abs(eq["2026"] - 8554997) < 1000, "Our view ladder: tax-book values moved; update the statements in data/our_view.json")
    ladder = [dict(key="books2023", label="Township tax books, 2023, before the sale", value=round(eq["2023"]), kind="books", refs=["TL25", "TL29", "TL31"]),
              dict(key="deeds", label="Recorded on the deeds, December 2023", value=round(deeds), kind="paid", refs=["TL16", "TL17"]),
              dict(key="books2025", label="Township tax books, 2025, when the deal was made", value=round(eq["2025"]), kind="books", refs=["TL25", "TL26", "TL31"]),
              dict(key="appraisal", label="Township appraisal, building and lot, as Commissioner Evans described it", value=2800000, kind="books", refs=["S002"]),
              dict(key="price", label="Township price, with the renovation", value=9800000, kind="price", refs=["F001"]),
              dict(key="books2026", label="Township tax books, 2026, after the renovation", value=round(eq["2026"]), kind="books", refs=["TL25", "TL27", "TL31"])]
    growth = []
    for r in rows("change-order-growth.csv"):
        if r["process"] == "no-bid professional or other" and r["original_amount"] and float(r["original_amount"]) >= 12000 and float(r["growth_pct"] or 0) >= 50:
            firm = re.sub(r"^(the (law )?firm of )", "", r["awardee"], flags=re.I)
            firm = re.sub(r",? (LLC|Inc\.?)( located at.*)?$|,? located at.*$", "", firm, flags=re.I).strip()
            growth.append(dict(firm=firm, resolution=r["original_resolution"], year=r["award_date"][:4],
                               awarded=float(r["original_amount"]), added=float(r["change_order_total"]), steps=int(r["change_orders"]),
                               orders=r["change_order_resolutions"], orig_url=r["original_url"],
                               notices=[u.strip() for u in r["notice_urls"].split(";") if u.strip()]))
    growth.sort(key=lambda g: -(g["awarded"] + g["added"]))
    law = [r for r in rows("change-order-growth.csv") if r["process"] == "no-bid professional or other" and re.search(r"inglesino|toole", r["awardee"], re.I)]
    totals = dict(awarded=sum(float(r["original_amount"]) for r in law), added=sum(float(r["change_order_total"]) for r in law), contracts=len(law))
    # 777 in time: the dated record, and the payments to the sellers climbing while no deed to the Township is recorded
    pay = [dict(date=r["meeting_date"], amount=float(r["amount"]), url=r["bill_list_url"]) for r in rows("payments.csv")
           if re.sub(r"\W", "", r["vendor"].upper()).startswith("777NUTLEY") and r["meeting_date"] <= "2025-12-31"]
    check(abs(sum(x["amount"] for x in pay) - 9030000) < 1, "Our view timeline: the 2025 payments to the 777 sellers should total $9,030,000 (money-flows F014)")
    events = [dict(date="2021-04-06", text="The Board, on Mayor Tucci's resolution, orders a redevelopment study that includes 777", refs=["TL01"]),
              dict(date="2023-12-11", text="The school board votes to seek State preschool expansion aid", refs=["TL37"]),
              dict(date="2023-12-18", text="Two new companies buy 777 and the corner lot for $1.8 million", refs=["TL16", "TL17"]),
              dict(date="2024-12-03", text="The Board introduces the purchase; the minutes are not posted", refs=["TL13"]),
              dict(date="2025-01-07", text="The $9.8 million purchase is adopted; Commissioner Tucci abstains", refs=["V002", "V004"]),
              dict(date="2025-01-21", text="First payment, $2.5 million, on a bill list Commissioner Tucci seconded", refs=["V007"]),
              dict(date="2025-09-02", text="Last payment: $9.03 million in all, 92% of the price", refs=["F014"]),
              dict(date="2025-10-01", text="Two $1 deeds split the old condominium between its owners", refs=["TL32"]),
              dict(date="2026-10-20", text="The State’s sales file, through this date, shows no deed to the Township", refs=["TL40", "TL36"]),
              dict(date="2026-12-01", text="Another $15,000 to the group, with no stated purpose and no deed on record", refs=["F055", "TL41"])]
    timeline = dict(payments=pay, events=events, price=9800000, domain=["2023-09-01", "2026-12-31"], deeds_through="2026-10-20")
    # recusal, said against did: the statement (V019) beside the three bill-list votes that paid the sellers (V007, V009, V014)
    vl = {r["vote_id"]: r for r in rows("vote-log.csv")}
    said = vl["V019"]
    votes = []
    for vid in ("V007", "V009", "V014"):
        r = vl[vid]
        amt = float(re.findall(r"\$([\d,]+\.\d\d)", r["item"])[-1].replace(",", ""))
        votes.append(dict(date=r["meeting_date"], amount=amt, vote=r["recorded_vote"], ref=vid, url=r["source_url"]))
    check(abs(sum(v["amount"] for v in votes) - 3180000) < 1, "recusal figure: the three bill lists should carry $3,180,000 to the sellers")
    recusal = dict(quote=said["quote"].split(" ... ")[0], date=said["meeting_date"], ref="V019", also=["TL11", "FT02a"], votes=votes, stepped_aside=["V002", "V004", "V010", "V012", "V013", "V015"])
    return dict(ladder=ladder, growth=growth, growth_refs=["TX10", "TX11", "TX12", "TX13"], law_totals=totals, timeline=timeline, recusal=recusal)


def our_view_bundle(ev, used):
    spec = json.load(open(path("data", "our_view.json"), encoding="utf-8"))
    # the thesis must keep its one qualifying sentence, which is the only place the section may name the word it otherwise avoids
    qualifier = "Whether any of it is a crime, the public record cannot say."
    check(qualifier in spec["thesis"] and "Investigators" in spec["thesis"], "Our view: the thesis must keep its qualifier about what the record cannot say")
    for k in ("title", "label", "intro", "thesis", "tactics_title", "how_to_read", "how_note", "judgment_label", "who_title", "who_lede", "tested_title", "not_saying_title", "should_title"):
        check(not VIEW_BANNED.search(spec[k].replace(qualifier, "")), f"Our view {k} alleges a crime")
    figures = view_figures()
    tactics = []
    for t in spec["tactics"]:
        where = "Our view " + t["id"]
        for k in ("name", "plain", "their_side", "check", "judgment"):
            check(bool(t.get(k)) and not VIEW_BANNED.search(t[k]), f"{where} {k} is missing or alleges a crime")
        st = t["standard"]
        st_refs = resolve_refs(ev, used, st["refs"], where + " standard")
        # a standard is quoted, never paraphrased: its words must appear in a record it cites
        check(any(squash_quotes(st["quote"]) in squash_quotes(ev[r]["quote"]) for r in st_refs), f"{where}: the standard's quotation is not in its cited source")
        check(not VIEW_BANNED.search(st["quote"] + " " + st["who"]), f"{where} standard alleges a crime")
        parts = []
        for i, pt in enumerate(t["parts"]):
            pw = f"{where} part {i + 1}"
            check(pt["status"] in ("shown", "reading", "missing"), f"{pw}: unknown mark")
            if pt["status"] == "missing":
                check(not VIEW_BANNED.search(pt["text"]), f"{pw} alleges a crime")
                parts.append(dict(status="missing", grade="", text=pt["text"], refs=resolve_refs(ev, used, pt["refs"], pw)))
                continue
            # "shown" means an official record or a party's own statement; anything resting on our reading is marked as such
            check((pt["status"] == "shown") == (pt["grade"] in "AB"), f"{pw}: mark '{pt['status']}' does not fit grade {pt['grade']}")
            f = checked_facts(ev, used, [pt], pw, VIEW_BANNED)[0]
            parts.append(dict(status=pt["status"], **f))
        check(any(p["status"] == "missing" for p in parts), f"{where}: every card must say what the record does not show")
        check(all(f in ("ladder", "growth", "timeline", "recusal") for f in t["figure"].split("+") if f), f"{where}: unknown figure")
        tactics.append(dict(id=t["id"], name=t["name"], plain=t["plain"], standard=dict(quote=st["quote"], who=st["who"], refs=st_refs), parts=parts,
                            figure=t["figure"], their_side=t["their_side"], their_refs=resolve_refs(ev, used, t["their_refs"], where),
                            check=t["check"], check_refs=resolve_refs(ev, used, t["check_refs"], where), judgment=t["judgment"]))
    # who acted: every commissioner's line rests on records (grade A), and all five must appear
    who = []
    for w in spec["who"]:
        f = checked_facts(ev, used, [dict(grade=w["grade"], text=w["text"], refs=w["refs"])], "Our view who " + w["name"], VIEW_BANNED)[0]
        role = checked_facts(ev, used, [dict(grade="A", text=w["role"], refs=w["role_refs"])], "Our view who role " + w["name"], VIEW_BANNED)[0] if w.get("role") else None
        who.append(dict(name=w["name"], role=role, **f))
    check({w["name"] for w in who} == {"Thomas J. Evans", "Mauro G. Tucci", "Joseph P. Scarpelli", "John V. Kelly III", "Alphonse Petracco"}, "Our view: the who-acted panel must name each of the five commissioners")
    who_all = checked_facts(ev, used, [spec["who_all"]], "Our view who_all", VIEW_BANNED)[0]
    fl = spec["flow"]
    for k in ("title", "lede", "note"):
        check(not VIEW_BANNED.search(fl[k]), f"Our view flow {k} alleges a crime")
    check(set(fl["nodes"]) == {e[x] for e in fl["edges"] for x in ("from", "to")}, "Our view flow: every box must be linked, and every link must join two listed boxes")
    flow = dict(title=fl["title"], lede=fl["lede"], nodes=fl["nodes"], note=fl["note"], note_refs=resolve_refs(ev, used, fl["note_refs"], "Our view flow note"),
                edges=[dict(src=e["from"], dst=e["to"], **checked_facts(ev, used, [dict(grade=e["grade"], text=e["label"], refs=e["refs"])], f"Our view flow {e['from']} to {e['to']}", VIEW_BANNED)[0])
                       for e in fl["edges"]])
    # the change-order totals quoted in the cards must be the ones the table gives
    rc = figures["recusal"]
    for r in [rc["ref"], *rc["also"], *rc["stepped_aside"], *[v["ref"] for v in rc["votes"]]]:
        if check(r in ev, f"recusal figure: {r} not found"): used.add(r)
    for e in figures["timeline"]["events"]:
        for r in e["refs"]:
            if check(r in ev, f"777 timeline: {r} not found"): used.add(r)
    for r in figures["ladder"]:
        for x in r["refs"]:
            if check(x in ev, f"777 ladder: {x} not found"): used.add(x)
    law = figures.pop("law_totals")
    for amt in (law["awarded"], law["added"]):
        txt = "${:,.0f}".format(amt)
        check(txt in ev["TX11"]["what"] and any(txt in p["text"] for t in tactics for p in t["parts"]), f"Our view: change-order total {txt} from research/change-order-growth.csv is not what TX11 and the card say")
    figures["law_totals"] = law  # the growth chart's summary line quotes the same totals
    for fig in figures["ladder"]:
        fig["refs"] = resolve_refs(ev, used, fig["refs"], "Our view ladder")
    for e in figures["timeline"]["events"]:
        check(not VIEW_BANNED.search(e["text"]), "Our view timeline event alleges a crime")
        e["refs"] = resolve_refs(ev, used, e["refs"], "Our view timeline")
    figures["growth_refs"] = resolve_refs(ev, used, figures["growth_refs"], "Our view growth chart")

    def items(lst, where):
        out = []
        for i in lst:
            check(not VIEW_BANNED.search(i.get("name", "") + " " + i["text"]), f"Our view {where} alleges a crime")
            out.append(dict(name=i.get("name", ""), text=i["text"], ch=i.get("ch", ""), refs=resolve_refs(ev, used, i["refs"], "Our view " + where)))
        return out
    return dict(title=spec["title"], label=spec["label"], intro=spec["intro"], thesis=spec["thesis"], tactics_title=spec["tactics_title"],
                how_to_read=spec["how_to_read"], marks=spec["marks"], how_note=spec["how_note"], judgment_label=spec["judgment_label"], tactics=tactics, figures=figures, flow=flow,
                who_title=spec["who_title"], who_lede=spec["who_lede"], who=who, who_all=who_all,
                tested_title=spec["tested_title"], tested=items(spec["tested"], "tested"),
                not_saying_title=spec["not_saying_title"], not_saying=items(spec["not_saying"], "not saying"),
                should_title=spec["should_title"], should_lede=spec.get("should_lede", ""), should=items(spec["should"], "should"),
                requests_title=spec.get("requests_title", ""), requests_lede=spec.get("requests_lede", ""), requests=items(spec.get("requests", []), "requests"))


# ---------------------------------------------------------------- plain-language layer
def plain_bundle(ev, used, nums):
    spec = json.load(open(path("data", "plain.json"), encoding="utf-8"))

    def res(refs, where):
        out = []
        for r in refs:
            if check(r in ev, f"plain layer {where}: evidence ID {r} not found"):
                used.add(r); out.append(r)
        return out

    def fill(t, where):
        try:
            t = t.format_map(nums)
        except (KeyError, ValueError) as e:
            check(False, f"plain layer {where}: {e}")
        check(not BANNED.search(t), f"plain layer {where} uses a banned word")
        return t

    st = spec["start"]
    start = dict(title=st["title"], items=[dict(k=i["k"], t=fill(i["t"], "start"), refs=res(i["refs"], "start")) for i in st["items"]],
                 quote=dict(t=st["quote"]["t"], who=st["quote"]["who"], after=st["quote"]["after"], refs=res(st["quote"]["refs"], "start quote")))
    tg = spec["timeline_guide"]
    for s in tg["steps"]:
        fill(s, "timeline guide")
    gl = spec["glossary"]
    glossary = dict(title=gl["title"], terms=[dict(t=x["t"], d=fill(x["d"], "glossary"), refs=res(x["refs"], "glossary " + x["t"])) for x in gl["terms"]])
    ac = spec["actions"]
    actions = dict(title=ac["title"], intro=ac["intro"], steps=[dict(k=x["k"], t=fill(x["t"], "actions"), refs=res(x["refs"], "actions " + x["k"])) for x in ac["steps"]],
                   questions_title=ac["questions_title"], questions_note=ac["questions_note"], questions=[fill(q, "questions") for q in ac["questions"]])
    return dict(start=start, timeline_guide=tg, glossary=glossary, actions=actions)


# ---------------------------------------------------------------- network
EXCLUDE_ENTITIES = {"BERRYJR", "YEVANS", "GILL"}  # a rank-and-file employee, a deceased relative, and a county candidate: not drawn. People with a documented board seat or public office elsewhere are drawn.
EXCLUDE_TYPES = {"endorses"}
LAYER_TITLES = {1: "Governance and appointments", 2: "Money flows", 3: "Property and redevelopment", 4: "Regional, county and State links",
                5: "Family ties where an official’s decision touched a relative", 6: "Pay-to-play rules and no-bid contracts"}


COMMISSIONER_SURNAMES = {"kelly", "evans", "petracco", "scarpelli", "tucci"}
COMMISSIONER_IDS = {"KELLY", "EVANS", "PETRACCO", "SCARPELLI", "TUCCI"}


def short_name(e):
    name, typ = e["name"], e["type"]
    if e["entity_id"] == "ELEC":
        return "State pay-to-play law"
    if typ == "person":
        if e["public_role"] == "private counterparty":
            return " ".join(name.split())  # full name, so it is never mistaken for an official who shares a surname
        if "," in name:
            role = name.split(",", 1)[1].strip()
            return role if len(role) <= 26 else role[:25].rstrip() + "…"
        toks = [t for t in re.sub(r"^(Mayor|Deputy Mayor|Comm\.|Commissioner|Dr\.|Mr\.|Ms\.)\s+", "", name).split() if t.strip(".").lower() not in ("jr", "sr", "ii", "iii")]
        if toks and toks[-1].lower() in COMMISSIONER_SURNAMES and e["entity_id"] not in COMMISSIONER_IDS:
            return " ".join(name.split())  # a relative or namesake: full name, so it is never mistaken for the commissioner
        return toks[-1] if toks else name
    s = re.sub(r"^Dept\. of ", "", name.replace("Department", "Dept."))
    return s if len(s) <= 28 else s[:27].rstrip() + "…"


def network_bundle():
    j = json.load(open(path("data", "network.json"), encoding="utf-8"))
    review = {r["rel_id"]: r for r in rows("relationships-review.csv")}
    ents = {e["entity_id"]: e for e in j["entities"] if e["entity_id"] not in EXCLUDE_ENTITIES}
    links = [r for r in j["relationships"] if r["source"] in ents and r["target"] in ents and r["rel_type"] not in EXCLUDE_TYPES]
    linked = {r["source"] for r in links} | {r["target"] for r in links}
    nodes = [dict(id=e["entity_id"], name=e["name"], short=short_name(e), type=e["type"], tier=str(e["tier"]), role=e["public_role"], desc=e["description"]) for e in ents.values() if e["entity_id"] in linked]
    out = []
    for r in links:
        lay = [int(x) for x in re.split(r"\|", r["layers"]) if x.strip().isdigit()]
        out.append(dict(id=r["rel_id"], s=r["source"], t=r["target"], type=r["rel_type"], label=r["label"], detail=r["detail"], amount=r["amount"], date=r["date"], authority=r["authority"],
                        url=r["evidence_url"], grade=r["grade"], layers=lay, note=r["note"], quote=review.get(r["rel_id"], {}).get("quote", "")))
    for l in out:
        check(not BANNED.search((l["label"] or "") + " " + (l["detail"] or "")), f"network link {l['id']} uses a banned word")
    return dict(nodes=nodes, links=out, layers=LAYER_TITLES, excluded=sorted(EXCLUDE_ENTITIES))


def residents_bundle(ev, used):
    """What residents raise at Board meetings (counts from research/public-comment-topics.csv) and one issue followed through the record."""
    spec = json.load(open(path("data", "residents.json"), encoding="utf-8"))
    topics = [dict(topic=r["topic"], meetings=int(r["meetings"]), speakers=int(r["speakers"]), busiest=int(r["most_active_speaker_meetings"]),
                   turns=int(r["resident_turns"]), first=r["first_meeting"], first_url=r["first_meeting_url"]) for r in rows("public-comment-topics.csv")]
    check([t["speakers"] for t in topics] == sorted((t["speakers"] for t in topics), reverse=True), "residents: topics should be ranked by speakers")
    subtopics = [dict(topic=r["topic"], subtopic=r["subtopic"], meetings=int(r["meetings"]), speakers=int(r["speakers"]), busiest=int(r["most_active_speaker_meetings"]), example=r["example_meeting"], first=r["first_meeting"])
                 for r in rows("public-comment-subtopics.csv")]
    check({s["topic"] for s in subtopics} <= {t["topic"] for t in topics}, "residents: a sub-theme names an unknown topic")
    check(all(t["meetings"] >= 0 for t in topics) and topics, "residents: public-comment-topics.csv is empty")
    years = list(csv.reader(open(path("research", "public-comment-by-year.csv"), encoding="utf-8")))
    posted = dict(zip(years[0][1:], map(int, years[-1][1:])))
    check(sum(posted.values()) == 106, "residents: the chart should cover the 106 Board meetings with posted minutes (AR01, AR02)")
    for k in ("title", "lede", "chart_title", "chart_sub", "chart_note", "case_title", "case_not_shown", "case_ask", "other_title",
              "flood_title", "flood_head", "flood_sub", "flood_band_label", "flood_ask"):
        check(not BANNED.search(spec[k]), f"residents {k} uses a banned word")
    # the flood study in time: events in date order inside the drawn span, the promise date among them
    events = spec["flood_events"]
    dates = [e["date"] for e in events]
    lo, hi = spec["flood_domain"]
    check(dates == sorted(dates) and lo <= dates[0] and dates[-1] <= hi, "residents: flood events out of order or outside the drawn span")
    check(spec["flood_promised"] in dates and spec["flood_asof"] == dates[-1], "residents: the flood promise and today must be events on the timeline")
    check(all(e["kind"] in ("twp", "said", "gap") for e in events), "residents: flood event kind must be twp, said or gap")
    years = (dt.date.fromisoformat(spec["flood_asof"]) - dt.date.fromisoformat(spec["flood_promised"])).days // 365
    words = {3: "Three", 4: "Four", 5: "Five", 6: "Six"}
    check(years in words, "residents: years since the flood promise out of range")
    flood_events = [dict(f, date=e["date"], kind=e["kind"]) for e, f in zip(events, checked_facts(ev, used, events, "residents flood"))]
    flood = dict(title=spec["flood_title"], head=spec["flood_head"].format(years=words[years]), sub=spec["flood_sub"], promised=spec["flood_promised"],
                 domain=spec["flood_domain"], band_label=spec["flood_band_label"], events=flood_events,
                 more=checked_facts(ev, used, spec["flood_more"], "residents flood"), ask=spec["flood_ask"])
    # ON3 advisers: bill-list payments by year to the firms whose only recorded Township work is the Roche/ON3 site
    y0, y1 = (int(y) for y in spec["adv_years"])
    years = [str(y) for y in range(y0, y1 + 1)]
    firms = []
    for f in spec["adv_firms"]:
        by = {y: 0 for y in years}
        for r in rows("payments.csv"):
            if r["vendor"].upper().startswith(f["payee"]) and r["meeting_date"][:4] in by:
                by[r["meeting_date"][:4]] += round(float(r["amount"]) * 100)
        check(sum(by.values()) > 0, f"residents: no payments found for {f['payee']}")
        lines = sorted((r["meeting_date"], round(float(r["amount"]) * 100), r["bill_list_url"]) for r in rows("payments.csv")
                       if r["vendor"].upper().startswith(f["payee"]) and r["meeting_date"][:4] in by)
        firms.append(dict(name=f["name"], focus=f["focus"], cents=[by[y] for y in years], lines=[dict(date=d, cents=c, url=u) for d, c, u in lines]))
    total = sum(sum(f["cents"]) for f in firms)
    check(total == spec["adv_total_cents"], f"residents: ON3 adviser payments total {total} cents, expected {spec['adv_total_cents']} (fact ON25)")
    focus = [f for f in firms if f["focus"]]
    check(len(focus) == 1, "residents: exactly one adviser should be the focus")
    check(not BANNED.search(spec["adv_head"] + spec["adv_sub"] + spec["adv_note"] + spec["adv_title"] + spec["case_before_title"]), "residents adviser text uses a banned word")
    adv = dict(title=spec["adv_title"], head=spec["adv_head"].format(focus="${:,.0f}".format(sum(focus[0]["cents"]) / 100)), sub=spec["adv_sub"],
               note=spec["adv_note"], years=years, firms=firms, refs=resolve_refs(ev, used, spec["adv_refs"], "residents advisers"),
               more=checked_facts(ev, used, spec["adv_more"], "residents advisers"))
    concerns = [dict(ask=c["ask"], **f) for c, f in zip(spec["concerns"], checked_facts(ev, used, spec["concerns"], "residents concerns"))]
    check(not BANNED.search(spec["concerns_title"] + " ".join(c["ask"] for c in spec["concerns"])), "residents concerns use a banned word")
    # ON3 in time: earlier steps on a line, the six weeks drawn large; every step graded no stronger than its records
    O = spec["on3_tl"]
    early = [dict(date=e["date"], **f) for e, f in zip(O["early"], checked_facts(ev, used, O["early"], "residents ON3 timeline"))]
    days = [dict(date=x["date"], items=x["items"], tally=x["tally"], money=x["money"], **f)
            for x, f in zip(O["days"], checked_facts(ev, used, [dict(grade=x["grade"], text=" ".join(x["items"]), refs=x["refs"]) for x in O["days"]], "residents ON3 six weeks"))]
    dd = [e["date"] for e in early]
    check(dd == sorted(dd) and O["domain"][0] <= dd[0] and dd[-1] <= O["domain"][1], "residents ON3 timeline: steps out of order or outside the line")
    check(all(O["six"][0] <= x["date"] <= O["six"][1] for x in days), "residents ON3 timeline: a six-week step falls outside the six weeks")
    check(not BANNED.search(O["head"] + O["sub"]), "residents ON3 timeline text uses a banned word")
    on3_tl = dict(head=O["head"], sub=O["sub"], domain=O["domain"], six=O["six"], early=early, days=days)
    # the retainer's equal split across the five departments (Res. 282-25)
    sp = spec["adv_split"]
    adv["split"] = dict(text=sp["text"], per=sp["per"], depts=sp["depts"], refs=resolve_refs(ev, used, sp["refs"], "residents adviser split"))
    check(sp["per"] * len(sp["depts"]) == 84000, "residents adviser split: five shares should total $84,000 (OC22)")
    # the flood study's matching purchase order, payment by payment, with each bill list (RC27)
    fl = sorted((r["meeting_date"], round(float(r["amount"]) * 100), r["bill_list_url"]) for r in rows("payments.csv") if r["po"] == spec["flood_po"])
    check(sum(c for _, c, _ in fl) == 8500000, "residents flood: purchase order 22-00266 should total $85,000.00 (RC27)")
    flood["paid"] = [dict(date=d_, cents=c, url=u) for d_, c, u in fl]
    # the Kingsland Street plan against the zone it replaced: every row cites the plan, the hearing or the code
    dc_rows = []
    for r in spec["dc_law_rows"]:
        f = checked_facts(ev, used, [dict(grade=r["grade"], text=r["what"] + ": " + r["before"] + "; " + r["after"], refs=r["refs"])], "residents data-center law " + r["what"])[0]
        dc_rows.append(dict(what=r["what"], before=r["before"], after=r["after"], grade=f["grade"], refs=f["refs"]))
    for t in (spec["dc_law_title"], spec["dc_law_lede"], spec["dc_open_title"]):
        check(not BANNED.search(t), "residents data-center text uses a banned word")
    # the site itself: the four Kingsland lots against 492 River Road on the State's 2026 tax list (KP08, KP10, KP36)
    tax26 = [r for r in rows("state-property-records.csv") if r["record"].startswith("tax list") and r["tax_year"] == "2026"]
    king = [r for r in tax26 if (r["block"], r["lot"]) in (("2000", "1"), ("2000", "4"), ("2000", "5"), ("2101", "1"))]
    river = [r for r in tax26 if (r["block"], r["lot"]) == ("1100", "1")]
    check(len(king) == 4 and len(river) == 1, "residents site: the 2026 tax list should hold the four Kingsland lots and 492 River Road")
    k_val, k_tax = sum(float(r["net"]) for r in king), sum(float(r["last_year_tax"]) for r in king)
    r_val, r_tax = float(river[0]["net"]), float(river[0]["last_year_tax"])
    check(abs(k_val - 12756800) < 1 and abs(k_tax - 344306.03) < 0.01, "residents site: Kingsland values moved; update KP08 and KP10")
    check(abs(r_val - 31589000) < 1 and abs(r_tax - 852587.11) < 0.01, "residents site: River Road values moved; update KP36")
    k_ac, r_ac = sum(float(r["acres"]) for r in king), float(river[0]["acres"])
    sc = spec["site_cmp"]
    for t in (spec["site_title"], spec["site_lede"], sc["title"], sc["sub"], sc["note"]):
        check(not BANNED.search(t), "residents site text uses a banned word")
    site = dict(title=spec["site_title"], lede=spec["site_lede"], lede_refs=resolve_refs(ev, used, spec["site_lede_refs"], "residents site lede"),
                cmp=dict(title=sc["title"], sub=sc["sub"], note=sc["note"], note_refs=resolve_refs(ev, used, sc["refs_note"], "residents site note"),
                         rows=[dict(key="k", label="Kingsland Street site (four lots)", acres=round(k_ac, 2), value=k_val, tax=round(k_tax, 2), refs=resolve_refs(ev, used, sc["refs_k"], "residents site Kingsland")),
                               dict(key="r", label="492 River Road", acres=round(r_ac, 2), value=r_val, tax=round(r_tax, 2), refs=resolve_refs(ev, used, sc["refs_r"], "residents site River Road"))]),
                facts=checked_facts(ev, used, spec["site_facts"], "residents site facts"))
    check(all(f["grade"] in ("A", "C") for f in site["facts"]), "residents site: the site list shows confirmed records only (A or C)")
    return dict(on3_tl=on3_tl, concerns_title=spec["concerns_title"], concerns=concerns, subtopics=subtopics, flood=flood, adv=adv, case_before_title=spec["case_before_title"], case_before=checked_facts(ev, used, spec["case_before"], "residents case before"), title=spec["title"], lede=spec["lede"], chart_title=spec["chart_title"], chart_sub=spec["chart_sub"], chart_note=spec["chart_note"],
                chart_refs=resolve_refs(ev, used, spec["chart_refs"], "residents chart"), topics=topics, posted=posted,
                case_title=spec["case_title"], case=checked_facts(ev, used, spec["case"], "residents case"),
                case_not_shown=spec["case_not_shown"], case_not_shown_refs=resolve_refs(ev, used, spec["case_not_shown_refs"], "residents case"),
                case_ask=spec["case_ask"], other_title=spec["other_title"], other=checked_facts(ev, used, spec["other"], "residents other"),
                dc_law_title=spec["dc_law_title"], dc_law_lede=spec["dc_law_lede"], dc_law_rows=dc_rows,
                dc_open_title=spec["dc_open_title"], dc_open=checked_facts(ev, used, spec["dc_open"], "residents data-center open questions"), site=site)


def proofs_bundle(ev, used):
    """The page's opening: the stance and five one-minute tiles, each graded no stronger than its weakest source."""
    spec = json.load(open(path("data", "proofs.json"), encoding="utf-8"))
    check(len(spec["tiles"]) == 5, "proofs: the opening has five tiles, one per proof")
    tiles = [dict(k=t["k"], n=t["n"], href=t["href"], **f) for t, f in zip(spec["tiles"], checked_facts(ev, used, spec["tiles"], "proofs tile"))]
    for t in spec["tiles"]:
        check(not BANNED.search(t["k"] + " " + t["n"]), f"proofs tile {t['k']} uses a banned word")
    check(not BANNED.search(spec["title"] + spec["lede"] + spec["not_saying"]), "proofs text uses a banned word")
    check(not VIEW_BANNED.search(spec["stance"].replace("The public record cannot show a crime", "")), "proofs stance alleges a crime")
    return dict(title=spec["title"], lede=spec["lede"], stance=spec["stance"], not_saying=spec["not_saying"], tiles=tiles)


def chapters_bundle(ev, used, our_view, cards, family, cases):
    """How the page is organized: the opinion first, then one chapter per claim. Every tactic card sits in exactly one chapter,
    every card and family block named exists, each chapter's point rests on confirmed records (A) or our counts of them (C),
    and no text alleges a crime."""
    spec = json.load(open(path("data", "chapters.json"), encoding="utf-8"))
    for k in ("headline", "sub"):
        check(not VIEW_BANNED.search(spec[k]), f"chapters {k} alleges a crime")
    tactic_ids = [t["id"] for t in our_view["tactics"]]
    card_ids = {c["id"] for c in cards["cards"]}
    block_ids = {b["id"] for b in family["blocks"]}
    placed = []
    out = []
    for c in spec["chapters"]:
        where = "chapter " + c["id"]
        for k in ("short",):
            check(bool(c.get(k)) and not VIEW_BANNED.search(c[k]), f"{where} {k} is missing or alleges a crime")
        point = checked_facts(ev, used, [c["point"]], where + " point", VIEW_BANNED)[0]
        for t in c["tactics"]:
            check(t in tactic_ids, f"{where}: unknown tactic card {t}")
        placed += c["tactics"]
        for x in c["cards"]:
            check(x in card_ids, f"{where}: unknown finding card {x}")
        for b in c["family"]:
            check(b in block_ids, f"{where}: unknown family block {b}")
        # the chapter's headline numbers rest on official records or our counts of them; each option names who can act and the fact it rests on
        stats = [dict(n=x["n"], label=x["label"], **checked_facts(ev, used, [dict(grade=x["grade"], text=x["n"] + " " + x["label"], refs=x["refs"])], where + " stat", VIEW_BANNED)[0]) for x in c.get("stats", [])]
        check(len(stats) == 3, f"{where}: three headline numbers")
        options = []
        for o in c.get("options", []):
            f = checked_facts(ev, used, [dict(grade=o["grade"], text=o["do"] + " " + o["why"], refs=o["refs"])], where + " option", VIEW_BANNED)[0]
            check(bool(f["refs"]), f"{where}: every option rests on a record")
            how = None
            if o.get("how"):
                # how to do it: an address, a phone number, a form, each resting on an official record
                how = checked_facts(ev, used, [dict(grade="A", text=o["how"], refs=o["how_refs"])], where + " option how", VIEW_BANNED)[0]
            options.append(dict(who=o["who"], do=o["do"], why=o["why"], grade=f["grade"], refs=f["refs"], how=how["text"] if how else "", how_refs=how["refs"] if how else []))
        check(3 <= len(options) <= 5, f"{where}: three to five options")
        named_all = checked_facts(ev, used, c.get("named", []), where + " named", VIEW_BANNED)
        named = [x for x in named_all if x["grade"] == "A"]
        named_fold = [x for x in named_all if x["grade"] != "A"]  # a party's word, a press report, or our inference: shown apart, never in the open list
        their = None
        if c.get("their_side"):
            tg = "A" if all(ev[r]["grade"][:1] == "A" for r in c["their_side"]["refs"] if r in ev) else "C"  # as strong as its weakest source
            their = checked_facts(ev, used, [dict(grade=tg, text=c["their_side"]["text"], refs=c["their_side"]["refs"])], where + " their side", VIEW_BANNED)[0]
        matters = None
        if c.get("matters"):
            check(c["matters"]["grade"] in ("A", "C"), f"{where}: why-it-matters must rest on A or C records")
            matters = checked_facts(ev, used, [c["matters"]], where + " why it matters", VIEW_BANNED)[0]
        plain = None
        if c.get("plain"):
            # the plain-words paragraph is part of the argument: official records (A) or our counts of them (C) only
            check(c["plain"]["grade"] in ("A", "C"), f"{where}: the plain-words paragraph must rest on A or C records")
            plain = checked_facts(ev, used, [c["plain"]], where + " plain words", VIEW_BANNED)[0]
        reply = []
        for r in (c["reply"] if isinstance(c.get("reply"), list) else [c["reply"]] if c.get("reply") else []):
            # our answer to their side is part of the argument: it rests only on official records (A) or our counts of them (C)
            check(r["grade"] in ("A", "C"), f"{where}: the reply to their side must rest on A or C records")
            reply += checked_facts(ev, used, [r], where + " reply", VIEW_BANNED)
        table = None
        gt = c.get("gift_table")
        if gt:
            by_case = {k["id"]: k for k in cases}
            gifts = {r["flow_id"]: r for r in rows("money-flows.csv")}
            trows = []
            for r in gt["rows"]:
                f = checked_facts(ev, used, [dict(grade=gt["grade"], text=r["firm"] + " " + r["givers"] + " " + r["to"], refs=r["refs"])], where + " gift row " + r["firm"], VIEW_BANNED)[0]
                if r.get("case"):
                    got = round(sum(g["amount"] for g in by_case[r["case"]]["gifts"]))
                else:
                    got = round(sum(float(gifts[i]["amount"]) for i in r["flows"]))
                check(got == r["total"], f"{where}: {r['firm']} gifts total {got} in the filings, not {r['total']}")
                trows.append(dict(r, refs=f["refs"]))
            check(not VIEW_BANNED.search(gt["title"] + gt["note"]), f"{where} gift table alleges a crime")
            table = dict(title=gt["title"], grade=gt["grade"], note=gt["note"], extra_title=gt.get("extra_title", ""), rows=trows)
        check(bool(c.get("hook")) and not VIEW_BANNED.search(c["hook"]), f"{where}: hook is missing or alleges a crime")
        # our judgment, said where the proof is; an opinion, labeled as ours, and never an allegation of a crime
        check(not VIEW_BANNED.search(c.get("judgment", "")), f"{where}: judgment alleges a crime")
        # the chapter's exhibits, drawn from the shared figure data
        for f in c.get("figures", []):
            check(f in ("ladder", "recusal", "growth", "timeline"), f"{where}: unknown figure {f}")
        deal = None
        if c.get("deal"):
            # who worked a deal: each line rests on official records (A) or our reading of them (C)
            for x in c["deal"]["lines"]:
                check(x["grade"] in ("A", "C"), f"{where}: every line of the deal box must rest on A or C records")
            check(not VIEW_BANNED.search(c["deal"]["title"] + " " + c["deal"].get("note", "")), f"{where}: deal box alleges a crime")
            deal = dict(title=c["deal"]["title"], note=c["deal"].get("note", ""), lines=checked_facts(ev, used, c["deal"]["lines"], where + " deal", VIEW_BANNED))
        out.append(dict(id=c["id"], n=c["n"], short=c["short"], hook=c["hook"], point=point, tactics=c["tactics"],
                        judgment=c.get("judgment", ""), figures=c.get("figures", []), deal=deal, their_label=c.get("their_label", "Their side"),
                        flow=bool(c.get("flow")), payee=bool(c.get("payee")), cards=c["cards"], family=c["family"], stats=stats, options=options,
                        named_title=c.get("named_title", ""), named=named, named_fold=named_fold, named_note=c.get("named_note", ""), their=their, reply=reply, table=table, family_lede=c.get("family_lede", ""), plain=plain, matters=matters))
    check(sorted(placed) == sorted(tactic_ids), "chapters: every tactic card must sit in exactly one chapter")
    fr = spec["fair"]
    for k in ("title", "lede", "tested_title", "not_found_title"):
        check(not VIEW_BANNED.search(fr[k]), f"chapters fair {k} alleges a crime")
    fr["corrections"] = [dict(text=c["text"], refs=resolve_refs(ev, used, c["refs"], "corrections")) for c in fr["corrections"]]
    for c in fr["corrections"]:
        check(not VIEW_BANNED.search(c["text"]), "chapters corrections alleges a crime")
    gloss = [dict(t=g["t"], d=g["d"], refs=resolve_refs(ev, used, g["refs"], "glossary " + g["t"])) for g in spec["glossary_add"]]
    for g in gloss:
        check(not BANNED.search(g["t"] + " " + g["d"]), f"glossary {g['t']} uses a banned word")
    short = []
    for x in spec.get("short", []):
        check(x["grade"] in ("A", "C") and x["ch"] in {c["id"] for c in out} | {"say"}, "chapters short version: A or C records and a chapter for every line")
        f = checked_facts(ev, used, [dict(grade=x["grade"], text=x["text"], refs=x["refs"])], "chapters short version", VIEW_BANNED)[0]
        short.append(dict(ch=x["ch"], grade=f["grade"], text=x["text"], refs=f["refs"]))
    check(not VIEW_BANNED.search(spec.get("short_close", "")), "chapters short version: closing line alleges a crime")
    short_intro = checked_facts(ev, used, [dict(grade="A", text=spec.get("short_intro", ""), refs=spec.get("short_intro_refs", []))], "chapters short intro", VIEW_BANNED)[0] if spec.get("short_intro") else None
    dates = []
    for x in spec.get("dates", []):
        check(x["grade"] in ("A", "C") and x["ch"] in {c["id"] for c in out}, "chapters dates: A or C records and a chapter for every line")
        f = checked_facts(ev, used, [dict(grade=x["grade"], text=x["text"], refs=x["refs"])], "chapters dates " + x["date"], VIEW_BANNED)[0]
        dates.append(dict(date=x["date"], ch=x["ch"], grade=f["grade"], text=x["text"], refs=f["refs"]))
    # their words beside the record: each statement is an official record of what was said (A); each answer rests on records or our counts of them
    say = None
    if spec.get("say"):
        sp = spec["say"]
        check(not VIEW_BANNED.search(sp["title"] + " " + sp["lede"]), "their words: title or lede alleges a crime")
        groups = []
        for g in sp["groups"]:
            rows_ = []
            for r in g["rows"]:
                w = "their words: " + r["who"] + ", " + r["when"]
                check(r["ch"] in {c["id"] for c in out}, w + ": unknown chapter")
                said = checked_facts(ev, used, [dict(grade="A", text=r["said"], refs=r["said_refs"])], w + " (what was said)")[0]
                check(r["grade"] in ("A", "C"), w + ": the record must rest on A or C")
                rec = checked_facts(ev, used, [dict(grade=r["grade"], text=r["record"], refs=r["refs"])], w + " (the record)", VIEW_BANNED)[0]
                check(not VIEW_BANNED.search(r["points"]), w + ": alleges a crime")
                rows_.append(dict(who=r["who"], when=r["when"], said=said["text"], said_refs=said["refs"], points=r["points"], record=rec["text"], grade=rec["grade"], refs=rec["refs"], ch=r["ch"]))
            groups.append(dict(title=g["title"], rows=rows_))
        say = dict(title=sp["title"], lede=sp["lede"], groups=groups)
    people = []
    for x in spec.get("people", []):
        f = checked_facts(ev, used, [dict(grade=x["grade"], text=x["name"] + " " + x["role"], refs=x["refs"])], "chapters people", VIEW_BANNED)[0]
        check(bool(f["refs"]) and x["ch"] in {c["id"] for c in out}, f"chapters people: {x['name']} needs a record and a chapter")
        people.append(dict(name=x["name"], role=x["role"], ch=x["ch"], grade=f["grade"], refs=f["refs"]))
    return dict(headline=spec["headline"], sub=spec["sub"], chapters=out, fair=fr, glossary_add=gloss, named_fold_title=spec["named_fold_title"], say=say,
                people_title=spec.get("people_title", ""), people_lede=spec.get("people_lede", ""), people=people,
                short_title=spec.get("short_title", ""), short=short, short_intro=short_intro, dates_title=spec.get("dates_title", ""), dates=dates, matters_title=spec.get("matters_title", ""), short_close=spec.get("short_close", ""), plain_title=spec.get("plain_title", ""),
                more_title=spec.get("more_title", ""), more_lede=spec.get("more_lede", ""),
                options_title=spec["options_title"], options_lede=spec["options_lede"])


def outline_bundle(ev, used, our_view):
    """'Review the case area by area': each area names its claim, its strength and where it is on the page.
    Strength comes from the tactic card when the area has one, so the outline cannot drift from the cards."""
    spec = json.load(open(path("data", "outline.json"), encoding="utf-8"))
    cards = {t["id"]: t for t in our_view["tactics"]}
    out = []
    for a in spec["areas"]:
        where = "outline " + a["name"]
        check(not BANNED.search(a["name"] + " " + a["text"]), f"{where} uses a banned word")
        if a.get("card"):
            check(a["card"] in cards, f"{where}: unknown tactic card {a['card']}")
            parts = cards[a["card"]]["parts"]
            strength = {k: sum(p["status"] == k for p in parts) for k in ("shown", "reading", "missing")}
            anchor = a["card"]
        else:
            strength, anchor = {"grade": a["grade"]}, a["anchor"]
        out.append(dict(name=a["name"], text=a["text"], strength=strength, anchor=anchor, refs=resolve_refs(ev, used, a.get("refs", []), where)))
    count = {10: "Ten", 11: "Eleven", 12: "Twelve", 13: "Thirteen", 14: "Fourteen", 15: "Fifteen"}.get(len(out), str(len(out)))
    check(spec["intro"].startswith(count + " areas"), f"outline intro should start '{count} areas'")
    return dict(title=spec["title"], intro=spec["intro"], areas=out, not_found=spec["not_found"])


def web_cases_bundle(ev, used, network):
    """Guided views of the connections map: each case draws only its own boxes and the links among them.
    Every box must be drawn, every case must have links, every reference must be an evidence row or a drawn link."""
    spec = json.load(open(path("data", "web_cases.json"), encoding="utf-8"))
    drawn = {n["id"] for n in network["nodes"]}
    links = {l["id"]: l for l in network["links"]}
    out = []
    for c in spec["cases"]:
        where = "web case " + c["id"]
        missing = [n for n in c["nodes"] if n not in drawn]
        check(not missing, f"{where}: boxes not drawn on the map: {missing}")
        inside = [l for l in network["links"] if l["s"] in c["nodes"] and l["t"] in c["nodes"]]
        check(len(inside) >= 3, f"{where}: fewer than three links among its boxes")
        def refs_of(lst, w):
            res = []
            for r in lst:
                if r in links:
                    check(links[r]["s"] in c["nodes"] and links[r]["t"] in c["nodes"], f"{w}: link {r} is not inside the case")
                    res.append(r)
                elif check(r in ev, f"{w}: reference {r} is neither an evidence row nor a drawn link"):
                    used.add(r); res.append(r)
            return res
        notes = []
        for i, n in enumerate(c["notes"]):
            check(not BANNED.search(n["text"]), f"{where} note {i + 1} uses a banned word")
            notes.append(dict(text=n["text"], refs=refs_of(n["refs"], f"{where} note {i + 1}")))
        for k in ("title", "summary"):
            check(not BANNED.search(c[k]), f"{where} {k} uses a banned word")
        check(not BANNED.search(c["settle"]["text"]), f"{where} settle uses a banned word")
        out.append(dict(id=c["id"], title=c["title"], summary=c["summary"], nodes=c["nodes"], links=len(inside), notes=notes,
                        settle=dict(text=c["settle"]["text"], refs=refs_of(c["settle"]["refs"], where + " settle"))))
    return dict(title=spec["title"], intro=spec["intro"], cases=out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=path("site", "data", "site-data.json"))
    ap.add_argument("--report", default=path("build", "report.md"))
    a = ap.parse_args()
    # a table row with an unquoted comma shifts every later column: a quotation turns into a grade. Refuse any ragged row.
    for f in sorted(os.listdir(path("research"))):
        if f.endswith(".csv"):
            with open(path("research", f), encoding="utf-8", newline="") as fh:
                t = list(csv.reader(fh))
            bad = [i for i, r in enumerate(t[1:], 2) if len(r) != len(t[0]) and any(c.strip() for c in r)] if t else []
            check(not bad, f"research/{f}: rows {bad[:5]} do not have {len(t[0]) if t else 0} columns; quote any field that holds a comma")
    ev = load_evidence()
    money = money_bundle()
    comm = committees_bundle()
    cases = case_bundle(ev)
    cards, evidence = cards_bundle(ev, cases)
    tiles, facts = summary_bundle(money, comm, cases)
    used = set()
    household = household_bundle(used)
    for sp in money["suppliers"]:
        if sp["focus"]:
            check(not BANNED.search(sp["focus"]["note"]), "money: the highlighted supplier's note uses a banned word")
            sp["focus"]["refs"] = resolve_refs(ev, used, sp["focus"]["refs"], "money: " + sp["name"])
    family = family_bundle(ev, used)
    one_nutley = one_nutley_bundle(ev, used)
    departments = departments_bundle(ev, used)
    records = records_bundle(ev, used)
    our_view = our_view_bundle(ev, used)
    outline = outline_bundle(ev, used, our_view)
    residents = residents_bundle(ev, used)
    proofs = proofs_bundle(ev, used)
    chapters = chapters_bundle(ev, used, our_view, cards, family, cases)
    nums = dict(assessed=usd(household["assessed"]), bill_total=usd(household["total"]), bill_muni=usd(household["muni_total"]),
                muni_share="%d%%" % round(100 * household["muni_total"] / household["total"]), pt_pct=money["split"][0]["per100"] + money["split"][1]["per100"],
                sup_pct=money["split"][2]["per100"], nobid=facts["nobid"], items=facts["items"])
    plain = plain_bundle(ev, used, nums)
    # the headline points may rest only on official records (A) and our counts or checks of them (C): nothing a party or the press says (B), no lead (D)
    headline = ([("proof tile " + t["k"], t) for t in proofs["tiles"]] + [("case timeline", c) for c in residents["case"]] +
                [("outside check " + o["who"], o) for o in records["outside"]] + [("flow link", e) for e in our_view["flow"]["edges"]] +
                [("who acted " + w["name"], w) for w in our_view["who"]] +
                [("card " + t["id"], p) for t in our_view["tactics"] for p in t["parts"] if p.get("grade")] +
                [("chapter point " + c["id"], c["point"]) for c in chapters["chapters"]] +
                [("chapter number " + c["id"] + " " + x["n"], x) for c in chapters["chapters"] for x in c["stats"]])
    for where, f in headline:
        check(f["grade"] in "AC", f"{where}: a headline point graded {f['grade']}; only confirmed records (A) or our counts of them (C) may be headlines")
        check(all(ev[r]["grade"][:1] in "AC" for r in f["refs"]), f"{where}: rests on a record graded B or D; move it out of the headlines or find the official record")
    # the documented-links map is still built and checked, but it is not on the page; its records are not sent
    network = network_bundle()
    network["guide"] = web_cases_bundle(ev, set(), network)
    evidence.update({i: ev[i] for i in used})
    for e in evidence.values():
        if e.get("note"):
            e["note"] = we_voice(e["note"])
        if e.get("quote"):
            e["quote"] = shown_quote(e)
        if e.get("note"):
            e["note"] = shown_paths(e["note"])
        if not e.get("url") and e["id"] in CHECK_AT:
            e["check"] = CHECK_AT[e["id"]]
        if e.get("url"):
            saved = ARCHIVED.get(e["url"].replace(" ", "%20")) or ARCHIVED.get(e["url"])
            if saved:
                e["archived"] = saved
    # the page leads with the opinion and keeps only what proves it: the tax-bill, department, One Nutley, campaign-totals and
    # six-number panels are still built and checked above (their notes stay in analysis/), but they are not sent to the page
    # the page carries only what it shows. The step lists, the site history, the outside checks, the list of other records, the
    # family-file chart and the finding cards no chapter uses are still built and checked above, but they are not sent to the page
    page_residents = {k: residents[k] for k in ("title", "lede", "on3_tl", "flood", "adv", "dc_law_title", "dc_law_lede", "dc_law_rows")}
    page_records = {k: records[k] for k in ("title", "lede", "grid_title", "grid_takeaway", "grid_note", "grid_refs", "years", "grid", "bench")}
    shown_blocks = {b for c in chapters["chapters"] for b in c["family"]}
    page_family = dict(lede=family["lede"], definitions={k: v for k, v in family["definitions"].items() if not k.startswith("example")},
                       blocks=[b for b in family["blocks"] if b["id"] in shown_blocks])
    shown = {x for c in chapters["chapters"] for x in c["cards"]} | {c["card"] for c in cases if c.get("card")}
    page_cards = json.loads(shown_paths(json.dumps(dict(cards, cards=[c for c in cards["cards"] if c["id"] in shown]), ensure_ascii=False)))
    bundle = dict(meta=dict(built=dt.date.today().isoformat(), bill_lists=[money["first"], money["last"]], through="2026-12-14"), plain=plain,
                  money=dict(top_title=money["top_title"], top=money["suppliers"][0]), cases=cases, cards=page_cards, family=page_family, records=page_records, our_view=our_view,
                  residents=page_residents, proofs={k: v for k, v in proofs.items() if k not in ("tiles", "stance")},
                  chapters=chapters)
    # parts built and checked above but not drawn on the page
    bundle["our_view"] = {k: v for k, v in our_view.items() if k not in ("flow", "tactics_title")}
    bundle["cards"] = {k: v for k, v in bundle["cards"].items() if k != "kinds"}
    # and only the records it can open: every evidence ID named anywhere in the page's data, or written into the page's own code
    named = set()
    def collect(x):
        if isinstance(x, dict):
            for v in x.values(): collect(v)
        elif isinstance(x, list):
            for v in x: collect(v)
        elif isinstance(x, str) and x in evidence:
            named.add(x)
    collect(bundle)
    app_js = open(path("site", "src", "app.js"), encoding="utf-8").read()
    named |= {i for i in re.findall(r'"([A-Za-z0-9-]+)"', app_js) if i in evidence}
    bundle["evidence"] = {i: evidence[i] for i in sorted(named)}
    # links with raw spaces break when copied into an email or a post: encode them
    def enc(x):
        if isinstance(x, dict):
            return {k: enc(v) for k, v in x.items()}
        if isinstance(x, list):
            return [enc(v) for v in x]
        if isinstance(x, str) and re.match(r"https?://\S", x) and " " in x and "\n" not in x and len(x) < 400:
            return x.replace(" ", "%20")
        return x
    bundle = enc(bundle)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    json.dump(bundle, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    size = os.path.getsize(a.out)
    check(size < 1_000_000, f"data bundle is {size} bytes (limit 1 MB)")
    os.makedirs(os.path.dirname(a.report), exist_ok=True)
    with open(a.report, "w", encoding="utf-8") as f:
        f.write("# Build report\n\n")
        f.write(f"Bundle `{os.path.relpath(a.out, ROOT)}`: {size:,} bytes.\n\n")
        f.write("| What | Count |\n|---|---:|\n")
        for k, v in [("ledger payees", money["payees"]), ("suppliers", money["suppliers_n"]), ("individual payees (not named)", money["individuals_n"]), ("committees shown", len(comm["committees"])),
                     ("itemized gifts to them", comm["gifts"]), ("cases", len(cases)), ("gifts in cases (2021 on)", sum(len(c["gifts"]) for c in cases)), ("awards in cases", sum(len(c["awards"]) for c in cases)),
                     ("cards", len(cards["cards"])), ("evidence rows cited", len(evidence)), ("awards over $17,500 with a gift in the prior year or term", facts["nine"]),
                     ("firms behind them (first 12 letters of name)", facts["nine_firms"]), ("suppliers $150,000+ named in no document", facts["unnamed"]),
                     ("salary ordinances 6+ months late", f"{facts['late']} of {facts['ordinances']}"), ("no-bid share of new awards", f"{facts['nobid']} of {facts['items']}"),
                     ("family blocks / documented statements", f"{len(family['blocks'])} / {sum(len(b['facts']) for b in family['blocks'])}"),
                     ("connections map: boxes / links / guided cases", f"{len(network['nodes'])} / {len(network['links'])} / {len(network['guide']['cases'])}"),
                     ("same-surname leads / documented pairs", f"{family['others']['counts']['leads']} / {family['others']['counts']['documented']}"),
                     ("chart check: claims / hold / hold in part / do not hold / cannot be checked", " / ".join(str(family["chart"]["counts"][k]) for k in ("total", "holds", "part", "fails", "open"))),
                     ("One Nutley blocks / statements", f"{len(one_nutley['blocks'])} / {sum(len(b['facts']) for b in one_nutley['blocks'])}"),
                     ("department cards / statements / offices listed in the cards (parts of the web placed)", f"{len(departments['cards'])} / {sum(len(c['facts']) for c in departments['cards'])} / {sum(c['total'] for c in departments['cards'])} ({departments['parts']} of {departments['parts']})"),
                     ("records rows / minutes grid bodies x years", f"{len(records['rows'])} / {len(records['grid'])} x {len(records['years'])}"),
                     ("Our view (opinion): tactic cards / parts shown, our reading, not public", f"{len(our_view['tactics'])} / " + ", ".join(str(sum(1 for t in our_view['tactics'] for p in t['parts'] if p['status'] == k)) for k in ("shown", "reading", "missing"))),
                     ("average-bill lines checked (parts add to total; 11 municipal lines add to the municipal tax)", "yes" if not problems else "see checks"),
                     ("glossary terms / action steps", f"{len(plain['glossary']['terms'])} / {len(plain['actions']['steps'])}")]:
            f.write(f"| {k} | {v} |\n")
        from readability import blocks as rd_blocks, stats as rd_stats  # noqa: E402
        f.write("\n## Reading level of the resident-facing wording (approximate Flesch-Kincaid grade; scripts/readability.py)\n\n| Block | Words | Grade |\n|---|---:|---:|\n")
        for name, texts in rd_blocks(bundle).items():
            st = rd_stats(texts)
            if st:
                f.write(f"| {name} | {st['words']} | {st['grade']} |\n")
        f.write("\n## Checks\n\n")
        f.write("All checks passed.\n" if not problems else "\n".join(f"- FAILED: {p}" for p in problems) + "\n")
    print(f"wrote {a.out} ({size:,} bytes) and {a.report}")
    for k in ("nine", "nine_firms", "unnamed", "unnamed_dollars", "late", "nobid", "items", "windows"):
        print(f"  {k}: {facts[k]}")
    if problems:
        print("PROBLEMS:"); [print("  -", p) for p in problems]
        sys.exit(1)


if __name__ == "__main__":
    main()
