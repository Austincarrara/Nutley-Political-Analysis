"""Cross-match NJ ELEC contribution records to the Township's payees, award notices and named principals.

usage: elec_crossmatch.py [--raw-search PATH]

Reads (research/)   elec-recipients.csv, elec-contributions-nutley.csv, elec-expenses-nutley.csv   (written by elec_pull.py)
                    vendor-ledger.csv, vendor-awards.csv, award-notices.csv, vendor-owners.csv, staff-roster.csv
Writes (research/)  elec-contributions-nutley.csv   (adds recipient_group, donor_class, employer_class, record link)
                    elec-donor-summary.csv          (who funds each sitting commissioner's committee, by kind of donor)
                    elec-top-donors.csv             (donors of $1,000 or more in total to the five commissioners' committees)
                    elec-vendor-contributions.csv   (a donor whose name or employer matches a Township payee or a named principal)
                    elec-award-windows.csv          (each award made without public bidding, with matched gifts in the year before and after)
                    elec-name-matches.csv           (with --raw-search: statewide gifts by the matched donors, from the name searches)
                    elec-expenses-nutley.csv        (spending reported by the same committees, with a spending category and the committee group)
                    elec-expense-summary.csv        (spending by committee group and category)
                    elec-expense-payees.csv         (payees of the five commissioners' committees, with the Township's own payments to the same name)

What a match is. Names are compared after dropping punctuation and company-form words (Inc, LLC, PC, "and"); two names match when the
remaining words are identical ('exact'), when the shorter name's words are the start of the longer name ('same words, longer name'), or when
each word of the shorter is a near spelling of the longer's ('close spelling'). Both names need two words and twelve letters. A match is two documents that use the same words, not proof that one legal entity wrote both. A person is
matched to a named principal by first and last name; the match counts as 'name and employer' only when the donor's stated employer also matches.

What the timing columns are. N.J.S.A. 19:44A-20.5 (as amended by P.L. 2023, c. 30) bars a municipality from entering a contract worth more
than $17,500 that was not awarded by a fair and open process with a business entity that made a contribution 'reportable by the recipient' to
the candidate committee of anyone serving in elective municipal office when the contract is awarded, in the preceding one-year period, and bars
the same gift during the contract term. This script reports the dates and offsets; it does not decide whether any bar applied. The reporting
threshold was over $300 until the 2023 amendments and is over $200 for gifts after the 2023 primary; the attribution of an owner's gift to the
business (19:44A-20.6) and refunds are facts only counsel and the committees can supply.
"""
import argparse, collections, csv, datetime as dt, difflib, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(HERE, "..", "research")
LINK = "https://www.njelecefilesearch.com/ViewContributorDetails2?cid="

SITTING = {("KELLY", "JOHN"): "Kelly", ("EVANS", "THOMAS"): "Evans", ("TUCCI", "MAURO"): "Tucci",
           ("PETRACCO", "ALPHONSE"): "Petracco", ("SCARPELLI", "JOSEPH"): "Scarpelli"}
SUFFIXES = {"JR", "SR", "II", "III", "IV", "MD", "DMD", "ESQ"}
STOP = {"INC", "INCORPORATED", "LLC", "LLP", "LP", "PC", "PA", "CORP", "CORPORATION", "CO", "COMPANY", "LTD", "THE", "AND", "OF", "ESQ", "ESQS",
        "ESQUIRE", "ESQUIRES", "DBA", "TA", "LAW", "FIRM", "OFFICES", "OFFICE", "ATTORNEYS", "AT"}
LUMP = re.compile(r"UNDER\s*\$?200|LESS THAN\s*\$?\s*(200|300)|\$?200 OR LESS|LUMP SUM|^VARIOUS|^\d+ DAY PRE|OVER DURATION|^DECEMBER \d|DONATIONS LESS|CONTRIBUTORS GIVING", re.I)
TOWNSHIP_EMP = re.compile(r"^(TOWNSHIP OF NUTLEY|TONWSHIP OF NUTLEY|NUTLEY TWP|NUTLEY TOWNSHIP|TWP OF NUTLEY|TOWN OF NUTLEY|NUTLEY (DPW|PD|FD|POLICE|FIRE|PARKS|WATER|LIBRARY))", re.I)
SCHOOL_EMP = re.compile(r"^(NUTLEY (BOE|BOARD OF ED|PUBLIC SCH|SCHOOL)|NUTLEY PUBLIC)", re.I)
PUBLIC_EMP = re.compile(r"POLICE|FIRE DEP|SHERIFF|BOARD OF ED|PUBLIC SCHOOLS|TOWNSHIP OF|CITY OF|BOROUGH|STATE OF|COUNTY OF", re.I)
DONOR_CLASS = {"INDIVIDUAL": "individual", "BUSINESS/CORP": "business entity", "UNION": "union or union PAC", "UNION PAC": "union or union PAC",
               "TRADE ASSOCIATION PAC": "trade, professional or regulated-industry PAC", "PROFESSIONAL PAC": "trade, professional or regulated-industry PAC",
               "PROFESSIONAL/ TRADE ASSOC/ PAC": "trade, professional or regulated-industry PAC", "REGULATED INDUSTRIES PAC": "trade, professional or regulated-industry PAC",
               "IDEOLOGICAL ASSOC/ PAC": "other PAC", "POLITICAL PARTY CMTE": "party committee", "POLITICAL CMTE": "other candidate's committee or fund",
               "CANDIDATE COMMITTEE": "other candidate's committee or fund", "CAMPAIGN FUND": "other candidate's committee or fund"}

# Pairs the automatic rules proposed that, on reading the two records, are not the same payee or person. Each needs a reason.
NOT_SAME = {}


def fnum(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def fdate(s):
    try:
        return dt.date.fromisoformat((s or "")[:10])
    except ValueError:
        return None


def suffix_ok(a, b):
    """'KELLY, JOHN V JR' is not 'KELLY, JOHN V III': two different generational suffixes mean two people."""
    sa = {t for t in re.sub(r"[^A-Z ]", " ", (a or "").upper()).split() if t in SUFFIXES}
    sb = {t for t in re.sub(r"[^A-Z ]", " ", (b or "").upper()).split() if t in SUFFIXES}
    return not sa or not sb or sa == sb


def record_text(r):
    """One line of text for a contribution record, worded the same way in the table and in the snapshot of the ELEC detail record."""
    return (f"ELEC record: {r.get('contributor', '')} ({r.get('contributor_type', '')}, {r.get('contribution_type', '')}), {r.get('city', '')} {r.get('state', '')}; "
            f"employer {r.get('employer', '') or 'none stated'}; occupation {r.get('occupation', '') or 'none stated'}; date {r.get('date', '')}; amount ${fnum(r.get('amount')):,.2f}; "
            f"recipient {r.get('recipient', '')} ({r.get('recipient_office', '')}, election year {r.get('election_year', '')})")


def tokens(s):
    s = (s or "").upper().replace("&", " AND ")
    for pat, rep in ((r"\bL\.?\s?L\.?\s?C\.?(?=\W|$)", " LLC "), (r"\bL\.?\s?L\.?\s?P\.?(?=\W|$)", " LLP "), (r"\bP\.?\s?C\.?(?=\W|$)", " PC "),
                     (r"\bP\.?\s?A\.?(?=\W|$)", " PA "), (r"\bT/A\b", " TA ")):
        s = re.sub(pat, rep, s)
    s = re.sub(r"[^A-Z0-9 ]+", " ", s)
    return [t for t in s.split() if t not in STOP]


def nkey(s):
    return "".join(tokens(s))


def person_key(s):
    """'LAST, FIRST M' or 'First M. Last, Esq.' -> (LAST, FIRST)."""
    s = (s or "").strip()
    if "," in s and not re.search(r",\s*(Esq|PE|PP|AICP|CPA|AIA|CMFO|RMC|MD|DMD|Jr|Sr)\b", s, re.I):
        last, first = s.split(",", 1)
    else:
        s = re.sub(r",.*$", "", s)
        parts = s.split()
        if len(parts) < 2:
            return None
        first, last = " ".join(parts[:-1]), parts[-1]
    last = [t for t in re.sub(r"[^A-Z ]", "", last.upper()).split() if t not in SUFFIXES]
    first = [t for t in re.sub(r"[^A-Z ]", "", first.upper()).split() if t not in SUFFIXES]
    if not last or not first:
        return None
    return (last[-1] if len(last) > 1 and len(last[0]) <= 2 else " ".join(last), first[0])


def tok_near(x, y):
    if x == y:
        return True
    if min(len(x), len(y)) >= 3 and (x.startswith(y) or y.startswith(x)):
        return True
    if min(len(x), len(y)) >= 6 and len(os.path.commonprefix([x, y])) >= max(6, int(0.6 * min(len(x), len(y)))):
        return True
    return min(len(x), len(y)) >= 5 and difflib.SequenceMatcher(None, x, y).ratio() >= 0.85


STRONG = ("exact", "same words, longer name", "close spelling", "reviewed alias")
# Donor names the automatic rules cannot link, with the reason a person reading both records would accept the link.
ALIASES = {"NUTLEYSHOPRITE": ("NUTLEY PARK SHOP RITE", "the donor name leaves out 'Park'; Nutley has one Nutley Park ShopRite and the Township's payee is 'Nutley Park Shop-Rite Inc' (grade C, not verified with the donor)")}


def match_strength(a, b):
    """'exact', 'same words, longer name', 'close spelling' or ''. Needs two or more words and twelve or more letters in the shorter name."""
    ta, tb = tokens(a), tokens(b)
    if not ta or not tb:
        return ""
    if "".join(ta) == "".join(tb):
        return "exact"
    short, long_ = (ta, tb) if len(ta) <= len(tb) else (tb, ta)
    if len(short) < 2 or sum(len(t) for t in short) < 12:
        return ""
    if long_[:len(short)] == short:
        return "same words, longer name"
    if all(tok_near(x, y) for x, y in zip(short, long_)):
        return "close spelling"
    return ""


def parse_term(text):
    """(start, end) dates from the Clerk's or the agenda's term wording, or (None, None)."""
    if not text:
        return None, None
    ds = []
    for m in re.finditer(r"(January|February|March|April|May|June|July|August|September|October|November|December)\s*(\d{1,2}),?\s*(\d{4})", text):
        try:
            ds.append(dt.datetime.strptime(f"{m.group(1)} {m.group(2)} {m.group(3)}", "%B %d %Y").date())
        except ValueError:
            pass
    if len(ds) >= 2:
        return ds[0], ds[1]
    m = re.search(r"One year beginning", text, re.I)
    if m and ds:
        try:
            return ds[0], ds[0].replace(year=ds[0].year + 1) - dt.timedelta(days=1)
        except ValueError:
            return ds[0], None
    m = re.search(r"(20\d\d) Calendar Year", text, re.I)
    if m:
        y = int(m.group(1))
        return dt.date(y, 1, 1), dt.date(y, 12, 31)
    return None, None


def rdr(name):
    return list(csv.DictReader(open(os.path.join(R, name), encoding="utf-8")))


def wr(name, rows, cols):
    with open(os.path.join(R, name), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    print(f"  wrote research/{name}: {len(rows)} rows")


def classify(rows, recips):
    """Add recipient_group, donor_class, employer_class and the record link to each contribution row."""
    for r in rows:
        rk = person_key(r["recipient"])
        if rk in SITTING and r["recipient_office"] == "MUNICIPAL OFFICE":
            r["recipient_group"] = "sitting commissioner: " + SITTING[rk]
        elif r["recipient_office"] == "SCHOOL BOARD":
            r["recipient_group"] = "school board candidate"
        elif r["recipient_office"] == "JOINT CANDIDATES CMTE":
            r["recipient_group"] = "joint candidates committee"
        elif r["recipient_office"] == "MUNICIPAL OFFICE":
            r["recipient_group"] = "other municipal candidate"
        else:
            r["recipient_group"] = "other committee"
        ck = person_key(r["contributor"]) if r["contributor_type"] == "INDIVIDUAL" else None
        if LUMP.search(r["contributor"] or "") and r["contributor_type"] in ("MISC/ OTHER", "NOT PROVIDED"):
            dc = "lump sum of small gifts"
        elif ck and rk and ck == rk and suffix_ok(r["contributor"], r["recipient"]):
            dc = "the candidate (same name as recipient)"
        elif r["contributor_type"] in DONOR_CLASS:
            dc = DONOR_CLASS[r["contributor_type"]]
        elif r["contributor_type"] in ("NOT PROVIDED", "MISC/ OTHER"):
            dc = "type not stated"
        else:
            dc = r["contributor_type"].lower()
        r["donor_class"] = dc
        emp = (r.get("employer") or "").strip()
        if r["contributor_type"] != "INDIVIDUAL" or not emp:
            r["employer_class"] = ""
        elif TOWNSHIP_EMP.search(emp):
            r["employer_class"] = "Township of Nutley (as the donor reported it)"
        elif SCHOOL_EMP.search(emp):
            r["employer_class"] = "Nutley schools (as the donor reported it)"
        elif PUBLIC_EMP.search(emp):
            r["employer_class"] = "other public employer"
        elif re.match(r"^(RETIRED|NONE|N/?A|SELF|SELF[- ]EMPLOYED|HOMEMAKER|UNEMPLOYED)\b", emp, re.I):
            r["employer_class"] = "retired, self-employed or none"
        else:
            r["employer_class"] = "private employer"
        r["record_link"] = LINK + r["contrib_id"]
        r["amount_num"] = fnum(r["amount"])
    return rows


def donor_key(r):
    if r["contributor_type"] == "INDIVIDUAL":
        pk = person_key(r["contributor"])
        return "P:" + " ".join(pk) if pk else "P:" + r["contributor"].upper()
    return "B:" + (nkey(r["contributor"]) or r["contributor"].upper())


def summaries(rows):
    """Donor summary per recipient group and class; top donors to the five commissioners."""
    cols = ["recipient_group", "donor_class", "rows", "dollars", "distinct_donors", "share_of_group_dollars"]
    agg = collections.defaultdict(lambda: [0, 0.0, set()])
    tot = collections.defaultdict(float)
    for r in rows:
        k = (r["recipient_group"], r["donor_class"])
        agg[k][0] += 1; agg[k][1] += r["amount_num"]; agg[k][2].add(donor_key(r))
        tot[r["recipient_group"]] += r["amount_num"]
    out = [{"recipient_group": g, "donor_class": c, "rows": v[0], "dollars": f"{v[1]:.2f}", "distinct_donors": len(v[2]),
            "share_of_group_dollars": f"{v[1] / tot[g]:.3f}" if tot[g] else ""} for (g, c), v in sorted(agg.items(), key=lambda kv: (kv[0][0], -kv[1][1]))]
    wr("elec-donor-summary.csv", out, cols)
    top = collections.defaultdict(lambda: {"rows": 0, "dollars": 0.0, "names": collections.Counter(), "recips": collections.Counter(), "first": "9", "last": "0", "cls": "", "emp": collections.Counter(), "city": collections.Counter()})
    for r in rows:
        if not r["recipient_group"].startswith("sitting commissioner") or r["donor_class"] in ("lump sum of small gifts", "the candidate (same name as recipient)"):
            continue
        t = top[donor_key(r)]
        t["rows"] += 1; t["dollars"] += r["amount_num"]; t["names"][r["contributor"]] += 1
        t["recips"][r["recipient_group"].split(": ")[1]] += r["amount_num"]; t["cls"] = r["donor_class"]
        if r["date"]:
            t["first"] = min(t["first"], r["date"]); t["last"] = max(t["last"], r["date"])
        if r["employer"]:
            t["emp"][r["employer"]] += 1
        t["city"][r["city"]] += 1
    tcols = ["donor", "donor_class", "rows", "dollars", "first_gift", "last_gift", "by_recipient", "employer_as_reported", "city"]
    tout = []
    for k, t in sorted(top.items(), key=lambda kv: -kv[1]["dollars"]):
        if t["dollars"] < 1000:
            continue
        tout.append({"donor": t["names"].most_common(1)[0][0], "donor_class": t["cls"], "rows": t["rows"], "dollars": f"{t['dollars']:.2f}", "first_gift": t["first"], "last_gift": t["last"],
                     "by_recipient": "; ".join(f"{n} ${v:,.0f}" for n, v in t["recips"].most_common()), "employer_as_reported": t["emp"].most_common(1)[0][0] if t["emp"] else "",
                     "city": t["city"].most_common(1)[0][0]})
    wr("elec-top-donors.csv", tout, tcols)


def township_names():
    """Name universe from the Township's side: business payees in the bill lists and awardees in the Clerk's notices."""
    names = {}
    for r in rdr("vendor-ledger.csv"):
        if r["payee_kind"] != "supplier or service provider":
            continue
        for v in [r["payee"]] + [x.strip() for x in (r["variants"] or "").split(";") if x.strip()]:
            names.setdefault(nkey(v), (r["payee"], "bill-list payee", r["total"], r["first"], r["last"]))
    for n in rdr("award-notices.csv"):
        a = n["awardee"]
        for part in [a] + ([p for p in re.split(r"\s+of\s+", a, maxsplit=1)[1:]] if re.search(r"\sof\s", a) else []):
            if nkey(part):
                names.setdefault(nkey(part), (part, "Clerk's notice awardee", "", "", ""))
    return names


def principals():
    """People the Township's own records name in connection with a vendor or deal party, one entry per person."""
    by = {}
    for o in rdr("vendor-owners.csv"):
        pk = person_key(o["person"]) if o["person"] and not o["person"].startswith("(") else None
        if pk:
            e = by.setdefault(pk, {"person": o["person"], "entities": [], "ids": []})
            e["entities"].append(o["entity"].split("(")[0].strip()); e["ids"].append(o["owner_id"])
    return by


NOTES = {("CAFONE", "DENISE"): "the donor's city is the town the Clerk's notices give for the awardee 'Denise D. Cafone of Dynamic Municipal Consulting, LLC'; the donor's stated employer is a different company (Cafone Contractors)",
         ("DIBIASI", "THOMAS"): "attorney who appeared for the applicants at the Aug 27, 2025 Planning Board hearing on 777-789 Bloomfield (O010); the donor's employer is given as a law firm, not the applicants",
         ("TUCCI", "GERARD"): "named in the Township's records as the applicants' representative and an owner (O002, O003); the commissioner said a brother is one of the investors (O008)"}


def find_matches(rows):
    names = township_names()
    keys = list(names)
    pr = principals()
    pairs = []  # (row, township name tuple, basis, strength, note)
    for r in rows:
        if r["donor_class"] in ("lump sum of small gifts", "the candidate (same name as recipient)"):
            continue
        if r["contributor_type"] == "INDIVIDUAL":
            emp = (r["employer"] or "").strip()
            if emp and not (TOWNSHIP_EMP.search(emp) or SCHOOL_EMP.search(emp) or PUBLIC_EMP.search(emp)) and len(tokens(emp)) >= 2:
                for k in keys:
                    s = match_strength(emp, names[k][0])
                    if s:
                        pairs.append((r, names[k], "donor's stated employer", s, ""))
            ck = person_key(r["contributor"])
            if ck in pr:
                e = pr[ck]
                emp_ok = bool(emp and any(match_strength(emp, ent) for ent in e["entities"]))
                pairs.append((r, (e["person"] + " — " + "; ".join(dict.fromkeys(e["entities"]))[:90], "named in Township records " + "/".join(e["ids"]), "", "", ""),
                              "donor's name = a person named in the Township's records", "name and employer" if emp_ok else "name only", NOTES.get(ck, "")))
        else:
            ek = nkey(r["contributor"])
            if ek in ALIASES:
                tn = [names[k] for k in keys if match_strength(ALIASES[ek][0], names[k][0]) == "exact"]
                if tn:
                    pairs.append((r, tn[0], "donor's name", "reviewed alias", ALIASES[ek][1]))
                    continue
            for k in keys:
                s = match_strength(r["contributor"], names[k][0])
                if s:
                    pairs.append((r, names[k], "donor's name", s, ""))
    # one row per gift and basis: the strongest spelling match wins (a bill-list payee over a notice awardee), the other Township spellings go in a column
    rank = {"exact": 0, "name and employer": 0, "reviewed alias": 1, "same words, longer name": 2, "close spelling": 3, "name only": 4}
    best = {}
    for r, tn, basis, s, note in pairs:
        if (r["contrib_id"], tn[0]) in NOT_SAME:
            continue
        k = (r["contrib_id"], basis)
        cand = (rank.get(s, 5), 0 if tn[1] == "bill-list payee" else 1, tn[0])
        if k not in best:
            best[k] = [cand, (r, tn, basis, s, note), set()]
        elif cand < best[k][0]:
            best[k][2].add(best[k][1][1][0]); best[k][0], best[k][1] = cand, (r, tn, basis, s, note)
        else:
            best[k][2].add(tn[0])
    keep = []
    for cand, (r, tn, basis, s, note), others in best.values():
        others.discard(tn[0])
        keep.append((r, tn, basis, s, (note + "; " if note else "") + ("other Township spellings of the name: " + "; ".join(sorted(others)) if others else "")))
    return keep


def award_universe():
    aw = rdr("vendor-awards.csv")
    notices = {n["notice_id"]: n for n in rdr("award-notices.csv")}
    out = []
    for a in aw:
        if not a["award_type"].startswith(("non-fair", "professional services", "sole source", "extraordinary")):
            continue
        if a["action_kind"] == "change order":
            continue
        n = notices.get(a["notice_id"]) if a["notice_id"] else None
        names = [x.strip() for x in a["ledger_payees"].split("|") if x.strip()]
        # the ledger link is generous (every 'Law Firm of ...' payee can attach to a legal award); keep the payees whose words the award title actually uses
        ttoks = set(tokens(a["title"]))
        close = [x for x in names if len(set(tokens(x)) - ttoks) <= (1 if len(tokens(x)) >= 3 else 0)]
        names = close or names
        if n:
            names.append(n["awardee"])
        tm = re.search(r"(?:Term(?: of contract)?|Effective)[:\s]+([^/]+)", a["title"], re.I)
        term_text = (n["term"] if n and n["term"] else "") or (tm.group(1) if tm else "")
        ts, te = parse_term(term_text)
        a = dict(a, names=names, term_text=term_text.strip(), term_start=ts, term_end=te, date=fdate(a["meeting_date"]),
                 notice_term=(n["term"] if n else ""), amount_num=fnum(a["amount"]))
        out.append(a)
    return out


def vendor_contribution_rows(pairs, awards, payments):
    out = []
    for r, tn, basis, strength, note in pairs:
        d = fdate(r["date"])
        related = []
        for a in awards:
            if any(match_strength(tn[0].split(" — ")[0], x) in STRONG for x in a["names"]):
                related.append(a)
        row = {"contrib_id": r["contrib_id"], "record_link": r["record_link"], "recipient": r["recipient"], "recipient_group": r["recipient_group"], "date": r["date"],
               "amount": r["amount"], "donor_as_filed": r["contributor"], "donor_type": r["contributor_type"], "donor_city": r["city"], "donor_employer": r["employer"],
               "donor_occupation": r["occupation"], "township_name_matched": tn[0], "township_name_source": tn[1], "match_basis": basis, "match_strength": strength,
               "township_paid_total": tn[2], "township_paid_first": tn[3], "township_paid_last": tn[4], "note": note, "record_text": record_text(r)}
        pk = tn[0].split(" — ")[0]
        pay = payments.get(nkey(pk), [])
        if d and pay:
            before = sum(p[1] for p in pay if 0 <= (d - p[0]).days <= 365)
            after = sum(p[1] for p in pay if 0 < (p[0] - d).days <= 365)
            row["township_paid_12m_before_gift"] = f"{before:.2f}"
            row["township_paid_12m_after_gift"] = f"{after:.2f}"
        rel = []
        for a in sorted(related, key=lambda a: a["meeting_date"]):
            if not (a["date"] and d):
                continue
            off = (a["date"] - d).days  # positive: award after the gift
            in_term = bool(a["term_start"] and a["term_end"] and a["term_start"] <= d <= a["term_end"])
            if -365 <= off <= 365 or in_term:
                rel.append(f"{a['number']} {a['meeting_date']} ({a['award_type']}, {a['action_kind']}, stated ${a['amount_num']:,.0f}): "
                           + (f"gift {off} days before the award" if off > 0 else f"gift {-off} days after the award" if off < 0 else "same day")
                           + ("; gift falls inside the stated term" if in_term else ""))
        row["awards_within_a_year_or_term"] = " | ".join(rel)
        out.append(row)
    return out


def award_window_rows(awards, contribs):
    """One row per award made without public bidding: name-matched gifts to sitting commissioners' committees in the 12 months before and 12 months after."""
    sit = [c for c in contribs if c["recipient_group"].startswith("sitting commissioner") and c["donor_class"] not in ("lump sum of small gifts", "the candidate (same name as recipient)")]
    out = []
    seen = set()
    for a in sorted(awards, key=lambda a: a["meeting_date"]):
        key = (a["number"], a["meeting_date"])
        if key in seen:
            continue
        seen.add(key)
        if not a["date"]:
            continue
        before, after, during = [], [], []
        for c in sit:
            cd = fdate(c["date"])
            if not cd:
                continue
            via = ""
            for nm in a["names"]:
                s = match_strength(c["contributor"], nm)
                if s in STRONG:
                    via = f"{nm} ({s})"; break
            if not via and c["contributor_type"] == "INDIVIDUAL" and c["employer"]:
                for nm in a["names"]:
                    s = match_strength(c["employer"], nm)
                    if s in STRONG:
                        via = f"employer {c['employer']} ~ {nm} ({s})"; break
            if not via:
                continue
            off = (a["date"] - cd).days
            tag = f"{c['contributor']} ${c['amount']} to {c['recipient'].split(',')[0]} on {c['date']} [{c['contrib_id']}]"
            if 0 <= off <= 365:
                before.append(tag)
            elif -365 <= off < 0:
                after.append(tag)
            if a["term_start"] and a["term_end"] and a["term_start"] <= cd <= a["term_end"] and tag not in before:
                during.append(tag)
        out.append({"meeting_date": a["meeting_date"], "number": a["number"], "sponsor": a["sponsor"], "department": a["department"], "action_kind": a["action_kind"],
                    "process_as_labelled": a["award_type"], "process_source": a.get("award_type_source", ""), "stated_amount": a["amount"],
                    "over_17500": "yes" if a["amount_num"] > 17500 else ("no" if a["amount_num"] else "amount not stated"), "awardee_names": " | ".join(dict.fromkeys(a["names"])),
                    "term_wording": a["term_text"], "gifts_in_12_months_before": len(before), "gifts_before_detail": " ; ".join(before),
                    "gifts_in_12_months_after": len(after), "gifts_after_detail": " ; ".join(after), "gifts_inside_stated_term": len(during), "gifts_term_detail": " ; ".join(during),
                    "agenda_url": a["agenda_url"], "document_url": a["document_url"]})
    return out


def load_payments():
    pay = collections.defaultdict(list)
    for p in rdr("payments.csv"):
        d = fdate(p["meeting_date"])
        if d:
            pay[nkey(p["vendor"])].append((d, fnum(p["amount"])))
    return pay


def statewide(raw, matched_names, matched_people):
    """Rows from the statewide name searches that strictly match a donor already matched to the Township."""
    out = []
    for r in csv.DictReader(open(raw, encoding="utf-8")):
        keep = ""
        if r["contributor_type"] != "INDIVIDUAL":
            for n in matched_names:
                if match_strength(r["contributor"], n) in STRONG:
                    keep = n; break
        else:
            pk = person_key(r["contributor"])
            for p, emp in matched_people:
                if pk == p and r["employer"] and match_strength(r["employer"], emp):
                    keep = " ".join(p); break
        if keep:
            loc = (r["recipient_location"] or "").upper()
            r["recipient_scope"] = "Nutley committee" if "NUTLEY" in loc else ("Essex County or its municipalities" if "ESSEX" in loc else "elsewhere in New Jersey")
            r["matched_to"] = keep
            r["record_link"] = LINK + r["contrib_id"]
            out.append(r)
    return out


CATEGORY = [("bank fees", r"BANK|SERVICE CHARGE|\bFEES?\b.*(ACCT|ACCOUNT)"),
            ("transfers, loan repayments and reimbursements to the candidate", r"LOAN|TRANSFER|REIMBURS|NEXT ELECTION|REFUND"),
            ("charitable gifts, sponsorships and event tickets", r"CONTRIBUTION|CHARIT|TICKET|DONATION|SPONSOR|JOURNAL|PARADE|GOLF"),
            ("fundraising events (food, hall, entertainment)", r"FUNDRAIS(ING)? ?(FOOD|ENTERTAIN|RENTAL|EVENT|EXPENSE|SUPPL)|FOOD AND BEV|ELECTION NIGHT|CAMPAIGN FUNDRAISER|CATER|STAFF"),
            ("printing, mail and postage", r"PRINT|MAIL|POSTAGE|PO BOX|POSTAL|LITERATURE"),
            ("media and advertising", r"MEDIA|ADVERT|WEBSITE|SIGN|PRODUCTION|NEWSPAPER|RADIO|SOCIAL|ONLINE|GOOGLE|DIGITAL"),
            ("consulting, polling, legal and compliance", r"CONSULT|POLL|RESEARCH|LEGAL|ACCOUNT|COMPLIANCE|ATTORNEY|STAFF SALAR|PAYROLL"),
            ("office, rent and supplies", r"OFFICE|RENT|SUPPLIES|TELEPHONE|PHONE|EQUIPMENT")]
POSTAL = re.compile(r"\bU\.?\s?S\.?\s?(POST|POSTAL|POSTMASTER)|UNITED STATES POST|NUTLEY POST OFFICE", re.I)


def expense_category(desc, payee, committee):
    d = (desc or "").upper()
    pk = person_key(payee) or person_key(", ".join(reversed((payee or "").split(None, 1))) if payee else "")
    ck = person_key(committee)
    if ck and (pk == ck or (payee or "").upper().replace(" ", "").startswith(ck[0] + ck[1])):
        return "transfers, loan repayments and reimbursements to the candidate"
    if re.search(r"RE-?ELECT|COMMITTEE TO|FRIENDS OF|ELECTION FUND", (payee or "").upper()) and ck and ck[0] in (payee or "").upper():
        return "transfers, loan repayments and reimbursements to the candidate"
    for name, rx in CATEGORY:
        if re.search(rx, d):
            return name
    return "other or no description"


def payee_group(name):
    n = (name or "").upper()
    if POSTAL.search(n):
        return "U.S. POSTAL SERVICE"
    return re.sub(r"\s+", " ", re.sub(r"[^A-Z0-9&' ]", " ", n)).strip()


def expense_rows(exp, township):
    out = []
    for i, r in enumerate(exp, 1):
        rk = person_key(r["committee"])
        if rk in SITTING and "MUNICIPAL" in (next((x["office"] for x in recips_by_id.get(r["committee_entity_s"], [])), "MUNICIPAL OFFICE")):
            g = "sitting commissioner: " + SITTING[rk]
        else:
            g = "other committee or candidate"
        r["committee_group"] = g
        r["category"] = expense_category(r["description"], r["payee"], r["committee"])
        r["amount_num"] = fnum(r["amount"])
        r["expense_ref"] = f"X{i:05d}"
        r["note"] = "check date is after the date this data was pulled; probably a typing error in the filing" if (r["date"] or "") > "2026-10-24" else ""
    return exp


recips_by_id = {}


def expense_summary(exp):
    cols = ["committee_group", "category", "rows", "dollars", "share_of_group_dollars"]
    agg = collections.defaultdict(lambda: [0, 0.0]); tot = collections.defaultdict(float)
    for r in exp:
        k = (r["committee_group"], r["category"]); agg[k][0] += 1; agg[k][1] += r["amount_num"]; tot[r["committee_group"]] += r["amount_num"]
    out = [{"committee_group": g, "category": c, "rows": v[0], "dollars": f"{v[1]:.2f}", "share_of_group_dollars": f"{v[1] / tot[g]:.3f}" if tot[g] else ""}
           for (g, c), v in sorted(agg.items(), key=lambda kv: (kv[0][0], -kv[1][1]))]
    wr("elec-expense-summary.csv", out, cols)


def expense_payees(exp, township):
    """Payees of the five commissioners' committees, grouped by spelling, with the Township's own payments to the same name."""
    sit = [r for r in exp if r["committee_group"].startswith("sitting commissioner") and r["category"] not in ("bank fees", "transfers, loan repayments and reimbursements to the candidate")]
    groups = collections.defaultdict(lambda: {"names": collections.Counter(), "rows": 0, "dollars": 0.0, "by": collections.Counter(), "cats": collections.Counter(), "first": "9", "last": "0"})
    keys = []
    for r in sit:
        k = nkey(payee_group(r["payee"])) or payee_group(r["payee"])
        near = next((x for x in keys if x == k or (min(len(x), len(k)) >= 8 and difflib.SequenceMatcher(None, x, k).ratio() >= 0.9)), None)
        if near is None:
            keys.append(k); near = k
        g = groups[near]
        g["names"][payee_group(r["payee"])] += 1; g["rows"] += 1; g["dollars"] += r["amount_num"]; g["by"][r["committee_group"].split(": ")[1]] += r["amount_num"]; g["cats"][r["category"]] += r["amount_num"]
        if r["date"]:
            g["first"] = min(g["first"], r["date"]); g["last"] = max(g["last"], r["date"])
    cols = ["payee", "other_spellings", "rows", "dollars", "by_committee", "main_category", "first_check", "last_check", "township_payee_matched", "township_paid_total", "township_first_payment", "township_last_payment"]
    out = []
    names_t = township
    for k, g in sorted(groups.items(), key=lambda kv: -kv[1]["dollars"]):
        spell = [n for n, _ in g["names"].most_common()]
        tm = None
        for sp in spell:
            for tk, tv in names_t.items():
                if match_strength(sp, tv[0]) in STRONG and tv[1] == "bill-list payee":
                    tm = tv; break
            if tm:
                break
        if g["dollars"] < 1000 and not tm:
            continue
        out.append({"payee": spell[0], "other_spellings": "; ".join(spell[1:6]), "rows": g["rows"], "dollars": f"{g['dollars']:.2f}", "by_committee": "; ".join(f"{n} ${v:,.0f}" for n, v in g["by"].most_common()),
                    "main_category": g["cats"].most_common(1)[0][0], "first_check": g["first"], "last_check": g["last"], "township_payee_matched": tm[0] if tm else "",
                    "township_paid_total": tm[2] if tm else "", "township_first_payment": tm[3] if tm else "", "township_last_payment": tm[4] if tm else ""})
    wr("elec-expense-payees.csv", out, cols)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw-search", help="raw output of elec_pull.py search (kept outside the repository)")
    a = ap.parse_args()
    rows = rdr("elec-contributions-nutley.csv")
    recips = rdr("elec-recipients.csv")
    classify(rows, recips)
    ccols = ["recipient_entity_s", "recipient", "recipient_group", "recipient_office", "election_year", "contributor", "contributor_type", "donor_class", "contribution_type", "date",
             "amount", "city", "state", "employer", "employer_class", "occupation", "contrib_id", "record_link"]
    wr("elec-contributions-nutley.csv", rows, ccols)
    summaries(rows)
    for rc in recips:
        recips_by_id.setdefault(rc["entity_s"], []).append(rc)
    exp = expense_rows(rdr("elec-expenses-nutley.csv"), None)
    ecols = ["expense_ref", "committee_entity_s", "committee", "committee_group", "election_year", "payee", "payee_type", "description", "category", "check_num", "date", "amount",
             "payee_city", "payee_state", "note"]
    wr("elec-expenses-nutley.csv", exp, ecols)
    expense_summary(exp)
    expense_payees(exp, township_names())
    pairs = find_matches(rows)
    awards = award_universe()
    pay = load_payments()
    vc = vendor_contribution_rows(pairs, awards, pay)
    vcols = ["contrib_id", "record_link", "recipient", "recipient_group", "date", "amount", "donor_as_filed", "donor_type", "donor_city", "donor_employer", "donor_occupation",
             "township_name_matched", "township_name_source", "match_basis", "match_strength", "township_paid_total", "township_paid_first", "township_paid_last",
             "township_paid_12m_before_gift", "township_paid_12m_after_gift", "awards_within_a_year_or_term", "note", "record_text"]
    vc.sort(key=lambda r: (r["township_name_matched"], r["date"]))
    wr("elec-vendor-contributions.csv", vc, vcols)
    aw = award_window_rows(awards, rows)
    acols = ["meeting_date", "number", "sponsor", "department", "action_kind", "process_as_labelled", "process_source", "stated_amount", "over_17500", "awardee_names", "term_wording",
             "gifts_in_12_months_before", "gifts_before_detail", "gifts_in_12_months_after", "gifts_after_detail", "gifts_inside_stated_term", "gifts_term_detail", "agenda_url", "document_url"]
    wr("elec-award-windows.csv", aw, acols)
    n_all = len(aw)
    n_before = sum(1 for r in aw if r["gifts_in_12_months_before"])
    n_big = sum(1 for r in aw if r["over_17500"] == "yes")
    n_big_before = sum(1 for r in aw if r["over_17500"] == "yes" and r["gifts_in_12_months_before"])
    print(f"awards without public bidding (non-fair-and-open, sole source, professional services): {n_all}; over $17,500: {n_big}")
    print(f"  with a name-matched gift to a sitting commissioner's committee in the 12 months before: {n_before} (over $17,500: {n_big_before})")
    if a.raw_search:
        names = sorted({r["township_name_matched"].split(" — ")[0] for r in vc if r["match_basis"] == "donor's name"} | {r["donor_as_filed"] for r in vc if r["match_basis"] == "donor's name"})
        people = sorted({(person_key(r["donor_as_filed"]), r["donor_employer"]) for r in vc if r["donor_type"] == "INDIVIDUAL" and r["donor_employer"] and person_key(r["donor_as_filed"])})
        sw = statewide(a.raw_search, names, people)
        scols = ["search_id", "search_query", "matched_to", "recipient_scope", "recipient_entity_s", "recipient", "recipient_location", "recipient_office", "election_year", "contributor",
                 "contributor_type", "contribution_type", "date", "amount", "city", "state", "employer", "occupation", "contrib_id", "record_link"]
        sw.sort(key=lambda r: (r["matched_to"], r["date"]))
        wr("elec-name-matches.csv", sw, scols)


if __name__ == "__main__":
    main()
