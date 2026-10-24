"""Turn the Township's meeting files into catalogs of official actions.

Usage: python3 -I parse_actions.py WORK_DIR OUT_DIR

Reads WORK_DIR/scout/meeting_files.csv and the meeting-file cache in
WORK_DIR/mcache (built by fetch_sources.py), and writes:

  OUT_DIR/actions.csv      one row per Board of Commissioners resolution or
                           ordinance stage, merged from three sources: the
                           agenda (sponsor and one-line title), the
                           resolution packet (full text) and the ordinance
                           PDF (introducer, introduction and hearing dates)
  OUT_DIR/payments.csv     every bill-list line: meeting date, PO, vendor,
                           department column and amount
  OUT_DIR/vendor_totals.csv  bill-list totals per vendor (names normalized),
                           by year and department, payroll and pass-through
                           accounts (school taxes, health benefits) included
  OUT_DIR/abstentions.csv  every abstention, recusal or "not voting" in the
                           Board's verbatim minutes, with the motion context
  OUT_DIR/board_files.csv  agendas, minutes and resolutions of the other
                           boards, with the applicants, addresses and
                           block/lot numbers mentioned in each

Titles and full text are the Township's own words. The `category` column is
a keyword classification for filtering and is not part of the record.
"""
import csv
import json
import os
import re
import subprocess
import sys
from collections import defaultdict

# Each commissioner has directed the same department since the 2020 election.
DEPARTMENTS = {
    "kelly": "Public Affairs & Health",
    "evans": "Revenue & Finance",
    "petracco": "Public Safety",
    "scarpelli": "Public Works",
    "tucci": "Parks & Public Property",
}

CATEGORIES = [  # first match wins; order matters
    ("ceremonial", r"\b(recogni[sz]e|proclaim|proclamation|honou?r|celebrat|congratulat|in memory|memoriam|awareness|heritage month|observe)\b"),
    ("raffle or license", r"\b(raffle|bingo|liquor|license|licence|alcoholic beverage|food truck|vendor permit)\b"),
    ("refund or tax adjustment", r"\b(refund|overpayment|redemption|tax sale certificate|cancel(?:lation)? of (?:taxes|tax)|tax appeal|added assessment|senior citizen|veteran.{0,20}deduction)\b"),
    ("change order", r"\bchange order\b"),
    ("PILOT or redevelopment", r"\b(redevelop\w*|pilot|financial agreement|tax abatement|long.term tax exemption|area in need|in need of (?:re)?development|payment in lieu)\b"),
    ("bond or debt", r"\b(bond ordinance|bonds?\b|notes?\b.{0,20}(?:sale|issu)|debt|indebtedness|capital improvement fund)"),
    ("property or lease", r"\b(lease|acquisition|acquire|purchase of (?:property|real)|conveyance|easement|deed|sale of (?:township|surplus|property)|surplus (?:vehicle|property|equipment)|block \d+.{0,15}lot)\b"),
    ("budget", r"\b(budget|appropriation|reserve|transfer|insertion of|chapter 159|cap bank|surplus)\b"),
    ("shared service", r"\b(shared service|interlocal|inter-local|cooperative pricing|co-?op\b|joint insurance|county of essex agreement)\b"),
    ("grant", r"\b(grant|cdbg|community development block|application for funding|funding application|arpa|american rescue)\b"),
    ("bid authorization", r"\b(advertise for (?:sealed )?bids|receive bids|request for (?:proposals|qualifications)|rfp|rfq)\b"),
    ("contract or purchase", r"\b(contract|award|agreement|retain|professional services|purchase|not to exceed|state contract|services of|engage|hire the firm)\b"),
    ("appointment or personnel", r"\b(appoint|reappoint|hire|hiring|promot|salary|salaries|stipend|employee|sick (?:leave|days)|leave of absence|retire|resign|personnel|position of)\b"),
    ("land use or zoning", r"\b(zoning|land use|master plan|planning board|historic|site plan|subdivision)\b"),
    ("traffic or code", r"\b(parking|traffic|handicapped|speed|stop sign|code of the township|chapter \d+)\b"),
]

MONTHS = "January February March April May June July August September October November December".split()


def categorize(text):
    t = text.lower()
    for name, rx in CATEGORIES:
        if re.search(rx, t):
            return name
    return "other"


def iso(date_text):
    m = re.search(r"(%s)\s+(\d{1,2}),?\s+(\d{4})" % "|".join(MONTHS), date_text, re.I)
    if not m:
        return ""
    month = [x.lower() for x in MONTHS].index(m.group(1).lower()) + 1
    return f"{m.group(3)}-{month:02d}-{int(m.group(2)):02d}"


def money(text):
    return [float(x.replace(",", "")) for x in re.findall(r"\$\s?([\d,]+(?:\.\d{2})?)", text)
            if x.replace(",", "").replace(".", "").isdigit()]


SURNAME_STEMS = {"kelly": "kelly", "evans": "evans", "petracc": "petracco",
                 "scarpel": "scarpelli", "tucci": "tucci"}


def sponsor_key(name):
    # Signature lines in scanned packets come through OCR as "C_O_Mm_ 1_· S_Si_On_E_R ..."
    low = re.sub(r"[^a-z]", "", name.lower())
    return next((v for k, v in SURNAME_STEMS.items() if k in low), "")


def clean(text):
    text = " ".join(text.split())
    text = re.sub(r"Agenda\s*[–-]\s*\w+day,\s+\w+\s+\d{1,2},\s+\d{4}\s+Page\s*\|?\s*\d+(\s+[A-Z/]+/\d{2})?", " ", text)
    return " ".join(text.split())


def load(work):
    meta = list(csv.DictReader(open(os.path.join(work, "scout", "meeting_files.csv"))))
    index = json.load(open(os.path.join(work, "mcache", "index.json")))
    for m in meta:
        e = index.get(m["url"])
        m["key"] = e["key"] if e else ""
        m["verdict"] = e["verdict"] if e else "not fetched"
    return meta


def text_of(work, m):
    path = os.path.join(work, "mcache", m["key"] + ".txt")
    return open(path, errors="replace").read() if m["key"] and os.path.exists(path) else ""


def layout_text(work, m):
    path = os.path.join(work, "mcache", m["key"] + ".bin")
    try:
        return subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True,
                              text=True, timeout=120).stdout
    except Exception:
        return ""


# ---------------------------------------------------------------- agendas

SPONSOR_RX = re.compile(r"(?:(Deputy Mayor|Mayor|Commissioner)\s+((?:Dr\.\s+)?[A-Z][A-Za-z.]*(?:\s+[A-Z]\.)?(?:\s+[A-Z][A-Za-z'.]+){0,3}?)(?:,?\s+(?:III|Jr\.?))?)\s*:\s*\((\d*)\)")


def parse_agenda(text):
    """Yield (kind, number, sponsor, title, stage) from one agenda."""
    t = clean(text)
    out = []
    end = re.search(r"MEETING OPEN TO THE PUBLIC|ADJOURNMENT", t)
    t = t[:end.start()] if end else t
    sec = {}
    for name, rx in (("intro", r"ORDINANCE\s*\(?S?\)?\s*INTRODUCTION"),
                     ("hearing", r"ORDINANCE\s*\(?S?\)?\s*ON SECOND READING"),
                     ("res", r"RESOLUTIONS\s*:")):
        m = re.search(rx, t)
        if m:
            sec[name] = m.start()
    bounds = sorted(sec.items(), key=lambda x: x[1])
    for i, (name, start) in enumerate(bounds):
        stop = bounds[i + 1][1] if i + 1 < len(bounds) else len(t)
        body = t[start:stop]
        heads = list(SPONSOR_RX.finditer(body))
        if name in ("intro", "hearing"):
            # Newer agendas: "COMMISSIONER X / ORDINANCE NO. 3511 AN ORDINANCE ..." or
            # "ORDINANCE NO. 3547 / COMMISSIONER MAURO G. TUCCI AN ORDINANCE ..."
            chunks = re.split(r"(ORDINANCE\s+NO\.?\s*\d{4})", body)
            for k in range(1, len(chunks), 2):
                number = re.search(r"\d{4}", chunks[k]).group()
                before, after = chunks[k - 1], chunks[k + 1]
                lead = re.search(r"((?:COMMISSIONER|MAYOR|DEPUTY MAYOR)\s+[A-Z][A-Z.\s,]+?)\s*/\s*$", before)
                follow = re.match(r"\s*/\s*((?:COMMISSIONER|MAYOR|DEPUTY MAYOR)\s+[A-Z][A-Z.,]*(?:\s+[A-Z][A-Z.,]*){0,3}?(?:,?\s+III)?)(?=\s+(?:AN|A|BOND|ORDINANCE)\b)", after)
                sponsor = (lead.group(1) if lead else "") or (follow.group(1) if follow else "")
                title = after[follow.end():] if follow else after
                title = re.sub(r"^\s*/?\s*", "", title)
                title = re.split(r"\((?:PUBLIC HEARING|INTRODUCED)[^)]*\)", title)[0]
                title = re.sub(r"\s*(?:COMMISSIONER|MAYOR|DEPUTY MAYOR)\s+[A-Z][A-Z.\s,]+?\s*/\s*$", "", title)
                title = re.sub(r"^(?:/\s*)?(?:COMMISSIONER|MAYOR|DEPUTY MAYOR)\s+[A-Z][A-Z.\s,]*?ON BEHALF OF THE BOARD OF COMMISSIONERS\s*", "", title)
                out.append(("ordinance", number, sponsor.strip(), title.strip()[:600],
                            "introduced" if name == "intro" else "second reading"))
            # Older agendas: "Commissioner X: (1) No. 3466/ title"
            for j, h in enumerate(heads):
                seg = body[h.end(): heads[j + 1].start() if j + 1 < len(heads) else len(body)]
                for m in re.finditer(r"No\.\s*(\d{4})\s*/\s*(.*?)(?=No\.\s*\d{4}\s*/|$)", seg, re.S):
                    out.append(("ordinance", m.group(1), f"{h.group(1)} {h.group(2)}", m.group(2).strip()[:600],
                                "introduced" if name == "intro" else "second reading"))
        else:
            for j, h in enumerate(heads):
                seg = body[h.end(): heads[j + 1].start() if j + 1 < len(heads) else len(body)]
                for m in re.finditer(r"No\.\s*(\d{1,3})\s?-\s?(\d{2})\s*/\s*(.*?)(?=No\.\s*\d{1,3}\s?-\s?\d{2}\s*/|$)", seg, re.S):
                    out.append(("resolution", f"{int(m.group(1))}-{m.group(2)}", f"{h.group(1)} {h.group(2)}", m.group(3).strip()[:600], "on agenda"))
    return out


# ------------------------------------------------------- resolution packets

def parse_packet(text):
    """Split a resolution packet into resolutions: number -> dict."""
    t = " ".join(text.replace("\f", " ").split())
    parts = re.split(r"(?=BOARD OF COMMISSIONERS\s+TOWNSHIP OF NUTLEY,?\s+NEW JERSEY\s+Resolution)", t)
    res = {}
    for p in parts:
        m = re.search(r"No\.\s*(\d{1,3})\s?-\s?(\d{2})\b", p[:900])
        if not m:
            continue
        number = f"{int(m.group(1))}-{m.group(2)}"
        intro = re.search(r"Introduced by:\s*(.*?)\s*(?:Date:|Seconded)", p[:600])
        date = re.search(r"Date:\s*([A-Z][a-z]+\s+\d{1,2},?\s+\d{4})", p[:600])
        body = p[m.end():]
        body = re.split(r"I,\s*_{5,}", body)[0]
        res[number] = {"sponsor": intro.group(1).strip() if intro else "",
                           "date": iso(date.group(1)) if date else "",
                           "text": body.strip()}
    return res


# ----------------------------------------------------------- ordinance PDFs

def parse_ordinance(text):
    t = " ".join(text.replace("\f", " ").split())
    num = re.search(r"ORDINANCE\s+NO\.?\s*(\d{4})", t)
    if not num:
        return None
    def field(label):
        m = re.search(label + r"\s*:?\s*(.*?)(?=INTRODUCED|PUBLISHED|PUBLIC HEARING|ADOPTED|ORDINANCE NO|AN ORDINANCE|BOND ORDINANCE|$)", t[:1500])
        return m.group(1).strip() if m else ""
    title = re.search(r"((?:AN|A|BOND)\s+ORDINANCE\b.*?|ORDINANCE (?:PROVIDING|AUTHORIZING|APPROPRIATING|TO|OF|AMENDING)\b.*?)(?=\s(?:BE IT|WHEREAS|NOW,? THEREFORE|SECTION 1|Section 1)\b|\sORDINANCE NO\.?\s*\d{4}\s+Page)", t[:4000], re.S)
    return {"number": num.group(1),
            "sponsor": field("INTRODUCED BY"),
            "introduced": iso(field("INTRODUCED ON")),
            "hearing": iso(field("PUBLIC HEARING")),
            "title": (title.group(1) if title else t[:400]).strip()[:800],
            "title_found": bool(title),
            "text": t}


# --------------------------------------------------------------- bill lists

YEARS = ["2021", "2022", "2023", "2024", "2025", "2026"]
DEPT_COLS = ["Public Affairs & Health", "Revenue & Finance", "Public Safety", "Public Works",
             "Parks & Public Property", "Water Utility", "Total"]
AMT = re.compile(r"-?\(?[\d,]+\.\d{2}\)?")


def parse_bill_list(layout):
    """Return ([(po, vendor, department, amount)], check) using column positions.

    `check` compares the parsed per-department sums with the list's own
    DEPARTMENT TOTALS line: "match", "mismatch" or "no totals line"."""
    rows, cols, totals = [], None, None
    layout = re.sub("[\u2010\u2011\u2012\u2013\u2014]", "-", layout)  # typographic hyphens in PO numbers
    for line in layout.splitlines():
        if re.search(r"DEPARTMENT TOTALS", line):
            nums = [float(x.replace(",", "")) for x in AMT.findall(line)]
            if len(nums) >= 7:
                totals = nums[:7]
    for line in layout.splitlines():
        if re.search(r"VENDOR\s+AFFAIRS\s+FINANCE\s+SAFETY\s+WORKS\s+PROPERTY\s+UTILITY\s+TOTALS", line) or \
           re.search(r"VENDOR\s+PUBLIC AFFAIRS\s+REVENUE", line):
            ends = [m.end() for m in re.finditer(r"AFFAIRS|FINANCE|SAFETY|WORKS|PROPERTY|UTILITY|TOTALS", line)]
            if len(ends) == 7:
                cols = ends
            continue
        if not cols:
            continue
        if re.search(r"PAYROLL|DEPARTMENT TOTALS|GRAND TOTAL|Department of", line, re.I) and not re.match(r"\s*\d{2}-\d{5}", line):
            if re.search(r"DEPARTMENT TOTALS|List of payroll", line, re.I):
                cols = None
            continue
        m = re.match(r"\s*(\d{2}-\d{5})?\s*(.+?)\s{2,}(-?\(?[\d,]+\.\d{2}.*)$", line)
        if not m:
            continue
        vendor, po = m.group(2).strip(), m.group(1) or ""
        glued = re.match(r"(\d{2}-\d{5})\s+(.*)", vendor)
        if glued:
            po, vendor = glued.groups()
        if not re.search(r"[A-Za-z]", vendor):
            continue
        offset = m.start(3)
        for a in AMT.finditer(m.group(3)):
            end = offset + a.end()
            col = min(range(7), key=lambda i: abs(cols[i] - end))
            if col == 6:
                continue
            val = float(a.group().replace(",", "").replace("(", "-").replace(")", ""))
            rows.append((po, vendor, DEPT_COLS[col], val))
    if not totals:
        return rows, "no totals line"
    sums = [sum(r[3] for r in rows if r[2] == DEPT_COLS[i]) for i in range(6)]
    ok = all(abs(sums[i] - totals[i]) < 1.0 for i in range(6))
    return rows, "match" if ok else "mismatch"


# ------------------------------------------------------------------ minutes

def parse_abstentions(text):
    """Every abstention or recusal remark, with the speaker and what preceded it."""
    t = " ".join(text.replace("\f", " ").split())
    t = re.sub(r"Rizman Rappaport \(973\)\s*992-7650 \"When every word counts\"", " ", t)
    t = re.sub(r"COMMISSION ER|CLER K|Evan s", lambda m: m.group().replace(" ", ""), t)
    out = []
    for m in re.finditer(r"\b(abstain\w*|recus\w*)", t, re.I):
        after = t[m.end():m.end() + 40]
        if re.match(r"\s*\(\d+\)", after) or re.search(r"Not Voting\s+$", t[max(0, m.start() - 15):m.start()]):
            continue  # transcript word index, or the blank vote grid in a resolution
        before = t[max(0, m.start() - 1500):m.start()]
        speakers = re.findall(r"((?:MAYOR|COMMISSIONER|DEPUTY MAYOR|MR\.|MS\.|MRS\.)\s+[A-Z]+)\s*:", before[-400:])
        out.append({"who": speakers[-1].title() if speakers else "",
                    "said": t[max(0, m.start() - 200):m.end() + 200],
                    "context": before})
    return out


# ------------------------------------------------------------- other boards

def board_mentions(text):
    t = " ".join(text.replace("\f", " ").split())
    blocks = sorted(set(re.findall(r"Block\s+(\d{3,5})\s*,?\s*Lots?\s+([\d.,&\s]+?)(?=\D)", t, re.I)))
    addrs = sorted(set(re.findall(r"\b(\d{1,4}(?:-\d{1,4})?\s+[A-Z][a-z]+(?:\s+[A-Z][a-z]+)?\s+(?:Avenue|Ave\.?|Street|St\.?|Place|Pl\.?|Road|Rd\.?|Terrace|Drive|Boulevard|Blvd\.?|Parkway|Lane|Court))", t)))
    apps = sorted(set(re.findall(r"(?:Applicant|Owner|Application of)\s*:?\s*([A-Z][\w&.,' ]{3,60}?(?:LLC|L\.L\.C\.|Inc\.?|Corp\.?|Associates|Partners|Realty|Holdings|Properties|Group))", t)))
    attys = sorted(set(re.findall(r"([A-Z][a-z]+\s+(?:[A-Z]\.\s+)?[A-Z][a-z]+),\s*Esq", t)))
    return blocks, addrs, apps, attys


def main():
    work, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    meta = load(work)
    boc = [m for m in meta if m["body"] == "Board of Commissioners" and m["verdict"].startswith("ok") and m["key"]]

    actions = {}

    def row_for(kind, number, stage):
        aid = f"{'R' if kind == 'resolution' else 'O'}-{number}-{stage}" if kind == "ordinance" else f"R-{number}"
        r = actions.setdefault(aid, {"action_id": aid, "kind": kind, "number": number, "stage": stage,
                                     "meeting_date": "", "sponsor": "", "department": "", "title": "",
                                     "category": "", "amount": "", "amounts_all": "", "agenda_url": "",
                                     "document_url": "", "note": "", "text_excerpt": ""})
        return r

    # 1. agendas: sponsor and one-line title
    for m in sorted((x for x in boc if x["kind"] == "agenda"), key=lambda x: x["date"]):
        for kind, number, sponsor, title, stage in parse_agenda(text_of(work, m)):
            st = "adopted" if stage == "second reading" else ("introduced" if stage == "introduced" else stage)
            stray = False
            if kind == "resolution" and number.split("-")[1] != m["date"][2:4]:
                # a January agenda may carry a December number; a number already used earlier in its own year is a misprint
                prior = actions.get(f"R-{number}")
                stray = m["date"][5:7] != "01" or bool(prior and prior["meeting_date"][:4] == "20" + number.split("-")[1] and prior["meeting_date"][5:7] != "12")
            if stray:
                # e.g. "No. 52-25" printed on the 2026-03-03 agenda: keep it apart from the real 52-25
                r = row_for(kind, f"{number}@{m['date']}", "on agenda")
                r["number"] = number
                r["note"] = (f"printed as {number} on the {m['date']} agenda; numbering suggests "
                             f"{number.split('-')[0]}-{m['date'][2:4]}")
            else:
                r = row_for(kind, number, st if kind == "ordinance" else "on agenda")
            if not r["meeting_date"]:
                r.update(meeting_date=m["date"], agenda_url=m["url"])
            if sponsor and not r["sponsor"]:
                r["sponsor"] = sponsor
            if title and len(title) > len(r["title"]):
                r["title"] = title
    # 2. resolution packets: full text
    for m in sorted((x for x in boc if x["kind"] in ("resolution", "attachment") and re.search(r"Resolution|Proclamation", x["label"])), key=lambda x: x["date"]):
        for number, d in parse_packet(text_of(work, m)).items():
            r = row_for("resolution", number, "on agenda")
            r["document_url"] = r["document_url"] or m["url"]
            r["meeting_date"] = r["meeting_date"] or d["date"] or m["date"]
            r["sponsor"] = r["sponsor"] or d["sponsor"]
            if not r["text_excerpt"]:
                r["text_excerpt"] = d["text"][:1500]
            if not r["title"]:
                resolved = re.search(r"(?:NOW,? THEREFORE,? )?BE IT (?:FURTHER )?RESOLVED,?(.*?)(?:BE IT FURTHER|$)", d["text"])
                r["title"] = (resolved.group(1) if resolved else d["text"])[:400].strip()
    # 2b. a misprinted number whose corrected form is in the same meeting's packet: fold the agenda line into the real resolution
    for aid in [a for a in actions if "@" in a]:
        r = actions[aid]
        n = r["number"].split("-")[0]
        tgt = actions.get(f"R-{n}-{r['meeting_date'][2:4]}")
        if tgt and tgt is not r and tgt["meeting_date"] == r["meeting_date"]:
            tgt["note"] = (tgt["note"] + "; " if tgt["note"] else "") + f"the {r['meeting_date']} agenda prints this item as {r['number']}"
            tgt["sponsor"] = tgt["sponsor"] or r["sponsor"]
            tgt["agenda_url"] = tgt["agenda_url"] or r["agenda_url"]
            if r["title"]:
                # the agenda line has the scope and term, the packet's wording has the firm's name: keep both
                tgt["title"] = r["title"] + (" | resolution: " + tgt["title"] if tgt["title"] else "")
            del actions[aid]
    # 3. ordinance PDFs: introducer and dates
    for m in sorted((x for x in boc if x["kind"] == "ordinance"), key=lambda x: x["date"]):
        o = parse_ordinance(text_of(work, m))
        if not o:
            continue
        stage = "adopted" if re.search(r"adopt", m["label"], re.I) else "introduced"
        r = row_for("ordinance", o["number"], stage)
        r["document_url"] = m["url"]
        r["meeting_date"] = r["meeting_date"] or m["date"]
        r["sponsor"] = r["sponsor"] or o["sponsor"]
        if stage == "adopted":
            r["adoption_confirmed"] = "yes (adopted ordinance PDF posted)"
        if o["title_found"] or not r["title"]:
            r["title"] = o["title"]
        r["text_excerpt"] = r["text_excerpt"] or o["text"][:1500]
        r["introduced_on"] = o["introduced"]
        r["hearing_on"] = o["hearing"]
    for r in actions.values():
        key = sponsor_key(r["sponsor"])
        if key:
            r["sponsor"] = key.title()
        elif re.search(r"board of commissioners", r["sponsor"], re.I):
            r["sponsor"] = "Board as a whole"
        else:
            r["sponsor"] = re.sub(r"[^A-Za-z .,'-]", "", r["sponsor"]).strip()
        r["department"] = DEPARTMENTS.get(key, "")
        amounts = money(r["title"]) or money(r["text_excerpt"])
        r["amounts_all"] = "; ".join(f"{a:,.2f}" for a in amounts[:8])
        r["amount"] = f"{max(amounts):.2f}" if amounts else ""
        r["category"] = categorize(r["title"] + " " + r["text_excerpt"][:600]) if r["kind"] == "resolution" else categorize(r["title"])
        r["year"] = "20" + r["number"].split("-")[1] if r["kind"] == "resolution" else (r["meeting_date"][:4])
        if "@" in r["action_id"]:
            r["year"] = r["meeting_date"][:4]
    fields = ["action_id", "kind", "number", "year", "stage", "adoption_confirmed", "meeting_date", "introduced_on", "hearing_on",
              "sponsor", "department", "category", "amount", "amounts_all", "title", "agenda_url",
              "document_url", "note", "text_excerpt"]
    rows = sorted(actions.values(), key=lambda r: (r["meeting_date"], r["action_id"]))
    with open(os.path.join(out_dir, "actions.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    # 4. bill lists
    pay, checks = [], defaultdict(int)
    for m in sorted((x for x in boc if re.search(r"bill\s*list", x["label"], re.I)), key=lambda x: x["date"]):
        lines, check = parse_bill_list(layout_text(work, m))
        checks[check] += 1
        for po, vendor, dept, amt in lines:
            pay.append({"meeting_date": m["date"], "po": po, "vendor": vendor, "department": dept,
                        "amount": f"{amt:.2f}", "totals_check": check, "bill_list_url": m["url"]})
    with open(os.path.join(out_dir, "payments.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["meeting_date", "po", "vendor", "department", "amount", "totals_check", "bill_list_url"])
        w.writeheader()
        w.writerows(pay)

    # 4b. totals per vendor
    def norm(v):
        v = re.sub(r"[^A-Z0-9& ]", " ", v.upper())
        v = re.sub(r"\b(INC|LLC|L L C|CORP|CORPORATION|CO|COMPANY|PC|PA|LLP|LP|THE|ESQ)\b", " ", v)
        return " ".join(v.split())

    def vkey(v):
        return re.sub(r"[^A-Z0-9]", "", norm(v))
    totals = {}
    for p in pay:
        k = vkey(p["vendor"])
        t = totals.setdefault(k, {"vendor": norm(p["vendor"]), "names_seen": set(), "lines": 0, "total": 0.0,
                                  "first": p["meeting_date"], "last": p["meeting_date"],
                                  **{y: 0.0 for y in YEARS}, **{d: 0.0 for d in DEPT_COLS[:6]}})
        amt = float(p["amount"])
        t["names_seen"].add(p["vendor"])
        t["lines"] += 1
        t["total"] += amt
        t["last"] = p["meeting_date"]
        if p["meeting_date"][:4] in YEARS:
            t[p["meeting_date"][:4]] += amt
        t[p["department"]] += amt
    with open(os.path.join(out_dir, "vendor_totals.csv"), "w", newline="") as f:
        fields = ["vendor", "names_seen", "lines", "total", "first", "last"] + YEARS + DEPT_COLS[:6]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for t in sorted(totals.values(), key=lambda x: -x["total"]):
            row = {k: (f"{v:.2f}" if isinstance(v, float) else v) for k, v in t.items()}
            row["names_seen"] = "; ".join(sorted(t["names_seen"]))[:300]
            w.writerow(row)

    # 5. abstentions in BoC minutes
    abst = []
    for m in sorted((x for x in boc if x["kind"] == "minute"), key=lambda x: x["date"]):
        for a in parse_abstentions(text_of(work, m)):
            abst.append(dict(meeting_date=m["date"], minutes_url=m["url"], **a))
    with open(os.path.join(out_dir, "abstentions.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["meeting_date", "who", "said", "context", "minutes_url"])
        w.writeheader()
        w.writerows(abst)

    # 6. other boards
    other = []
    for m in sorted((x for x in meta if x["body"] != "Board of Commissioners" and x["verdict"].startswith("ok")), key=lambda x: (x["body"], x["date"])):
        blocks, addrs, apps, attys = board_mentions(text_of(work, m))
        other.append({"body": m["body"], "meeting_date": m["date"], "kind": m["kind"], "label": m["label"],
                      "block_lots": "; ".join(f"Block {b} Lot {l.strip(' ,&')}" for b, l in blocks)[:1000],
                      "addresses": "; ".join(addrs)[:1000], "applicants": "; ".join(apps)[:600],
                      "attorneys": "; ".join(attys)[:400], "url": m["url"]})
    with open(os.path.join(out_dir, "board_files.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["body", "meeting_date", "kind", "label", "block_lots", "addresses",
                                          "applicants", "attorneys", "url"])
        w.writeheader()
        w.writerows(other)

    counts = defaultdict(int)
    for r in rows:
        counts[(r["kind"], r["stage"])] += 1
    print(dict(counts))
    print("bill lists checked against their department totals:", dict(checks))
    print(len(pay), "payment lines;", len(abst), "abstention remarks;", len(other), "other-board files")


if __name__ == "__main__":
    main()
