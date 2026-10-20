"""Build the Nutley government web: every current office, board, professional and outside body.

Usage: python3 -I scripts/build_web.py REPO WORK_DIR [PUBLISH_COPY]

The inventory below is hand-curated. Each entry names its evidence as a lookup
(an assignment resolution item, a page and a phrase, a verified tie, a parsed
resolution, or budget lines), and this script resolves every lookup against
the cached documents in WORK_DIR. A phrase that cannot be found stops the
build, so every quote on the page is verbatim from its source.

Writes data/government-web.json, analysis/government-web.html (standalone)
and, if given, PUBLISH_COPY (the same page without a document skeleton).
"""
import csv
import json
import os
import re
import sys

REORG = "https://evogov.s3.us-west-2.amazonaws.com/meetings/20/minutes/13943.pdf"
BUDGET = "https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-Adopted-Municipal-Budget.pdf"
BUDGET_INTRO = "https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-Introduced-Municipal-Budget.pdf"
EXPLORER = "https://claude.ai/artifact/Ff88z8rvG7vePukKHqBt5T"
CHECKED = "October 20, 2026"


def tp(slug):
    return "https://www.nutleynj.org/" + slug


# ---------------------------------------------------------------- documents

class Docs:
    def __init__(self, work):
        self.work, self.idx, self.cache = work, {}, {}
        for name in ("cache", "mcache", "xcache"):
            path = os.path.join(work, name, "index.json")
            if os.path.exists(path):
                for url, e in json.load(open(path)).items():
                    if str(e.get("verdict", "")).startswith("ok"):
                        self.idx.setdefault(url, (name, e["key"]))

    def pages(self, url):
        if url not in self.cache:
            if url not in self.idx:
                raise SystemExit(f"not cached: {url}")
            name, key = self.idx[url]
            raw = open(os.path.join(self.work, name, key + ".txt"), errors="replace").read()
            self.cache[url] = [" ".join(p.split()) for p in raw.split("\f")]
        return self.cache[url]

    def text(self, url):
        return " ".join(self.pages(url))


def flex(needle):
    """Regex for a phrase that tolerates PDF spacing and curly quotes."""
    out = []
    for ch in needle:
        if ch == " ":
            out.append(r"\s*")
        elif ch in "'’":
            out.append("['’]?")
        else:
            out.append(re.escape(ch))
    return re.compile("".join(out), re.I)


PRIVATE = [re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), re.compile(r"\(?\d{3}\)?[\s.-]\d{3}-\d{4}(\s*x\s*\d+)?")]


def clean(q):
    for rx in PRIVATE:
        q = rx.sub("", q)
    return re.sub(r"\s{2,}", " ", q).strip(" ,;")


def window(text, m, before, after):
    s, e = max(0, m.start() - before), min(len(text), m.end() + after)
    if 0 < s < m.start():  # don't start mid-word
        s = min(text.find(" ", s) + 1 or s, m.start())
    if e < len(text):
        e = text.rfind(" ", m.end(), e) if text.rfind(" ", m.end(), e) > 0 else e
    return text[s:e]


ASSIGN = {
    "RF": ("122-24", "assigned to the DEPARTMENT OF REVENUE AND FINANCE; namely"),
    "PPP": ("123-24", "assigned to the DEPARTMENT OF PARKS AND PUBLIC PROPERTY; namely"),
    "PW": ("124-24", "assigned to the PUBLIC WORKS DEPARTMENT; namely"),
    "PS": ("125-24", "assigned to the PUBLIC SAFETY DEPARTMENT; namely"),
    "PAH": ("126-24", "assigned to the PUBLIC AFFAIRS DEPARTMENT; namely"),
    "MAYOR": ("127-24", "assigned to the MAYOR; namely"),
}


class Resolver:
    def __init__(self, repo, docs):
        self.docs = docs
        self.ties = {r["tie_id"]: r for r in csv.DictReader(open(os.path.join(repo, "research", "new-ties.csv")))}
        self.acts = {}
        for r in csv.DictReader(open(os.path.join(repo, "research", "actions.csv"))):
            if r["kind"] == "resolution":
                self.acts.setdefault(r["number"], r)
        self.used = set()
        self.payments = [r for r in csv.DictReader(open(os.path.join(repo, "research", "payments.csv"))) if r["amount"]]

    def phrase(self, url, needle, before=40, after=140, page=None):
        texts = [self.docs.pages(url)[page - 1]] if page else [self.docs.text(url)]
        m = flex(needle).search(texts[0])
        if not m:
            raise SystemExit(f"phrase not found in {url}: {needle!r}")
        return clean(window(texts[0], m, before, after))

    def ev(self, spec):
        kind = spec[0]
        if kind == "assign":                        # ("assign", "PAH", "Civic Pride Committee")
            res, header = ASSIGN[spec[1]]
            t = self.docs.text(REORG)
            h = flex(header).search(t)
            if not h:
                raise SystemExit(f"assignment header missing: {header}")
            end = t.find("BE IT FURTHER RESOLVED", h.end())
            m = flex(spec[2]).search(t, h.end(), end)
            if not m:
                raise SystemExit(f"{spec[2]!r} not in Res. {res}")
            item = window(t, m, 25, 45)
            return {"url": REORG, "quote": clean(f"…{header} … {item}…"), "date": "2024-05-21", "doc": f"Res. {res}"}
        if kind == "res":                           # ("res", "116-24", "phrase")
            return {"url": REORG, "quote": self.phrase(REORG, spec[2], 10, 40), "date": "2024-05-21", "doc": f"Res. {spec[1]}"}
        if kind == "page":                          # ("page", url, phrase, before, after, date)
            url, needle = spec[1], spec[2]
            before = spec[3] if len(spec) > 3 else 0
            after = spec[4] if len(spec) > 4 else 160
            date = spec[5] if len(spec) > 5 else "2026-10-17"
            return {"url": url, "quote": self.phrase(url, needle, before, after), "date": date, "doc": "Township web page" if "nutleynj.org/" in url and "/media/" not in url and "meetingfiles" not in url else ""}
        if kind == "tie":                           # ("tie", "T0140") — already verified
            r = self.ties[spec[1]]
            if r["verdict"] == "rejected" or r["privacy"]:
                raise SystemExit(f"{spec[1]} is not publishable")
            return {"url": r["evidence_url"], "quote": clean(r["quote"]), "date": r["date"][:10], "doc": r["authority"] or ""}
        if kind == "act":                           # ("act", "355-25") — title as printed on the agenda
            r = self.acts.get(spec[1])
            if not r:
                raise SystemExit(f"resolution {spec[1]} not in actions.csv")
            url = r["agenda_url"] or r["document_url"]
            words = r["title"].split()
            probe = " ".join(words[:7])
            if not flex(probe).search(self.docs.text(url)):
                raise SystemExit(f"title of {spec[1]} not found in {url}")
            who = f" ({r['sponsor']})" if r["sponsor"] else ""
            return {"url": url, "quote": clean(f"No. {spec[1]}{who}: {r['title']}")[:300], "date": r["meeting_date"], "doc": f"Res. {spec[1]}"}
        if kind == "bill":                          # ("bill", payee regex) — totals from research/payments.csv
            rx = re.compile(spec[1], re.I)
            lines = [r for r in self.payments if rx.search(r["vendor"])]
            if not lines:
                raise SystemExit(f"no bill-list lines for {spec[1]}")
            total = sum(float(r["amount"]) for r in lines)
            first, last = min(r["meeting_date"] for r in lines), max(r["meeting_date"] for r in lines)
            for r in sorted(lines, key=lambda r: r["meeting_date"], reverse=True):
                name = r["vendor"].split(",")[0].strip()
                m = flex(name).search(self.docs.text(r["bill_list_url"])) if r["bill_list_url"] in self.docs.idx else None
                if m:
                    t = self.docs.text(r["bill_list_url"])
                    q = window(t, m, 0, 90)
                    q = re.split(r"\s\d{2}-\d{5}\s", q)[0]   # stop at the next line's PO number
                    return {"url": r["bill_list_url"], "quote": clean(q), "date": r["meeting_date"],
                            "doc": f"Bill list, {r['meeting_date']}", "total": total,
                            "total_label": f"${total / 1e6:,.2f}M" if total >= 1e6 else f"${total:,.0f}",
                            "span": f"{first[:4]}–{last[:4]}", "lines": len(lines)}
            raise SystemExit(f"payee {spec[1]} not found in any cached bill list")
        raise SystemExit(f"unknown evidence kind {kind}")


FC = re.compile(r"(\d{2}-\d{3})\s?([12])\s(-|[\d,]+\.\d{2})")


def budget(docs, lines, url=BUDGET):
    """Sum 2026 appropriation lines. lines: [(page, heading, n_lines)]: after `heading`
    on that page, take the 2026 column of the next n FCOA lines."""
    total, parts, quote = 0.0, [], []
    for page, heading, n in lines:
        text = docs.pages(url)[page - 1]
        # The adopted budget drops the colons; a bare heading must be followed by
        # its first line, so "Fire" does not match "Uniform Fire Safety".
        m = flex(heading).search(text) or re.search(
            flex(heading.rstrip(":")).pattern + r"(?=\s*(?:-\s*-\s*)*(?:Salaries|Other|Contractual|Grant|Group|\d{2}-\d{3}))", text, re.I)
        if not m:
            raise SystemExit(f"budget heading {heading!r} not on p{page}")
        got = list(FC.finditer(text, m.end()))[:n]
        if len(got) < n:
            raise SystemExit(f"budget heading {heading!r}: only {len(got)} lines")
        amt = sum(0.0 if g.group(3) == "-" else float(g.group(3).replace(",", "")) for g in got)
        total += amt
        parts.append(f"{heading.rstrip(':')} p.{page}")
        quote.append(f"{heading.rstrip(':')} … {', '.join(g.group(1) + ' ' + g.group(3) for g in got)}")
    return {"amount": round(total, 2), "label": f"${total:,.0f}", "url": url, "where": "; ".join(parts),
            "quote": " | ".join(quote)[:300], "doc": "2026 adopted budget" if url == BUDGET else "2026 introduced budget"}


# ---------------------------------------------------------------- inventory
# Fields: id, name, kind, portfolio, parent, function; optional short, head_title,
# head_name, appointed_by, legal_basis, meets, members, professionals, budget (lines),
# status ("active" or "assigned"), as_of, grade, ev (evidence specs), notes, records.

def N(id, name, kind, portfolio, parent, function, **kw):
    return dict(id=id, name=name, kind=kind, portfolio=portfolio, parent=parent, function=function, **kw)


ASSIGNED_NOTE = "Listed in the Board's current portfolio assignment (May 21, 2024); no 2025–26 activity found in the Township's meeting files."

NODES = [
    # ---- the electorate, the Board and the five commissioners
    N("VOTERS", "Nutley voters", "electorate", "BOC", "",
      "Elect all five commissioners at large in May municipal elections, every four years (2020, 2024; next 2028).",
      grade="A", as_of="2024-05-14",
      ev=[("page", tp("Mayor-John-V-Kelly-III"), "John V. Kelly, III is currently serving his second term", 0, 110),
          ("page", "https://patch.com/new-jersey/belleville/belleville-nutley-2024-election-results-see-local-updates", "Seven candidates are running for five seats in Nutley", 0, 0, "2024-05-14")],
      notes="Election years from the Mayor's official bio (elected May 2020, second term) and press coverage of the May 14, 2024 election (grade C for the press item)."),
    N("BOC", "Board of Commissioners", "governing_body", "BOC", "VOTERS",
      "Nutley's governing body under the Walsh Act: five elected commissioners who together adopt ordinances, the budget and contracts, make appointments, and divide the Township's work into five departments.",
      legal_basis="Walsh Act (commission government), adopted by Nutley voters in May 1912; portfolio assignments Res. 116-24 to 127-24.",
      meets="Regular meetings about twice a month, Commission Chambers (meetings portal calendar 691).",
      members=[{"name": "John V. Kelly III", "seat": "Mayor; Director of Public Affairs"},
               {"name": "Thomas J. Evans", "seat": "Director of Revenue & Finance"},
               {"name": "Alphonse Petracco", "seat": "Director of Public Safety"},
               {"name": "Joseph P. Scarpelli", "seat": "Director of Public Works"},
               {"name": "Mauro G. Tucci", "seat": "Director of Parks & Public Property"}],
      grade="A", as_of="2026-09-01", records="1;2;3;4;5",
      ev=[("res", "127-24", "was duly adopted by the voters of the Township of Nutley, in May, 1912"),
          ("page", "https://www.nutleynj.org/meetingfiles/98490/agendas/bfc72d5c44774e8da4c34aff331eeb2c.pdf", "Commissioner Thomas J. Evans Commissioner Mauro G. Tucci", 0, 110, "2026-09-01")]),
    N("KELLY", "John V. Kelly III", "commissioner", "PAH", "BOC", "Commissioner; Mayor since May 21, 2024; Director of Public Affairs.",
      head_title="Mayor · Director of Public Affairs", head_name="John V. Kelly III", grade="A", as_of="2026-09-01", records="1",
      ev=[("res", "116-24", "John V. Kelly, III be appointed as Mayor of the Township of Nutley"),
          ("res", "121-24", "John V. Kelly, III be appointed as Director of Public Affairs")]),
    N("EVANS", "Thomas J. Evans", "commissioner", "RF", "BOC", "Commissioner; Director of Revenue & Finance.",
      head_title="Director of Revenue & Finance", head_name="Thomas J. Evans", grade="A", as_of="2026-09-01", records="2",
      ev=[("res", "117-24", "Thomas J. Evans be appointed as Director of Revenue and Finance")],
      notes="The research files call him Deputy Mayor; the 2026 agendas list him as Commissioner and no resolution naming a Deputy Mayor was found."),
    N("PETRACCO", "Alphonse Petracco", "commissioner", "PS", "BOC", "Commissioner; Director of Public Safety.",
      head_title="Director of Public Safety", head_name="Alphonse Petracco", grade="A", as_of="2026-09-01", records="3",
      ev=[("res", "120-24", "Alphonse Petracco be appointed as Director of Public Safety")]),
    N("SCARPELLI", "Joseph P. Scarpelli", "commissioner", "PW", "BOC", "Commissioner; Director of Public Works.",
      head_title="Director of Public Works", head_name="Joseph P. Scarpelli", grade="A", as_of="2026-09-01", records="4",
      ev=[("res", "119-24", "Joseph P. Scarpelli be appointed as Director of Public Works")]),
    N("TUCCI", "Mauro G. Tucci", "commissioner", "PPP", "BOC", "Commissioner; Director of Parks & Public Property.",
      head_title="Director of Parks & Public Property", head_name="Mauro G. Tucci", grade="A", as_of="2026-09-01", records="5",
      ev=[("res", "118-24", "Mauro G. Tucci be appointed as Director of Parks and Public Property")]),

    # ---- departments
    N("DEPT_PAH", "Department of Public Affairs & Health", "department", "PAH", "BOC",
      "Public health, consumer affairs, animal control, the garbage contract, veterans' services and civic committees. The Mayor's own portfolio (Res. 127-24) is shown in this wedge because the same commissioner holds both.",
      head_title="Director", head_name="John V. Kelly III", appointed_by="Board of Commissioners (Res. 121-24)",
      budget=[(29, "Director of Public Affairs:", 2)], grade="A", as_of="2026-09-01",
      ev=[("assign", "PAH", "Health Officer")]),
    N("DEPT_RF", "Department of Revenue & Finance", "department", "RF", "BOC",
      "Taxes, the treasury, the Municipal Clerk, purchasing, construction permits and code enforcement.",
      head_title="Director", head_name="Thomas J. Evans", appointed_by="Board of Commissioners (Res. 117-24)",
      budget=[(31, "Director of Revenue and Finance:", 2)], grade="A", as_of="2026-09-01",
      ev=[("assign", "RF", "Municipal Clerk")]),
    N("DEPT_PS", "Department of Public Safety", "department", "PS", "BOC",
      "Police, Fire, emergency management, emergency medical services and the Municipal Court.",
      head_title="Director", head_name="Alphonse Petracco", appointed_by="Board of Commissioners (Res. 120-24)",
      budget=[(33, "Director of Public Safety:", 2)], grade="A", as_of="2026-09-01",
      ev=[("assign", "PS", "Chief of Police")]),
    N("DEPT_PW", "Department of Public Works", "department", "PW", "BOC",
      "Roads, snow, traffic, recycling, parking lots, street lighting, engineering, and the water and sewer system.",
      head_title="Director", head_name="Joseph P. Scarpelli", appointed_by="Board of Commissioners (Res. 119-24)",
      budget=[(35, "Director of Public Works:", 2)], grade="A", as_of="2026-09-01",
      ev=[("assign", "PW", "Municipal Engineer")]),
    N("DEPT_PPP", "Department of Parks & Public Property", "department", "PPP", "BOC",
      "Parks, recreation, senior services, public buildings, trees, information technology, human resources and the Township's insurance.",
      head_title="Director", head_name="Mauro G. Tucci", appointed_by="Board of Commissioners (Res. 118-24)",
      budget=[(37, "Director of Parks and Public Property:", 2)], grade="A", as_of="2026-09-01",
      ev=[("assign", "PPP", "Superintendent of Parks and Recreation")]),

    # ---- Public Affairs & Health (Kelly)
    N("HEALTH", "Health Department (Local Health Agency)", "office", "PAH", "DEPT_PAH",
      "Public health inspections, clinics, immunizations, nursing and air-pollution control.", short="Health Dept.",
      head_title="Health Officer", head_name="Michele O'Reilly",
      budget=[(29, "Department of Health - Local Health Agency", 2), (29, "Immunization program:", 1)], grade="A", as_of="2026-10-17", records="68",
      ev=[("page", tp("health"), "Departments / Public Affairs and Health / Health Department", 0, 60),
          ("assign", "PAH", "Sanitary Inspectors")]),
    N("REGISTRAR", "Registrar of Vital Statistics", "office", "PAH", "HEALTH",
      "Birth, death and marriage records.", head_title="Certified Municipal Registrar (staff, by title)",
      appointed_by="Board of Commissioners (Res. 145-25, a three-year term to May 2028)", grade="A", as_of="2025-06-17",
      ev=[("assign", "PAH", "Registrar of Vital Statistics"), ("page", "https://evogov.s3.us-west-2.amazonaws.com/meetings/20/agendas/33943.pdf", "reappointed Certified Municipal Registrar for the Township of Nutley", 0, 48, "2025-06-17")]),
    N("HEALTH_RESERVE", "Nutley Public Health Reserve Corps", "division", "PAH", "HEALTH",
      "Volunteer public-health reserve, funded on the Public Affairs budget.", short="Public Health Reserve Corps",
      budget=[(29, "Nutley Public Health Reserve Corp:", 1)], grade="A", as_of="2026-05-05",
      ev=[("page", BUDGET, "Nutley Public Health Reserve Corp", 0, 40)]),
    N("CONSUMER", "Consumer Affairs Bureau", "office", "PAH", "DEPT_PAH",
      "Takes residents' written complaints against businesses and checks contractors for open complaints.",
      head_title="Director of Consumer Affairs (title)", grade="A", as_of="2026-10-17",
      ev=[("page", tp("consumer-protection-department"), "The Nutley Consumer Affairs Bureau, located in the Department of Public Affairs", 0, 90),
          ("assign", "PAH", "Director Consumer Affairs")]),
    N("ANIMAL", "Animal regulation", "division", "PAH", "DEPT_PAH",
      "Dog licensing and animal control.", budget=[(29, "Animal Regulation:", 1)], grade="A", as_of="2026-09-15",
      ev=[("assign", "PAH", "Dog Regulation")]),
    N("GARBAGE", "Garbage and trash removal", "division", "PAH", "DEPT_PAH",
      "The Township's garbage collection contract, budgeted under Public Affairs.", budget=[(30, "Garbage and Trash Removal", 1)],
      grade="A", as_of="2026-05-05", ev=[("assign", "PAH", "Garbage and Trash Removal")],
      notes="Recycling is a separate Public Works operation."),
    N("VETERANS_BUREAU", "Military and Veterans Affairs Bureau", "office", "PAH", "DEPT_PAH",
      "One-stop services for veterans and military families, and a military mentoring program.", short="Military & Veterans Bureau",
      budget=[(29, "Military Veterans Affairs Bureau:", 1)], grade="A", as_of="2026-10-17",
      ev=[("page", tp("military-and-veterans-affairs-bureau"), "Nutley Department of Public Affairs Military and Veterans Affairs Bureau", 0, 30)]),
    N("NCIDC", "Nutley Cultural Inclusion and Diversity Council", "committee", "PAH", "DEPT_PAH",
      "Celebrates the town's diversity and promotes inclusion.", short="Cultural Inclusion & Diversity Council",
      grade="A", as_of="2026-06-16",
      ev=[("page", tp("ncidc"), "Departments / Public Affairs and Health / Nutley Cultural Inclusion and Diversity Council", 0, 10)]),
    N("CULTURAL_RECOGNITION", "Cultural Recognition Committee", "committee", "PAH", "DEPT_PAH",
      "Committee with its own line in the Public Affairs budget.", budget=[(30, "Cultural Recognition Committee", 1)],
      grade="A", as_of="2026-03-17", ev=[("page", BUDGET, "Cultural Recognition Committee", 0, 30)]),
    N("CIVIC_PRIDE", "Civic Pride Committee", "committee", "PAH", "DEPT_PAH",
      "Civic committee assigned to Public Affairs.", grade="A", as_of="2026-10-06",
      ev=[("assign", "PAH", "Civic Pride Committee")]),
    N("CARE_COMMITTEE", "Care Committee", "committee", "PAH", "DEPT_PAH",
      "Committee assigned to Public Affairs.", status="assigned", grade="A", as_of="2024-05-21",
      ev=[("assign", "PAH", "Care Committee")]),
    N("VETERANS_COUNCIL", "Nutley Veterans' Council", "committee", "PAH", "DEPT_PAH",
      "Veterans' council assigned to Public Affairs.", status="assigned", grade="A", as_of="2024-05-21",
      ev=[("assign", "PAH", "Nutley Veteran's Council")]),
    N("WOMENS_INITIATIVE", "Women's Initiative of Nutley", "committee", "PAH", "DEPT_PAH",
      "Initiative assigned to Public Affairs.", status="assigned", grade="A", as_of="2024-05-21",
      ev=[("assign", "PAH", "Women's Initiative of Nutley")]),
    N("WELLNESS", "Mayor's Wellness Campaign", "division", "PAH", "DEPT_PAH",
      "Wellness program with its own budget line.", budget=[(37, "Mayor's Wellness Campaign", 1)],
      grade="A", as_of="2026-04-21", ev=[("page", BUDGET_INTRO, "Mayor's Wellness Campaign", 0, 30)],
      budget_url=BUDGET_INTRO),

    # ---- the Mayor's portfolio (Res. 127-24)
    N("MAYOR_PORTFOLIO", "Mayor's portfolio (Res. 127-24)", "portfolio", "PAH", "DEPT_PAH",
      "Bodies the Board assigned to whoever holds the title of Mayor, not to a department: the land-use boards, the library, rent leveling, community development and civic celebrations. The 2026 budget carries them in a separate \"Mayors Office\" section.",
      short="Mayor's portfolio", head_title="Mayor", head_name="John V. Kelly III", appointed_by="Board of Commissioners (Res. 127-24)",
      budget=[(39, "Mayor:", 2)], grade="A", as_of="2026-09-01",
      ev=[("assign", "MAYOR", "Public Defender"), ("page", BUDGET, "Mayors Office", 0, 60)]),
    N("PLANNING_BOARD", "Planning Board", "board", "PAH", "MAYOR_PORTFOLIO",
      "Prepares the Master Plan, recommends zoning changes, and decides site plans, subdivisions and redevelopment studies.",
      head_title="Chair", head_name="Mark Arcuti",
      appointed_by="The Mayor appoints the Class I designee, Class II and Class IV members; the Board of Commissioners names one commissioner (Class III); the Mayor sits ex officio.",
      legal_basis="Municipal Land Use Law (N.J.S.A. 40:55D-23); Res. 127-24 assigns the Board and its attorney to the Mayor.",
      meets="Monthly (meetings portal calendar 693); annual reorganization each January.",
      members=[{"name": "Mark Arcuti", "seat": "Class IV, Chair"}, {"name": "Carol Tangorra", "seat": "Class IV, Vice-Chair"},
               {"name": "Jerry DelTufo", "seat": "Class IV"}, {"name": "Anthony Malfitano", "seat": "Class IV"},
               {"name": "Dr. Larry Marchese", "seat": "Class IV"}, {"name": "Walt Smith", "seat": "Class IV"},
               {"name": "Frank Contella", "seat": "Class IV alternate #1"}, {"name": "Kathy Rempusheski", "seat": "Class IV alternate #2"},
               {"name": "Michael Goitiandia", "seat": "Class II (township official)"}, {"name": "Michael Koribanick", "seat": "Class I, Mayor's designee"},
               {"name": "John V. Kelly III", "seat": "Mayor (Class III on the roster)"}, {"name": "Joseph P. Scarpelli", "seat": "Class III, Commissioner"}],
      professionals=[{"role": "Board attorney", "name": "Barry Kozyra, Esq.", "ev": "T0049"},
                     {"role": "Board planner", "name": "Paul Ricci, Ricci Planning", "ev": "T0103"},
                     {"role": "Board engineer", "name": "Pennoni Associates", "ev": "T0146"}],
      budget=[(39, "Planning Board:", 2)], grade="A", as_of="2026-01-07", records="76-82",
      ev=[("tie", "T0050"), ("assign", "MAYOR", "Planning Board and Planning Board Attorney"), ("tie", "T0103")]),
    N("ZBA", "Zoning Board of Adjustment", "board", "PAH", "MAYOR_PORTFOLIO",
      "Hears variance applications and appeals of zoning decisions.", short="Zoning Board of Adjustment",
      head_title="Chairman", head_name="Frank Graziano",
      appointed_by="Board of Commissioners (the governing body): seven members and three alternates.",
      legal_basis="Municipal Land Use Law; Res. 127-24 assigns the Board and its attorney to the Mayor.",
      meets="Monthly (meetings portal calendar 694); reorganization each January.",
      members=[{"name": "Frank Graziano", "seat": "Chairman"}, {"name": "Daniel Tolve", "seat": "Vice-Chairman"},
               {"name": "Patricia Doherty", "seat": "Secretary"}, {"name": "John Cafone", "seat": "Member"},
               {"name": "Theresa Sullivan-Duva", "seat": "Member"}, {"name": "Gregory Tolve", "seat": "Member"},
               {"name": "Yvette C. Wallace", "seat": "Member"}, {"name": "Lorraine Castro", "seat": "Alternate #1"},
               {"name": "Marc Calicchio", "seat": "Alternate #2"}, {"name": "Robin LePre", "seat": "Alternate #3"}],
      professionals=[{"role": "Board attorney", "name": "Diana Powell-McGovern, Esq.", "ev": "T0106"},
                     {"role": "Planning expert for applications (Board of Commissioners contract, Res. 356-25)", "name": "Paul Ricci, Ricci Planning", "ev": "act:356-25"}],
      budget=[(39, "Board of Adjustment:", 2)], grade="A", as_of="2026-01-12", records="83-88",
      ev=[("page", tp("zoning-board-of-adjustment"), "consists of seven (7) regular members and three (3) alternate members appointed by the governing body", 0, 0),
          ("assign", "MAYOR", "Zoning Board of Adjustment"),
          ("page", "https://evogov.s3.us-west-2.amazonaws.com/meetings/20/minutes/16632.pdf", "Reorganization voting: Frank Graziano", 0, 60, "2026-01-12")]),
    N("RENT_BOARD", "Rent Leveling Board", "board", "PAH", "MAYOR_PORTFOLIO",
      "Hears and mediates landlord–tenant complaints about rent increases and advises the Board of Commissioners.",
      head_title="Chairman", head_name="James Kuchta", appointed_by="The Mayor, for three-year terms.",
      legal_basis="Township rent control ordinance; Res. 127-24 assigns the Board and its attorney to the Mayor.",
      meets="Monthly (meetings portal calendar 698).",
      members=[{"name": "James Kuchta", "seat": "Chairman"}, {"name": "Marilyn Del Plato", "seat": "Member"},
               {"name": "Bradford Graves", "seat": "Member"}, {"name": "Lori Monaco", "seat": "Member"},
               {"name": "Dr. Gerard Parisi", "seat": "Member"}, {"name": "Stephen Tedesco", "seat": "Member"},
               {"name": "Vicki Ray", "seat": "Member, sworn in Jan 8, 2026"}, {"name": "Jason M. Kirk", "seat": "Alternate #2"}],
      professionals=[{"role": "Board attorney", "name": "Joseph Hannon, Esq.", "ev": "T0084"}],
      budget=[(39, "Rent Leveling Board:", 2)], grade="A", as_of="2026-05-14", records="93;94",
      ev=[("page", tp("rent-leveling-board"), "Members are appointed by the Mayor and serve for three-year terms", 0, 0),
          ("assign", "MAYOR", "Rent Leveling Board and Rent Leveling Board Attorney")],
      notes="Several roster terms are shown as ended; the January 8, 2026 minutes record members whose terms were renewed."),
    N("HPC", "Historic Preservation Committee", "committee", "PAH", "MAYOR_PORTFOLIO",
      "Reviews work on designated historic landmarks and recommends new designations.",
      head_title="Chairperson", head_name="James Levendusky", appointed_by="The Mayor (Chair re-appointed by Mayor Kelly, Aug 15, 2024).",
      legal_basis="Township historic preservation ordinance.", meets="Third Thursday of the month (meetings portal calendar 696).",
      members=[{"name": "James Levendusky", "seat": "Class B, Chairperson", "term_end": "5/14/2028"},
               {"name": "John Demmer", "seat": "Class C, Vice-Chairperson", "term_end": "12/31/2026"},
               {"name": "John Simko", "seat": "Class C", "term_end": "12/31/2028"}, {"name": "Jeannie Van Steen", "seat": "Class C"},
               {"name": "Sal Corvino", "seat": "Class A"}, {"name": "Luke Michels", "seat": "Alternate #1"},
               {"name": "Dante Intindola", "seat": "Alternate #2 and Secretary"}],
      budget=[(40, "HISTORIC PRESERVATION", 1)], grade="B", as_of="2026-10-17",
      ev=[("page", tp("historic-preservation-committee"), "James Levendusky Class B Member, Chairperson 5/14/2024 to 5/14/2028", 0, 0),
          ("tie", "T0108"), ("page", BUDGET, "HISTORIC PRESERVATION", 0, 30)],
      notes="Res. 127-24 does not list it. It is placed with the Mayor's portfolio because the Mayor appoints its members and its budget line follows the Mayors Office section (grade B for the placement)."),
    N("LIBRARY_BOARD", "Library Board of Trustees", "board", "PAH", "MAYOR_PORTFOLIO",
      "Sets policy for the Nutley Free Public Library, appoints the Library Director and oversees the building.", short="Library Board of Trustees",
      head_title="President", head_name="Wayne D. Greenfeder, Esq.",
      appointed_by="The Mayor appoints five citizen trustees for four-year terms; the Mayor and the Superintendent of Schools (or delegates) sit ex officio.",
      legal_basis="N.J.S.A. 40:54-9; Res. 127-24 assigns the Library Board to the Mayor.", meets="Monthly (meetings portal calendar 697).",
      members=[{"name": "Wayne D. Greenfeder, Esq.", "seat": "President"}, {"name": "Patrick Ritacco", "seat": "Vice-President"},
               {"name": "Salvatore Scarpelli", "seat": "Trustee"}, {"name": "Christina Osieja", "seat": "Trustee"},
               {"name": "Anthony J. Iannarone", "seat": "Trustee"}, {"name": "Frank Turano Jr.", "seat": "Member at large"},
               {"name": "John V. Kelly III", "seat": "Mayor, ex officio (by delegate)"}],
      budget=[(54, "Maintenance of Free Public Library", 1)], grade="A", as_of="2026-10-17", records="89-92",
      ev=[("page", tp("library-board-of-trustees"), "consists of five citizens appointed by the Mayor for four", 0, 110),
          ("assign", "MAYOR", "Library Board of Trustees")],
      notes="The 2026 appropriation is the state-required minimum library tax ($2,033,161)."),
    N("CDBG", "Community Development Block Grant Committee", "committee", "PAH", "MAYOR_PORTFOLIO",
      "Represents Nutley in the federal block-grant program run through Essex County.", short="CDBG Committee",
      appointed_by="Board of Commissioners, each year (Res. 355-25 names Mayor Kelly and Salvatore Ferraro for 2026).",
      members=[{"name": "John V. Kelly III", "seat": "Representative, 2026"}, {"name": "Salvatore Ferraro", "seat": "Representative, 2026 (since Sept 1, 2025)"}],
      grade="A", as_of="2025-12-16",
      notes="The 2026 budget document shows two block-grant appropriations added during 2025 ($200,000 and $295,735).",
      ev=[("act", "355-25"), ("assign", "MAYOR", "Community Development Block Grant Program")]),
    N("SENIOR_HOUSING", "Senior Citizen Housing Program", "division", "PAH", "MAYOR_PORTFOLIO",
      "Program assigned to the Mayor.", status="assigned", grade="A", as_of="2024-05-21",
      ev=[("assign", "MAYOR", "Senior Citizen Housing Program")]),
    N("TREE_LIGHTING", "Holiday Tree Lighting Committee", "committee", "PAH", "MAYOR_PORTFOLIO",
      "Runs the holiday tree lighting.", grade="A", as_of="2025-12-02",
      ev=[("assign", "MAYOR", "Holiday Tree Lighting Committee")]),
    N("CELEBRATIONS", "Brotherhood Committee – Civic Celebrations Committee", "committee", "PAH", "MAYOR_PORTFOLIO",
      "Civic celebrations committee assigned to the Mayor.", short="Civic Celebrations Committee", status="assigned",
      grade="A", as_of="2024-05-21", ev=[("assign", "MAYOR", "Brotherhood Committee")]),
    N("CITIZENS_ADVISORY", "Citizens Advisory Group", "committee", "PAH", "MAYOR_PORTFOLIO",
      "Advisory group assigned to the Mayor.", status="assigned", grade="A", as_of="2024-05-21",
      ev=[("assign", "MAYOR", "Citizens Advisory Group")]),

    # ---- Revenue & Finance (Evans)
    N("CLERK", "Municipal Clerk's Office", "office", "RF", "DEPT_RF",
      "Keeps the Board's records, minutes, ordinances and resolutions; runs local elections; licensing and public records.", short="Clerk's Office",
      head_title="Municipal Clerk", head_name="Eleni Pettas", appointed_by="Board of Commissioners",
      budget=[(31, "Township Clerk's Office:", 3)], grade="A", as_of="2026-10-17", records="58",
      ev=[("assign", "RF", "Municipal Clerk"), ("tie", "T0140")],
      notes="Res. 122-24 places the Clerk under Revenue & Finance; the Clerk serves the whole Board. The budget figure includes $80,000 for elections."),
    N("HOUSING_LIAISON", "Municipal Housing Liaison", "office", "RF", "CLERK",
      "Point of contact for the Township's affordable-housing obligations.", head_title="A Municipal Clerk's Office staff member (by title)",
      appointed_by="Board of Commissioners (Res. 220-26, Sept 1, 2026; sponsored by Comm. Evans)", grade="A", as_of="2026-09-01",
      ev=[("tie", "T0125")]),
    N("TREASURER", "Treasurer's Office", "office", "RF", "DEPT_RF",
      "Pays the Township's bills, manages cash and debt, and prepares the budget.",
      head_title="Chief Financial Officer", head_name="Deyanira Bartlett", appointed_by="Board of Commissioners (Res. 21-26, CFO from Feb 2, 2026)",
      budget=[(31, "Treasurers Office:", 3)], grade="A", as_of="2026-02-03", records="56",
      ev=[("tie", "T0116"), ("assign", "RF", "Treasurer CFO")],
      notes="The budget figure includes a $43,200 grant-writer line, matching the Millennium Strategies grant contract (Res. 8-26)."),
    N("ASSESSOR", "Tax Assessor's Office", "office", "RF", "DEPT_RF",
      "Values every property for taxation.", head_title="Tax Assessor", head_name="Edmund B. Brown",
      appointed_by="Board of Commissioners (Res. 141-21)", budget=[(31, "Assessment of Taxes", 2)], grade="A", as_of="2026-10-17", records="60",
      ev=[("tie", "T0138"), ("assign", "RF", "Tax Assessor")]),
    N("COLLECTOR", "Tax Collector's Office", "office", "RF", "DEPT_RF",
      "Bills and collects property taxes and PILOT payments.", head_title="Tax Collector", head_name="Rosemarie Berry",
      appointed_by="Board of Commissioners (Res. 27-23: term Jan 1, 2023 to Dec 31, 2026, during which she gains tenure)", budget=[(31, "Collection of Taxes:", 2)], grade="A", as_of="2026-10-17", records="37",
      ev=[("tie", "T0139"), ("assign", "RF", "Tax Collector")]),
    N("WATER_BILLING", "Water billing", "division", "RF", "DEPT_RF",
      "Bills residents for water and sewer use; part of Revenue & Finance although the utility itself sits in Public Works.",
      head_title="Water Billing Supervisor (title)", grade="A", as_of="2024-05-21",
      ev=[("assign", "RF", "Water Billing Supervisor")]),
    N("PURCHASING", "Purchasing Department", "office", "RF", "DEPT_RF",
      "Runs bids and purchases under the Local Public Contracts Law.", head_title="Qualified Purchasing Agent", head_name="Denise Cafone",
      appointed_by="Board of Commissioners (Res. 247-25, Sept 16, 2025)", grade="A", as_of="2025-09-16", records="29",
      ev=[("tie", "T0120"), ("assign", "RF", "Purchasing Agent")],
      notes="The Township's purchasing contact page still lists the previous Qualified Purchasing Agent."),
    N("CONSTRUCTION", "Construction Code and Zoning Office", "office", "RF", "DEPT_RF",
      "Building, plumbing, electrical and fire subcode permits and inspections, and zoning permits.", short="Construction & Zoning Office",
      head_title="Construction and Zoning Official", head_name="David B. Berry Sr.",
      budget=[(47, "State Uniform Construction Code", 2)], grade="A", as_of="2026-10-17", records="36",
      ev=[("assign", "RF", "Construction Code Official/Zoning"), ("page", tp("code-enforcement-contact-information"), "David Berry Construction and Zoning Official", 0, 0)],
      notes="Funded by permit fees (appropriations offset by dedicated revenues)."),
    N("CODE_ENFORCEMENT", "Code Enforcement", "office", "RF", "DEPT_RF",
      "Enforces Township ordinances on property maintenance and quality of life; reports monthly to the Board.",
      head_title="Construction and Zoning Official", head_name="David B. Berry Sr.",
      budget=[(32, "Department of Revenue and Finance", 2)], grade="A", as_of="2026-05-19",
      ev=[("tie", "T0141"), ("page", BUDGET_INTRO, "Administration of Township Ordinances", 0, 40)],
      notes="Budget line: \"Administration of Township Ordinances\"."),
    N("REDEVELOPMENT_LINE", "Economic redevelopment (budget line)", "division", "RF", "DEPT_RF",
      "Pays for redevelopment studies, counsel and consultants; the contracts themselves are awarded by the whole Board.", short="Economic redevelopment line",
      budget=[(39, "Economic Redevelopment Project:", 1)], budget_url=BUDGET_INTRO, grade="A", as_of="2026-05-05",
      ev=[("page", BUDGET_INTRO, "Economic Redevelopment Project", 0, 30)]),
    N("ONE_NUTLEY", "One Nutley Committee", "committee", "RF", "DEPT_RF",
      "Joint Township–Board of Education committee that funds school capital projects through shared services.",
      head_title="Led by", head_name="Thomas J. Evans", legal_basis="Shared-services agreement with the Board of Education (2022; Res. 138-23).",
      grade="A", as_of="2026-09-28", records="453;368",
      ev=[("page", tp("news/post/23287/"), "The One Nutley Committee was established in 2022 through a shared-services agreement", 0, 90, "2026-09-28")]),

    # ---- Public Safety (Petracco)
    N("POLICE", "Police Department", "office", "PS", "DEPT_PS",
      "Patrol, detectives, communications, traffic safety, school crossing guards and youth programs.",
      short="Police", head_title="Chief of Police", head_name="Thomas J. Strumolo Jr.", budget=[(33, "Police:", 4)], grade="A", as_of="2026-10-17", records="70",
      ev=[("tie", "T0137"), ("assign", "PS", "Chief of Police & Deputy Chief of Police")]),
    N("SLEO", "Special Law Enforcement Officers and school traffic guards", "division", "PS", "POLICE",
      "Class I–III special officers appointed each year, and school crossing guards.", short="Special officers & crossing guards",
      appointed_by="Annual resolutions sponsored by Comm. Petracco", grade="A", as_of="2025-12-16",
      ev=[("tie", "T0135"), ("assign", "PS", "Special Officers (School, Traffic Guards)")]),
    N("POLICE_YOUTH", "Police Youth Organization and Junior Police", "division", "PS", "POLICE",
      "Youth programs assigned to Public Safety.", short="Police youth programs", status="assigned", grade="A", as_of="2024-05-21",
      ev=[("assign", "PS", "Police Youth Organization")]),
    N("FIRE", "Fire Department", "office", "PS", "DEPT_PS",
      "Fire suppression, fire prevention and hazardous-materials response; career firefighters and volunteers.",
      short="Fire", head_title="Fire Chief", head_name="Paul Cafone", appointed_by="The Director of Public Safety (Ord. 3507)",
      budget=[(34, "Fire:", 3)], grade="A", as_of="2026-10-17", records="27",
      ev=[("tie", "T0136"), ("tie", "T0133")]),
    N("FIRE_PREVENTION", "Uniform Fire Safety (fire prevention)", "division", "PS", "FIRE",
      "Fire-code inspections; the Fire Sub-Code Official.", short="Fire prevention",
      budget=[(34, "Uniform Fire Safety", 1)], grade="A", as_of="2026-05-05",
      ev=[("assign", "PS", "Fire Sub-Code Official")]),
    N("HAZMAT", "Hazardous materials response", "division", "PS", "FIRE",
      "Hazmat team pay and stipends.", short="Hazardous materials", budget=[(41, "Hazardous Materials:", 2)], budget_url=BUDGET_INTRO,
      grade="A", as_of="2026-05-05", ev=[("page", BUDGET_INTRO, "Hazardous Materials", 0, 40)]),
    N("COURT", "Municipal Court", "court", "PS", "DEPT_PS",
      "Hears traffic, parking and minor criminal and ordinance cases.",
      head_title="Municipal Judge (Municipal Magistrate)", head_name="Alan J. Genitempo, JMC",
      appointed_by="Board of Commissioners: Res. 130-24 reappointed the judge for three years, May 21, 2024 to May 20, 2027 (first appointed by Res. 61-22, 2022). The Court Administrator runs the office.",
      budget=[(33, "Municipal Court:", 3)], grade="A", as_of="2026-10-17",
      ev=[("page", tp("municipal-court-contact-information"), "Alan J. Genitempo, JMC Municipal Magistrate", 0, 0),
          ("assign", "PS", "Municipal Court Administrator"), ("res", "130-24", "Alan J. Genitempo be reappointed Municipal Judge for the Township of Nutley for a three (3) year term effective May 21, 2024 through May 20, 2027")]),
    N("OEM", "Office of Emergency Management", "office", "PS", "DEPT_PS",
      "Emergency planning, the emergency operations center and volunteer emergency teams.", short="Emergency Mgmt.",
      head_title="Emergency Management Coordinator", head_name="Don Santangelo",
      budget=[(34, "Office of Emergency Management:", 2)], grade="A", as_of="2026-05-05",
      ev=[("assign", "PS", "Emergency Management"), ("page", "https://evogov.s3.us-west-2.amazonaws.com/meetings/20/resolution/858.pdf", "Don Santangelo Paul Cafone Emergency Management Coordinator", 0, 0, "2024-12-17")]),
    N("EMERGENCY_COUNCILS", "Emergency Management Council, Local Emergency Planning Council and Environmental Commission", "committee", "PS", "OEM",
      "Appointed together as one body of department heads and coordinators, for 2025 through 2027.", short="Emergency & environmental councils",
      appointed_by="Board of Commissioners (Res. 372-24, sponsored by Comm. Petracco; Res. 260-25 adds the QPA)", grade="A", as_of="2025-10-07",
      members=[{"name": "Don Santangelo", "seat": "Emergency Management Coordinator"},
               {"name": "Paul Cafone", "seat": "Deputy Coordinator; Fire, Rescue & EMS"},
               {"name": "Thomas J. Strumolo Jr.", "seat": "Law Enforcement Coordinator"},
               {"name": "Michael Luzzi", "seat": "Public Works Coordinator"},
               {"name": "Salvatore Ferraro", "seat": "Damage Assessment Coordinator"},
               {"name": "David B. Berry Sr.", "seat": "Code Enforcement / Assessment Coordinator"},
               {"name": "Michele O'Reilly", "seat": "Public Health Coordinator"},
               {"name": "Jason M. Kirk", "seat": "IT, Cybersecurity, Alert & Warning Coordinator"},
               {"name": "Kathy Rempusheski", "seat": "Purchasing Agent (at appointment)"},
               {"name": "Stephanie Santana", "seat": "Chief Financial Officer (at appointment)"},
               {"name": "Denise Cafone", "seat": "Qualified Purchasing Agent (added by Res. 260-25)"}],
      members_by_title=["Deputy Coordinator / Radiological", "Hazardous Materials Coordinator", "Public Information Officer",
                        "Evacuation Coordinator", "Civil Unrest Coordinator", "Terrorism Coordinator",
                        "Emergency Operations Center / Deputy Alert & Warning Coordinator", "Disaster Recovery Coordinator",
                        "Resource Management Coordinator", "Debris Management Coordinator", "Shelter, Reception & Care Coordinator",
                        "Social Services Coordinator"],
      ev=[("act", "372-24"), ("page", "https://evogov.s3.us-west-2.amazonaws.com/meetings/20/resolution/858.pdf", "Michael Luzzi Public Works Coordinator Salvatore Ferraro Damage Assessment Coordinator", 0, 0, "2024-12-17"), ("act", "260-25")]),
    N("CERT", "Community Emergency Response Team (CERT)", "division", "PS", "OEM",
      "Volunteer emergency response team.", short="CERT volunteers", grade="A", as_of="2025-07-21",
      ev=[("assign", "PS", "CERT")]),
    N("EMS", "Emergency Medical Services", "division", "PS", "DEPT_PS",
      "Township-funded emergency medical services.", budget=[(33, "Emergency Medical Services:", 2)], grade="A", as_of="2026-05-05",
      ev=[("page", BUDGET, "Emergency Medical Services", 0, 40)]),
    N("ALLIANCE", "Nutley Municipal Alliance", "committee", "PS", "DEPT_PS",
      "Substance-abuse prevention coalition funded through the Essex County Municipal Alliance grant.", short="Municipal Alliance",
      grade="A", as_of="2026-08-04", ev=[("assign", "PS", "Municipal Alliance"), ("act", "3-26")]),
    N("WEIGHTS", "Weights and Measures", "division", "PS", "DEPT_PS",
      "Checks scales, pumps and measures used in local businesses.", head_title="Superintendent of Weights & Measures (title)",
      grade="A", as_of="2025-09-16", ev=[("assign", "PS", "Superintendent of Weights & Measures")]),
    N("MENTORING", "Community Health Mentoring Program", "division", "PS", "DEPT_PS",
      "Program assigned to Public Safety.", status="assigned", grade="A", as_of="2024-05-21",
      ev=[("assign", "PS", "Community Health Mentoring Program")]),

    # ---- Public Works (Scarpelli)
    N("DPW_OPS", "Road, Sewer and Water Department", "office", "PW", "DEPT_PW",
      "The public works yard: road crews, sewer and water crews, recycling, parking lots and street lighting.", short="DPW operations",
      head_title="Superintendent of Public Works", head_name="Michael Luzzi", grade="A", as_of="2026-10-17", records="34",
      ev=[("tie", "T0143"), ("tie", "T0144")],
      notes="Salvatore Ferraro, Assistant Director of Public Works, was named Public Works Manager by Res. 173-26 (July 7, 2026)."),
    N("ROADS", "Roads, snow removal and traffic maintenance", "division", "PW", "DPW_OPS",
      "Road repair, snow plowing, signs and signals.", short="Roads, snow & traffic",
      budget=[(35, "Road Repair and Maintenance:", 2), (35, "Snow Removal:", 2), (35, "Traffic Maintenance:", 2)], grade="A", as_of="2026-05-05",
      ev=[("assign", "PW", "Road Supervisor")]),
    N("WATER_SEWER", "Water & Sewer Utility", "utility", "PW", "DPW_OPS",
      "Self-funded utility that runs the water and sewer system and pays the regional sewerage commission.",
      budget_fixed={"amount": 11780271.20, "label": "$11,780,271", "url": BUDGET_INTRO, "where": "2026 Dedicated Utility Budget, summary page",
                    "quote": "2026 Dedicated Utility Budget … Total Appropriations 11,780,271.20", "doc": "2026 introduced budget"},
      grade="A", as_of="2026-05-05",
      ev=[("assign", "PW", "Water Department Foreman"), ("page", BUDGET_INTRO, "2026 Dedicated Utility Budget", 0, 40)]),
    N("RECYCLING", "Recycling and leaf collection", "division", "PW", "DPW_OPS",
      "Recycling collection, leaf pickup and disposal fees.", short="Recycling & leaves",
      budget=[(36, "Recycling:", 3), (36, "Tipping Fees", 1)], grade="A", as_of="2026-05-05",
      ev=[("assign", "PW", "Recycling Program")]),
    N("PARKING", "Municipal parking lots and meters", "division", "PW", "DPW_OPS",
      "Maintains Township parking lots and meters.", short="Parking lots & meters",
      budget=[(43, "Parking Lot and Meter Maintenace:", 2)], budget_url=BUDGET_INTRO, grade="A", as_of="2026-05-05",
      ev=[("assign", "PW", "Municipal Parking Lots")]),
    N("STREET_LIGHTING", "Street lighting", "division", "PW", "DPW_OPS",
      "Street lights, paid from the unclassified utilities lines.", budget=[(49, "Street Lighting", 1)], grade="A", as_of="2026-05-05",
      ev=[("assign", "PW", "Street Lighting")]),
    N("ENGINEERING", "Engineering Department", "office", "PW", "DEPT_PW",
      "Engineering, surveying, and inspection of public improvements; flood-zone information.",
      head_title="Municipal Engineer", head_name="Pennoni Associates (consulting engineer)",
      budget=[(35, "Engineering Services and Cost:", 2)], grade="A", as_of="2026-10-17", records="127",
      ev=[("page", tp("engineering-department"), "Departments / Public Works / Engineering Department", 0, 120),
          ("assign", "PW", "Municipal Engineer")]),
    N("GREENUTLEY", "Greenutley (Go Green Committee)", "committee", "PW", "DEPT_PW",
      "The Township's green committee: the Board, staff from all five departments and residents; runs the farmers market and garden plots.",
      head_title="Under the auspices of", head_name="Joseph P. Scarpelli",
      members=[{"name": "John V. Kelly III", "seat": "Mayor"}, {"name": "Thomas J. Evans", "seat": "Commissioner"},
               {"name": "Alphonse Petracco", "seat": "Commissioner"}, {"name": "Joseph P. Scarpelli", "seat": "Commissioner"},
               {"name": "Mauro G. Tucci", "seat": "Commissioner"}],
      members_by_title=["Representatives of all five departments", "Community members"], grade="A", as_of="2026-10-06",
      ev=[("page", tp("greenutley"), "The committee is currently under the auspices of Commissioner Dr. Joseph P. Scarpelli", 0, 40),
          ("assign", "PW", "Go Green Initiative")]),
    N("ENV_CONSERVATION", "Nutley Environmental Conservation Committee", "committee", "PW", "DEPT_PW",
      "Committee assigned to Public Works.", short="Environmental Conservation Committee", status="assigned", grade="A", as_of="2024-05-21",
      ev=[("assign", "PW", "Nutley Environmental Conservation Committee")]),

    # ---- Parks & Public Property (Tucci)
    N("RECREATION", "Recreation Department", "office", "PPP", "DEPT_PPP",
      "Youth sports, recreation programs and the recreation center.", head_title="Superintendent of Parks and Recreation (title)",
      budget=[(37, "Recreation Deparment:", 2)], grade="A", as_of="2026-10-17",
      ev=[("page", tp("recreation"), "Departments / Parks and Recreation / Recreation Programs", 0, 30),
          ("assign", "PPP", "Superintendent of Parks and Recreation")]),
    N("PARKS", "Parks and playgrounds", "division", "PPP", "DEPT_PPP",
      "Park maintenance, fields and playgrounds.", budget=[(38, "Parks and Playgrounds:", 2), (38, "Debris Removal:", 1)],
      head_title="General Park Supervisor (title)", grade="A", as_of="2026-05-05",
      ev=[("assign", "PPP", "General Park Supervisor")]),
    N("BUILDINGS", "Public buildings and grounds", "division", "PPP", "DEPT_PPP",
      "Maintains Town Hall and other Township buildings.", short="Buildings & grounds",
      head_title="Supervisor of Buildings and Grounds (title)", budget=[(37, "Public Buildings and Grounds:", 2)], grade="A", as_of="2026-05-05",
      ev=[("assign", "PPP", "Supervisor of Buildings and Grounds")]),
    N("SHADE_TREE_DIV", "Shade Tree Division", "division", "PPP", "DEPT_PPP",
      "Township tree crews: planting, pruning and removal.", head_title="Shade Tree Supervisor (title)",
      budget=[(37, "Shade Tree Commission:", 2)], grade="A", as_of="2026-07-07",
      ev=[("assign", "PPP", "Shade Tree Supervisor")], notes="The budget line is titled \"Shade Tree Commission\"; it pays the division's staff."),
    N("SHADE_TREE_COMMITTEE", "Shade Tree Advisory Committee", "committee", "PPP", "DEPT_PPP",
      "Five resident members who advise on the Township's trees.", short="Shade Tree Committee",
      head_title="Chairman", head_name="Greg Palma", appointed_by="The Director of Parks & Public Property appoints all five members (Ord. 3547).",
      legal_basis="Ord. 3547 (adopted May 7, 2024).", meets="Monthly (meetings portal calendar 695); monthly reports to the Board.",
      members=[{"name": "Greg Palma", "seat": "Chairman", "term_end": "5/1/2023 (as shown)"}, {"name": "Anthony Biondi, Jr.", "seat": "Member"},
               {"name": "Joseph Cocuzza", "seat": "Member"}, {"name": "Cheryl Kozyra", "seat": "Member"}, {"name": "Denis Williams", "seat": "Member"}],
      grade="A", as_of="2026-07-07", records="95;96;171",
      ev=[("page", tp("shade-tree-committee"), "All members of the Shade Tree Advisory Committee shall be appointed by the Director of Parks and Public Property", 0, 0),
          ("assign", "PPP", "Shade Tree Committee")],
      notes="The roster shows every term as expired on 5/1/2023."),
    N("IT", "Office of Information Technology", "office", "PPP", "DEPT_PPP",
      "Township computers, network, phones and cybersecurity.", short="Information Technology",
      head_title="Chief Technology Officer", head_name="Jason M. Kirk", budget=[(37, "Information Services:", 2)], grade="A", as_of="2026-10-17", records="39",
      ev=[("assign", "PPP", "Information Technology"), ("page", tp("office-of-information-technology-contact-information"), "Jason M. Kirk Chief Technology Officer", 0, 0)],
      notes="The Township website lists IT as its own office; Res. 123-24 and the budget both place it under Parks & Public Property."),
    N("SENIORS", "Senior citizen services and transportation", "office", "PPP", "DEPT_PPP",
      "Senior programs, the senior center and senior and jitney transportation.", short="Senior services",
      head_title="Senior Citizen Coordinator (title)", budget=[(45, "Senior Citizens Transportation:", 2)], budget_url=BUDGET_INTRO,
      grade="A", as_of="2026-10-17",
      ev=[("assign", "PPP", "Senior Citizen Transportation Program"), ("page", tp("senior-citizen-programs-and-activities"), "Senior Citizen Activities", 0, 40)]),
    N("ADULT_DAY", "Adult day care", "division", "PPP", "SENIORS",
      "Adult day program assigned to Parks & Public Property.", status="assigned", grade="A", as_of="2024-05-21",
      ev=[("assign", "PPP", "Adult Day Care Supervisor")]),
    N("INSURANCE", "Insurance and employee benefits", "office", "PPP", "DEPT_PPP",
      "Employee health and dental insurance, workers' compensation and liability coverage through the joint insurance funds.", short="Insurance & benefits",
      head_title="Benefits Coordinator (title)",
      budget=[(38, "Group Insurance Plan for Employees", 1), (38, "Other Liability Insurance Premiums", 1), (38, "Workers Compensation Insurance", 1),
              (38, "Insurance Administration", 1), (38, "Health Benefits Waiver", 1), (54, "Group Insurance Plan for Employees", 1)],
      grade="A", as_of="2026-05-05", ev=[("assign", "PPP", "All Insurance/Liability Matters")]),
    N("HR", "Human Resources", "office", "PPP", "DEPT_PPP",
      "Personnel administration, assigned to Parks & Public Property.", status="assigned", grade="A", as_of="2024-05-21",
      ev=[("assign", "PPP", "Human Resources")]),
    N("MEMORIAL_PARKWAY", "Nutley Memorial Parkway Committee", "committee", "PPP", "DEPT_PPP",
      "Committee for the Memorial Parkway.", short="Memorial Parkway Committee", status="assigned", grade="A", as_of="2024-05-21",
      ev=[("assign", "PPP", "Nutley Memorial Parkway Committee")]),

    # ---- appointed by the Board as a whole
    N("TWP_ATTORNEY", "Township Attorney", "professional", "BOC", "BOC",
      "Legal adviser to the Mayor, the Board and Township boards; reviews contracts, ordinances and resolutions.",
      head_title="Township Attorney", head_name="Jonathan J. Bruno, Esq.",
      appointed_by="Board of Commissioners (Res. 170-26, May 20, 2026 to May 15, 2028; sponsored by Mayor Kelly)",
      budget=[(39, "Township Attorney:", 2)], grade="A", as_of="2026-07-07", records="106",
      ev=[("act", "170-26"), ("page", tp("legal-department"), "serves as the legal authority to both the Mayor and the Board of Commissioners", 30, 60)],
      notes="His law firm's own page says he is a partner at Bruno and Ferraro (grade C)."),
    N("PROSECUTOR", "Municipal Prosecutor", "professional", "BOC", "BOC",
      "Prosecutes cases in the Municipal Court.", head_title="Municipal Prosecutor", head_name="Raymond Reddin",
      appointed_by="Board of Commissioners (Res. 22-26, sponsored by Mayor Kelly)", budget=[(39, "Municipal Prosecutor:", 2)],
      grade="A", as_of="2026-02-03", ev=[("act", "22-26")]),
    N("PUBLIC_DEFENDER", "Public Defender", "professional", "BOC", "BOC",
      "Represents defendants in the Municipal Court who cannot afford a lawyer.", head_title="Public Defender", head_name="Joseph Donatiello",
      appointed_by="Board of Commissioners (Res. 23-26, sponsored by Mayor Kelly)", budget=[(33, "Public Defender:", 2)],
      grade="A", as_of="2026-02-03", ev=[("act", "23-26"), ("assign", "MAYOR", "Public Defender")],
      notes="Res. 127-24 assigns the Public Defender to the Mayor; the budget carries the line under Public Safety."),
    N("AUDITOR", "Nisivoccia LLP (auditor)", "professional", "BOC", "BOC",
      "Registered Municipal Accountant: the annual audit.", short="Auditor · Nisivoccia",
      appointed_by="Board of Commissioners (Res. 277-25, for 2026; sponsored by Comm. Evans)", budget=[(32, "Annual Audit:", 1)],
      grade="A", as_of="2025-10-21", ev=[("act", "277-25")]),
    N("BOND_COUNSEL", "Hawkins Delafield & Wood LLP (bond counsel)", "professional", "BOC", "BOC",
      "Bond counsel for 2026, not to exceed $17,500.", short="Bond counsel · Hawkins Delafield",
      appointed_by="Board of Commissioners (Res. 117-26; sponsored by Comm. Evans)", grade="A", as_of="2026-05-05", ev=[("act", "117-26")]),
    N("PENNONI", "Pennoni Associates (engineering)", "professional", "BOC", "BOC",
      "General engineering services for 2026, not to exceed $165,000; its engineer serves as Municipal Engineer and as Planning Board engineer.",
      short="Engineer · Pennoni", appointed_by="Board of Commissioners, non-fair-and-open contract (Res. 374-25 and 95-26; sponsored by Comm. Scarpelli)",
      grade="A", as_of="2026-04-21", records="127", ev=[("act", "374-25"), ("act", "95-26")]),
    N("INGLESINO", "Inglesino Taylor, LLC (special development counsel)", "professional", "BOC", "BOC",
      "Three 2026 contracts, up to $185,000 in all: special development counsel (up to $95,000, billed at $295 an hour), compliance and OPRA/OPMA counsel (up to $75,000) and affordable-housing counsel (up to $15,000).", short="Counsel · Inglesino Taylor",
      appointed_by="Board of Commissioners (Res. 361-25 and 103-26, sponsored by Mayor Kelly; Res. 300-25 and 301-25, sponsored by Comm. Evans)", grade="A", as_of="2026-04-21", records="112-115",
      ev=[("act", "361-25"), ("act", "301-25"), ("act", "300-25"), ("act", "103-26")]),
    N("FAR_PLANNING", "FAR Planning, LLC (redevelopment planner)", "professional", "BOC", "BOC",
      "Planning and architectural review for the ON3 (former Roche) and Franklin Avenue redevelopment areas.", short="Redevelopment planner · FAR",
      appointed_by="Board of Commissioners (Res. 359-25, 360-25 and 210-26; sponsored by Mayor Kelly)", grade="A", as_of="2026-08-04",
      ev=[("act", "360-25"), ("act", "210-26")]),
    N("OTOOLE", "O'Toole Scrivo, LLC (ON3 and land-use counsel)", "professional", "BOC", "BOC",
      "Four 2026 contracts, up to $112,000 in all: ON3 redevelopment counsel (up to $35,000), municipal tax counsel (up to $42,000), employment counsel (up to $25,000) and land-use counsel (up to $10,000).", short="Counsel · O'Toole Scrivo",
      appointed_by="Board of Commissioners (Res. 321-25, sponsored by Mayor Kelly; Res. 299-25, 320-25 and 28-26, sponsored by Comm. Evans)", grade="A", as_of="2026-06-04",
      ev=[("act", "321-25"), ("act", "299-25"), ("act", "320-25"), ("act", "28-26")]),
    N("RICCI", "Ricci Planning (planner)", "professional", "BOC", "BOC",
      "Planning expert for Zoning Board applications (Board of Commissioners contract) and the Planning Board's planner.", short="Planner · Ricci Planning",
      appointed_by="Board of Commissioners (Res. 356-25, sponsored by Mayor Kelly; Res. 318-25 and 319-25 for affordable-housing and zoning-ordinance work, sponsored by Comm. Evans); Planning Board each January", grade="A", as_of="2026-01-07",
      ev=[("act", "356-25"), ("act", "318-25"), ("act", "319-25"), ("tie", "T0103")]),
    N("MILLENNIUM", "Millennium Strategies, LLC (grants)", "professional", "BOC", "BOC",
      "Grant consulting for 2026, not to exceed $43,200.", short="Grants · Millennium Strategies",
      appointed_by="Board of Commissioners, non-fair-and-open (Res. 8-26; sponsored by Comm. Evans)", grade="A", as_of="2026-01-20", records="123;276",
      ev=[("act", "8-26")]),
    N("BANKER_GROUP", "The Banker Group, LLC (financial impact)", "professional", "BOC", "BOC",
      "Financial-impact advisor on redevelopment, 2022–2026.", short="Financial impact · Banker Group",
      appointed_by="Board of Commissioners (Res. 53-22, 51-23, 225-24, 89-25, 34-26; sponsored by Comm. Evans)", grade="A", as_of="2026-03-03",
      ev=[("act", "34-26"), ("tie", "T0313")]),
    N("NW_FINANCIAL", "NW Financial Group, LLC (financial consultant)", "professional", "BOC", "BOC",
      "Special consultant on continuing-disclosure audits and the use of shared-services funds.", short="Financial consultant · NW Financial",
      appointed_by="Board of Commissioners (Res. 280-25, 175-26; sponsored by Comm. Evans)", grade="A", as_of="2026-07-21",
      ev=[("act", "175-26"), ("act", "280-25")]),
    N("APPRAISER", "Appraisal Systems, Inc. (appraiser)", "professional", "BOC", "BOC",
      "Real-estate appraisals for added assessments, not to exceed $5,000.", short="Appraiser · Appraisal Systems",
      appointed_by="Board of Commissioners (Res. 180-26; sponsored by Comm. Evans)", grade="A", as_of="2026-07-21", ev=[("act", "180-26")]),
    N("HOPLITE", "Hoplite Communications (5G consultant)", "professional", "BOC", "BOC",
      "Telecommunications consultant for 2026, not to exceed $7,000.", short="5G consultant · Hoplite",
      appointed_by="Board of Commissioners (Res. 357-25; sponsored by Mayor Kelly)", grade="A", as_of="2025-12-16", ev=[("act", "357-25")]),
    N("KMC", "King, Moench & Collins LLP (environmental counsel)", "professional", "BOC", "BOC",
      "Environmental-law counsel, 2025–26, not to exceed $15,000.", short="Environmental counsel · KMC",
      appointed_by="Board of Commissioners (Res. 243-25)", grade="A", as_of="2025-09-16", ev=[("tie", "T0247")]),
    N("GACCIONE", "Gaccione & Pomaco, P.C. (litigation counsel)", "professional", "BOC", "BOC",
      "Outside litigation counsel for one lawsuit against the Township, not to exceed $7,500.", short="Litigation counsel · Gaccione",
      appointed_by="Board of Commissioners, non-fair-and-open (Res. 358-25; sponsored by Mayor Kelly)", grade="A", as_of="2025-12-16",
      ev=[("page", "https://evogov.s3.us-west-2.amazonaws.com/meetings/20/agendas/36268.pdf", "Outside Litigation Counsel to represent the Township", 0, 0, "2025-12-16")]),
    N("LABOR_COUNSEL", "Antonelli, Kantor & Rivera (labor counsel)", "professional", "BOC", "BOC",
      "Labor counsel for 2026, not to exceed $75,000.", short="Labor counsel · Antonelli Kantor",
      appointed_by="Board of Commissioners (Res. 322-25; sponsored by Comm. Petracco)", grade="A", as_of="2025-11-17", ev=[("act", "322-25")]),
    N("GRECO", "Thomas Greco Publishing, Inc. (public relations)", "professional", "BOC", "BOC",
      "Up to $84,000, Nov 1, 2025 to Oct 31, 2026. The agenda calls it local public relations and media support; the contract notice describes consulting on government relations, mainly for the Hoffmann-La Roche site redevelopment.", short="Consultant · Greco Publishing",
      appointed_by="Board of Commissioners, without competitive bidding (Res. 282-25; sponsored by Mayor Kelly)", grade="A", as_of="2025-10-21",
      ev=[("page", "https://www.nutleynj.org/media/Public%20Notices/2025/2025%20Contracts%20Awarded%20Reso%20277-25%20279-25%20280-25%20282-25%20283-25.pdf", "Consulting services in matters related to government relations", 0, 120, "2025-10-21"), ("act", "282-25")]),
    N("HENDRICKS", "Hendricks Appraisal Company (tax appeals)", "professional", "BOC", "BOC",
      "Real-estate appraisals, tax appeals and tax court appearances for 2026, not to exceed $25,000.", short="Tax-appeal appraiser · Hendricks",
      appointed_by="Board of Commissioners (Res. 298-25; sponsored by Comm. Evans)", grade="A", as_of="2025-11-05", ev=[("act", "298-25")]),
    N("PRIMEPOINT", "Primepoint, LLC (payroll and benefits compliance)", "professional", "BOC", "BOC",
      "Payroll, benefits, pension and ACA compliance reporting, not to exceed $35,000.", short="Payroll compliance · Primepoint",
      appointed_by="Board of Commissioners, fair and open (Res. 219-26; sponsored by Comm. Evans)", grade="A", as_of="2026-09-01", ev=[("act", "219-26"), ("act", "251-25")]),
    N("GTBM", "GTBM, Inc. (court e-ticket program)", "professional", "BOC", "BOC",
      "Municipal Court e-ticket program for 2026, not expected to exceed $45,000.", short="Court e-tickets · GTBM",
      appointed_by="Board of Commissioners, non-fair-and-open (Res. 336-25 and 97-26; sponsored by Comm. Petracco)", grade="A", as_of="2026-04-21", ev=[("act", "97-26"), ("act", "336-25")]),
    N("BOWMAN", "Bowman Consulting Group (survey)", "professional", "BOC", "BOC",
      "Topographic survey services, $7,850.", short="Survey · Bowman",
      appointed_by="Board of Commissioners (Res. 304-25; sponsored by Mayor Kelly)", grade="A", as_of="2025-11-05", ev=[("act", "304-25")]),
    N("FRANZONE", "Franzone Consulting, LLC (construction closeout)", "professional", "BOC", "BOC",
      "Consultant on closing out a construction project, $2,975.", short="Closeout consultant · Franzone",
      appointed_by="Board of Commissioners (Res. 146-26; sponsored by Comm. Petracco)", grade="A", as_of="2026-06-04", ev=[("act", "146-26")]),
    N("DASSA", "Dassa-Haines Architectural Group (architect)", "professional", "BOC", "BOC",
      "Architectural services for Township building renovations: Fire headquarters and the Chestnut Street fire station, the Health Department, the Monsignor Owens field house.", short="Architect · Dassa-Haines",
      appointed_by="Board of Commissioners (Res. 265-25, 54-26, 119-26, 123-26, 131-26, 245-26; sponsored by Comm. Tucci)", grade="A", as_of="2026-09-15", records="118-120",
      ev=[("act", "119-26"), ("act", "123-26"), ("act", "245-26")]),
    N("VIRIDIAN", "Viridian Environmental Consultants", "professional", "BOC", "BOC",
      "Wetland evaluation and permitting for a Memorial Park project.", short="Wetlands · Viridian",
      appointed_by="Board of Commissioners (Res. 37-26; sponsored by Comm. Tucci)", grade="A", as_of="2026-03-03", ev=[("act", "37-26")]),

    # ---- outside bodies
    N("BOE", "Nutley Board of Education", "outside_body", "OUTSIDE", "", short="Board of Education", function=
      "The separately elected school board. It leases the Township's 777 Bloomfield Avenue building, and reimburses the Township for physician services, bulk waste removal and fiber-optic cable.",
      head_title="President", head_name="Salvatore Ferraro",
      members=[{"name": "Salvatore Ferraro", "seat": "President"}, {"name": "Salvatore Balsamo", "seat": "Vice President"},
               {"name": "Thomas D'Elia", "seat": "Member"}, {"name": "Lisa Danchak-Martin", "seat": "Member"},
               {"name": "Steffan R. Delpiano", "seat": "Member"}, {"name": "Daniel Fraginals", "seat": "Member"},
               {"name": "Stephen Gilberti", "seat": "Member"}, {"name": "Teri Quirk", "seat": "Member"},
               {"name": "Nicholas Scotti", "seat": "Member"}],
      appointed_by="Elected by Nutley voters (nine members).",
      grade="A", as_of="2026-10-17", records="14-23;144",
      ev=[("page", "https://www.nutleyschools.org/district/boe/members", "Members of the Board of Education Mr. Salvatore Ferraro, President", 0, 40),
          ("page", BUDGET, "Nutley Board of Education - Physician Services", 0, 150)]),
    N("NJDOE", "NJ Department of Education (State Monitor)", "outside_body", "OUTSIDE", "BOE",
      "Assigned a State Monitor with fiscal control over the school district from May 6, 2024.", short="NJ Dept. of Education",
      grade="A", as_of="2024-05-07", records="144;270",
      ev=[("page", "https://www.nutleyschools.org/news/2024-05-07/district-update-may-7th", "has assigned the district a State Monitor, effective May 6, 2024", 40, 0, "2024-05-07")]),
    N("ESSEX", "Essex County", "outside_body", "OUTSIDE", "",
      "Administers Nutley's federal block grant and the Municipal Alliance grant, shares environmental-health services, and hosts the county Mayors' Conference.",
      grade="A", as_of="2026-09-01", records="181;318",
      ev=[("page", "https://www.nutleynj.org/meetingfiles/98490/agendas/bfc72d5c44774e8da4c34aff331eeb2c.pdf", "Shared Services Agreement with the County of Essex for CEHA", 0, 50, "2026-09-01"),
          ("assign", "MAYOR", "Essex County Mayor's Conference")]),
    N("PVSC", "Passaic Valley Sewerage Commission", "outside_body", "OUTSIDE", "",
      "Regional sewer authority that treats Nutley's sewage; the water and sewer utility pays its annual charge.", short="Passaic Valley Sewerage Comm.",
      grade="A", as_of="2026-05-05", records="139;252;384",
      ev=[("assign", "PW", "Passaic Valley Sewer Commission"), ("page", BUDGET_INTRO, "Passaic Valley Sewer Commission", 0, 40),
          ("bill", r"PASSAIC\s+VALLEY\s+SEW")]),
    N("JIF", "Suburban Metro Joint Insurance Fund", "outside_body", "OUTSIDE", "",
      "Insurance pool of 13 municipal bodies, Nutley among them; with the Municipal Excess Liability fund it covers the Township's liability and workers' compensation.",
      short="Suburban Metro JIF", grade="A", as_of="2025-06-03", records="455",
      ev=[("assign", "PPP", "The Joint Insurance Fund"), ("page", tp("commissioner-mauro-g-tucci"), "Joint Insurance Fund", 60, 120)]),
    N("MEL", "Municipal Excess Liability Joint Insurance Fund", "outside_body", "OUTSIDE", "",
      "Statewide excess-liability pool above the local joint insurance fund.", short="Municipal Excess Liability fund",
      grade="A", as_of="2024-05-21", ev=[("assign", "PPP", "The Municipal Excess Liability Fund")]),
    N("DCA", "NJ Department of Community Affairs, Division of Local Government Services", "outside_body", "OUTSIDE", "",
      "Reviews municipal budgets, debt and audits. In 2025 it granted $250,000, applied for by the Township, for urgent school renovations.", short="NJ DCA (Local Government Services)",
      grade="A", as_of="2026-05-05", records="527-529",
      ev=[("act", "217-25")]),
    N("NJDOT", "NJ Department of Transportation", "outside_body", "OUTSIDE", "",
      "Transportation Trust Fund road grant ($422,179, added to the 2025 budget).", short="NJ Dept. of Transportation",
      grade="A", as_of="2026-05-05", ev=[("page", BUDGET_INTRO, "NJ DOT - Transportation Trust Fund", 0, 40)]),
    N("NJDEP", "NJ Department of Environmental Protection", "outside_body", "OUTSIDE", "",
      "Grants for the Father Glotzbach Park inclusive playground, Clean Communities and recycling tonnage (added to the 2025 budget).", short="NJ Dept. of Environmental Protection",
      grade="A", as_of="2026-05-05", ev=[("page", BUDGET_INTRO, "NJ Department of Environmental Protection", 0, 60)]),
    N("NJ_AG", "NJ Attorney General's Office (Law & Public Safety)", "outside_body", "OUTSIDE", "",
      "Safe and Secure Communities grant for police, accepted Aug 18, 2026.", short="NJ Attorney General's Office",
      grade="A", as_of="2026-08-18", ev=[("act", "215-26")]),
    N("NJDWSC", "North Jersey District Water Supply Commission", "outside_body", "OUTSIDE", "",
      "Regional wholesale water supplier; the water utility buys water from it.", short="North Jersey Water Supply Comm.",
      grade="A", as_of="2026-06-16", ev=[("bill", r"NORTH\s+JERSEY\s+DIST")]),
    N("PVWC", "Passaic Valley Water Commission", "outside_body", "OUTSIDE", "",
      "Regional water supplier paid by the water utility.", short="Passaic Valley Water Comm.",
      grade="A", as_of="2026-10-06", ev=[("bill", r"PASSAIC\s+VALLEY\s+WATER")]),
    N("ECUA", "Essex County Utilities Authority", "outside_body", "OUTSIDE", "",
      "County authority that takes the Township's solid waste for disposal; paid from the Public Affairs section of the bill lists.", short="Essex County Utilities Authority",
      grade="A", as_of="2026-08-18", ev=[("bill", r"ESSEX\s+(CTY\.?|COUNTY)\s+UTIL")]),
    N("NJ_PENSIONS", "NJ Division of Pensions and Benefits", "outside_body", "OUTSIDE", "",
      "State agency that runs the pension systems for Township employees (Police & Fire Retirement System, Public Employees' Retirement System) and the State Health Benefits Program.",
      short="NJ Pensions & Benefits", grade="A", as_of="2026-10-06",
      ev=[("bill", r"NJSHBP|STATE\s+HEALTH\s+BEN"), ("bill", r"POLICE\s*&\s*FIRE\s+RETIRE|PUBLIC\s+EMPLOYEES\s+RET")],
      notes="Grouped as one body: the pension systems and the health-benefits program are all run by the Division."),
    N("MENTAL_HEALTH", "Community Mental Health Services of Belleville, Bloomfield & Nutley", "outside_body", "OUTSIDE", "",
      "Regional mental-health provider assigned to Public Affairs; the budget carries a $20,000 mental-health program contract.", short="Community Mental Health Services",
      grade="A", as_of="2025-12-02", ev=[("assign", "PAH", "Community Mental Health Services of Belleville")]),
    N("FAMILY_SERVICE", "Nutley Family Service Bureau", "outside_body", "OUTSIDE", "",
      "Local counseling and family-services agency funded through the Public Affairs budget.", short="Nutley Family Service Bureau",
      grade="A", as_of="2026-08-18", ev=[("assign", "PAH", "Services of Nutley Family Service Bureau")]),
    N("RESCUE_SQUAD", "Nutley Volunteer Emergency & Rescue Squad", "outside_body", "OUTSIDE", "",
      "Volunteer ambulance squad assigned to Public Safety.", short="Volunteer Rescue Squad",
      grade="A", as_of="2025-01-21", ev=[("assign", "PS", "Volunteer Emergency & Rescue Squad")]),
]

# Cross-ties (the tree ties come from each node's parent).
LINKS = [
    ("VOTERS", "BOC", "elects", "elect all five", "", [("page", tp("Mayor-John-V-Kelly-III"), "Elected in May 2020", 0, 50)]),
    ("BOC", "ZBA", "appoints", "appoints members", "Municipal Land Use Law", [("page", tp("zoning-board-of-adjustment"), "appointed by the governing body", 60, 0)]),
    ("KELLY", "PLANNING_BOARD", "appoints", "Mayor appoints most seats", "N.J.S.A. 40:55D-23", [("tie", "T0050")]),
    ("KELLY", "LIBRARY_BOARD", "appoints", "Mayor appoints trustees", "N.J.S.A. 40:54-9", [("page", tp("library-board-of-trustees"), "five citizens appointed by the Mayor", 0, 0)]),
    ("KELLY", "RENT_BOARD", "appoints", "Mayor appoints members", "", [("page", tp("rent-leveling-board"), "Members are appointed by the Mayor", 0, 0)]),
    ("KELLY", "HPC", "appoints", "Mayor re-appointed Chair", "", [("tie", "T0108")]),
    ("TUCCI", "SHADE_TREE_COMMITTEE", "appoints", "Director appoints all five", "Ord. 3547", [("tie", "T0086")]),
    ("PETRACCO", "FIRE", "appoints", "Director appoints Fire Chief", "Ord. 3507", [("tie", "T0133")]),
    ("PETRACCO", "EMERGENCY_COUNCILS", "appoints", "sponsors appointments", "Res. 372-24", [("act", "372-24")]),
    ("PETRACCO", "SLEO", "appoints", "sponsors annual appointments", "", [("tie", "T0135")]),
    ("EVANS", "ONE_NUTLEY", "leads", "led the committee", "", [("page", tp("news/post/23287/"), "Commissioner Tom Evans, moved to break that cycle, utilizing the established One Nutley Committee", 0, 60, "2026-09-28")]),
    ("EVANS", "HOUSING_LIAISON", "appoints", "sponsored appointment", "Res. 220-26", [("tie", "T0125")]),
    ("BOC", "CDBG", "appoints", "names representatives yearly", "Res. 355-25", [("act", "355-25")]),
    ("BOC", "COURT", "appoints", "appoints the judge (term to May 2027)", "Res. 130-24", [("res", "130-24", "Alan J. Genitempo be reappointed Municipal Judge")]),
    ("PROSECUTOR", "COURT", "serves", "prosecutes cases", "", [("act", "22-26")]),
    ("PUBLIC_DEFENDER", "COURT", "serves", "defends cases", "", [("act", "23-26")]),
    ("PUBLIC_DEFENDER", "MAYOR_PORTFOLIO", "part_of", "assigned to the Mayor", "Res. 127-24", [("assign", "MAYOR", "Public Defender")]),
    ("PENNONI", "ENGINEERING", "serves", "Municipal Engineer", "", [("tie", "T0146")]),
    ("PENNONI", "PLANNING_BOARD", "serves", "board engineer", "", [("tie", "T0146")]),
    ("RICCI", "PLANNING_BOARD", "serves", "board planner", "", [("tie", "T0103")]),
    ("RICCI", "ZBA", "serves", "reviews applications", "Res. 356-25", [("act", "356-25")]),
    ("AUDITOR", "TREASURER", "serves", "audits the books", "Res. 277-25", [("act", "277-25")]),
    ("GTBM", "COURT", "serves", "e-ticket program", "Res. 97-26", [("act", "97-26")]),
    ("HENDRICKS", "ASSESSOR", "serves", "tax-appeal appraisals", "Res. 298-25", [("act", "298-25")]),
    ("OTOOLE", "ASSESSOR", "serves", "municipal tax counsel", "Res. 299-25", [("act", "299-25")]),
    ("PRIMEPOINT", "TREASURER", "serves", "payroll compliance", "Res. 219-26", [("act", "219-26")]),
    ("MILLENNIUM", "TREASURER", "serves", "grant-writer line", "Res. 8-26", [("act", "8-26")]),
    ("INGLESINO", "REDEVELOPMENT_LINE", "serves", "development counsel", "", [("act", "361-25")]),
    ("FAR_PLANNING", "REDEVELOPMENT_LINE", "serves", "redevelopment planner", "", [("act", "360-25")]),
    ("OTOOLE", "REDEVELOPMENT_LINE", "serves", "ON3 counsel", "", [("act", "140-26")]),
    ("BOE", "DEPT_RF", "pays", "777 lease · $220,000 (2026)", "", [("page", BUDGET_INTRO, "BOE Lease Payment", 0, 40)]),
    ("BOE", "BOC", "pays", "reimburses shared services · $62,808 (2026)", "", [("page", BUDGET, "Nutley Board of Education - Physician Services", 0, 150)]),
    ("ONE_NUTLEY", "BOE", "shared_service", "shared-services agreement", "Res. 138-23", [("page", "https://evogov.s3.us-west-2.amazonaws.com/meetings/20/resolution/543.pdf", "shared service", 120, 120, "2023-06-08")]),
    ("NJDOE", "BOE", "regulates", "State Monitor (fiscal control)", "", [("page", "https://www.nutleyschools.org/news/2024-05-07/district-update-may-7th", "has assigned the district a State Monitor, effective May 6, 2024", 40, 0, "2024-05-07")]),
    ("DCA", "BOC", "regulates", "reviews budgets and audits", "", [("page", "https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Audits/2024%20Audit.pdf", "The budgets are submitted to the governing body and the Division of Local Government Services", 0, 0, "2025")]),
    ("DCA", "ONE_NUTLEY", "funds", "school renovation grant · $250,000 (2025)", "Res. 217-25", [("act", "217-25")]),
    ("ESSEX", "CDBG", "funds", "block grants · 2025", "", [("page", BUDGET, "Community Development Block Grant", 0, 40)]),
    ("ESSEX", "ALLIANCE", "funds", "Alliance grant · $10,500", "Res. 193-26", [("act", "193-26")]),
    ("ESSEX", "HEALTH", "shared_service", "CEHA environmental health", "2026", [("page", "https://www.nutleynj.org/meetingfiles/98490/agendas/bfc72d5c44774e8da4c34aff331eeb2c.pdf", "Shared Services Agreement with the County of Essex for CEHA", 0, 50, "2026-09-01")]),
    ("KELLY", "ESSEX", "member_of", "county Mayors' Conference", "Res. 127-24", [("assign", "MAYOR", "Essex County Mayor's Conference")]),
    ("WATER_SEWER", "PVSC", "pays", "sewer charge · $5,064,993 (2026)", "", [("page", BUDGET_INTRO, "Passaic Valley Sewer Commission", 0, 40)]),
    ("INSURANCE", "JIF", "member_of", "insured through the JIF", "Res. 123-24", [("assign", "PPP", "The Joint Insurance Fund")]),
    ("INSURANCE", "MEL", "member_of", "excess liability cover", "Res. 123-24", [("assign", "PPP", "The Municipal Excess Liability Fund")]),
    ("TUCCI", "JIF", "chairs", "chairman (official bio)", "", [("page", tp("commissioner-mauro-g-tucci"), "Joint Insurance Fund", 60, 120)]),
    ("WATER_SEWER", "NJDWSC", "pays", "water purchases · {total} ({span})", "", [("bill", r"NORTH\s+JERSEY\s+DIST")]),
    ("WATER_SEWER", "PVWC", "pays", "water purchases · {total} ({span})", "", [("bill", r"PASSAIC\s+VALLEY\s+WATER")]),
    ("GARBAGE", "ECUA", "pays", "waste disposal · {total} ({span})", "", [("bill", r"ESSEX\s+(CTY\.?|COUNTY)\s+UTIL")]),
    ("INSURANCE", "NJ_PENSIONS", "pays", "employee health plan · {total} ({span})", "", [("bill", r"NJSHBP|STATE\s+HEALTH\s+BEN")]),
    ("DEPT_RF", "NJ_PENSIONS", "pays", "pension contributions · {total} ({span})", "", [("bill", r"POLICE\s*&\s*FIRE\s+RETIRE|PUBLIC\s+EMPLOYEES\s+RET")]),
    ("INSURANCE", "JIF", "pays", "insurance pool · {total} ({span})", "", [("bill", r"SUBURBAN\s+METRO")]),
    ("DEPT_RF", "ESSEX", "pays", "county taxes passed on · {total} ({span})", "", [("bill", r"^COUNTY\s+OF\s+ESSEX(,\s*NEW\s+JERSEY)?$")]),
    ("DEPT_RF", "BOE", "pays", "school taxes passed on · {total} ({span})", "", [("bill", r"TREASURER\s+OF\s+SCHOOL")]),
    ("DEPT_PAH", "LIBRARY_BOARD", "pays", "library funding · {total} ({span})", "", [("bill", r"NUTLEY\s+FREE\s+PUBLIC\s+LIB")]),
    ("NJDOT", "ROADS", "funds", "road grant · $422,179 (2025)", "", [("page", BUDGET_INTRO, "NJ DOT - Transportation Trust Fund", 0, 40)]),
    ("NJDEP", "PARKS", "funds", "playground grant · $403,000 (2025)", "", [("page", BUDGET_INTRO, "Father Glotzback Park Inclusive Playground", 0, 40)]),
    ("NJDEP", "RECYCLING", "funds", "recycling grants (2025)", "", [("page", BUDGET_INTRO, "Recycling Tonnage", 0, 30)]),
    ("NJ_AG", "POLICE", "funds", "Safe and Secure · $45,150", "Res. 215-26", [("act", "215-26")]),
    ("DEPT_PAH", "FAMILY_SERVICE", "pays", "services contract · $75,000", "", [("page", BUDGET, "Services of Nutley Family Services Bureau", 0, 40)]),
    ("DEPT_PAH", "MENTAL_HEALTH", "oversees", "assigned to Public Affairs", "Res. 126-24", [("assign", "PAH", "Community Mental Health Services of Belleville")]),
    ("DEPT_PS", "RESCUE_SQUAD", "oversees", "assigned to Public Safety", "Res. 125-24", [("assign", "PS", "Volunteer Emergency & Rescue Squad")]),
    ("DEPT_PW", "PVSC", "oversees", "PVSC matters assigned to PW", "Res. 124-24", [("assign", "PW", "Passaic Valley Sewer Commission")]),
]

# Roles are grouped by name. Where no document itself links two roles held under
# the same name, the person carries a note instead of an asserted identity.
SAME_NAME = {
    "salvatore ferraro": "The Board of Education presidency is matched to the Township's Assistant Director of Public Works by name only; no document read here states they are the same person.",
    "jason m kirk": "The Rent Leveling Board alternate has the same name as the Chief Technology Officer; no document states they are the same person.",
    "kathy rempusheski": "The Planning Board alternate has the same name as the former Qualified Purchasing Agent, who retired in 2025.",
}
FIRM = re.compile(r"\b(Associates|LLC|L\.L\.C|Inc|Group|LLP|P\.C|Company|Publishing|Planning|Consult)", re.I)
HONOR = re.compile(r"\b(Mr|Mrs|Ms|Dr|Hon|Comm|Esq|JMC)\.?(?=\s|,|$)", re.I)


def person_key(name):
    n = HONOR.sub("", re.sub(r",\s*(Esq\.?|JMC)\b", "", name)).replace("’", "'")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z ]", "", n.lower())).strip()


def people_index(nodes, links):
    people = {}

    def add(name, nid, role, url, grade):
        name = re.sub(r",\s*(Esq\.?|JMC)$", "", name.strip()).strip()
        if not name or FIRM.search(name):
            return
        k = person_key(name)
        p = people.setdefault(k, {"name": name, "roles": [], "note": SAME_NAME.get(k, "")})
        if len(name) > len(p["name"]):
            p["name"] = name
        same = next((r for r in p["roles"] if r["id"] == nid), None)
        if not same:
            p["roles"].append({"id": nid, "role": role, "url": url, "grade": grade})
        elif role.lower() in same["role"].lower():
            pass
        elif same["role"].lower() in role.lower():
            same["role"] = role
        else:
            same["role"] = f"{same['role']} · {role}"

    for n in nodes:
        url = n["evidence"][0]["url"] if n["evidence"] else ""
        if n.get("head_name") and n["kind"] not in ("commissioner",):
            add(n["head_name"], n["id"], n.get("head_title") or "Head", url, n["grade"])
        for m in n.get("members", []):
            add(m["name"], n["id"], m.get("seat") or "Member", url, n["grade"])
        for pr in n.get("professionals", []):
            add(pr["name"].split(",")[0], n["id"], pr["role"], pr["url"], "A")
    names = {n["id"]: n for n in nodes}
    for l in links:
        src = names[l["from"]]
        if src["kind"] == "commissioner" and l["type"] in ("chairs", "member_of", "leads") and l["to"] != "BOC":
            add(src["head_name"], l["to"], l["label"], l["evidence_url"], l["grade"])
    out = sorted(people.values(), key=lambda p: (p["name"].replace(" Jr.", "").replace(" Sr.", "").replace(" III", "").split()[-1], p["name"]))
    return out


QUESTIONS = [
    "Deputy Mayor: the research files call Comm. Evans Deputy Mayor, but the 2026 agendas list him as Commissioner and no resolution naming a Deputy Mayor after May 2024 was found.",
    "Historic Preservation Committee: not listed in any 2024 portfolio resolution; placed with the Mayor because the Mayor appoints its members and its budget line follows the Mayors Office section.",
    "Shade Tree Committee: every term on the Township roster is shown as expired on May 1, 2023, although the committee still reports to the Board each month.",
    "Thirteen committees and programs appear only in the May 2024 portfolio assignment, with no activity in the 2025–26 meeting files (for example the Veterans' Council, Care Committee and Citizens Advisory Group). They are drawn in grey italics.",
    "Public Defender: Res. 127-24 assigns the office to the Mayor, while the 2026 budget carries its line under Public Safety.",
]


# ---------------------------------------------------------------- build

def build(repo, work):
    docs = Docs(work)
    rs = Resolver(repo, docs)
    out_nodes = []
    for n in NODES:
        n = dict(n)
        specs = n.pop("ev")
        n["evidence"] = [rs.ev(s) for s in specs]
        if "budget" in n:
            n["budget"] = budget(docs, n.pop("budget"), n.pop("budget_url", BUDGET))
        elif "budget_fixed" in n:
            n["budget"] = n.pop("budget_fixed")
            if not flex("Total Appropriations 11,780,271.20").search(docs.text(n["budget"]["url"])):
                raise SystemExit("utility total not found")
        n.pop("budget_url", None)
        n["budget_2026"] = n["budget"]["label"] if n.get("budget") else ""
        pros = []
        for p in n.pop("professionals", []):
            e = rs.ev(("act", p["ev"][4:]) if p["ev"].startswith("act:") else ("tie", p["ev"]))
            pros.append(dict(role=p["role"], name=p["name"], url=e["url"], quote=e["quote"]))
        n["professionals"] = pros
        n.setdefault("status", "active")
        n["status_note"] = ASSIGNED_NOTE if n["status"] == "assigned" else ""
        for k in ("short", "head_title", "head_name", "appointed_by", "legal_basis", "meets", "notes", "records"):
            n.setdefault(k, "")
        n.setdefault("members", [])
        n.setdefault("members_by_title", [])
        out_nodes.append(n)
    for d in (n for n in out_nodes if n["kind"] == "department"):
        lines = [x for x in out_nodes if x["portfolio"] == d["portfolio"] and x.get("budget")]
        total = sum(x["budget"]["amount"] for x in lines)
        d["wedge_budget"] = {"amount": total, "label": f"${total:,.0f}",
                             "note": f"Sum of the {len(lines)} budget lines attached to areas in this wedge (2026 budget). Not an official department total."}
    ids = {n["id"] for n in out_nodes}
    for n in out_nodes:
        if n["parent"] and n["parent"] not in ids:
            raise SystemExit(f"{n['id']}: unknown parent {n['parent']}")
    links = []
    for n in out_nodes:  # structural ties, so every node is linked
        if n["parent"] and n["id"] != "BOC":
            if n["kind"] == "commissioner":
                continue
            rel = "part_of"
            src, dst = n["parent"], n["id"]
            label = {"department": "one of five departments", "professional": "appointed by the Board"}.get(n["kind"], "part of")
            links.append(dict(**{"from": src, "to": dst}, type=rel, label=label, authority="", evidence_url=n["evidence"][0]["url"],
                              quote=n["evidence"][0]["quote"], grade=n["grade"], tree=True))
    for c, d in (("KELLY", "DEPT_PAH"), ("EVANS", "DEPT_RF"), ("PETRACCO", "DEPT_PS"), ("SCARPELLI", "DEPT_PW"), ("TUCCI", "DEPT_PPP")):
        e = next(x for x in out_nodes if x["id"] == c)["evidence"][-1]
        links.append({"from": c, "to": d, "type": "heads", "label": "directs", "authority": e["doc"], "evidence_url": e["url"], "quote": e["quote"], "grade": "A", "tree": True})
        links.append({"from": c, "to": "BOC", "type": "member_of", "label": "1 of 5 votes", "authority": "", "evidence_url": e["url"], "quote": e["quote"], "grade": "A", "tree": True})
    for src, dst, typ, label, auth, specs in LINKS:
        if src not in ids or dst not in ids:
            raise SystemExit(f"link {src}>{dst}: unknown node")
        e = rs.ev(specs[0])
        if "{total}" in label:
            label = label.format(total=e["total_label"], span=e["span"])
        links.append({"from": src, "to": dst, "type": typ, "label": label, "authority": auth or e.get("doc", ""), "evidence_url": e["url"], "quote": e["quote"], "grade": "A"})
    meta = {
        "checked": CHECKED,
        "explorer_url": EXPLORER,
        "voters_arc": "Nutley voters elect all five · every four years",
        "lede": ("Nutley is run under the Walsh Act: voters elect five commissioners, who meet as the Board of Commissioners "
                 "and each direct one department. This web shows every current office, board, appointed professional and "
                 "outside body, attached to the commissioner or body that oversees or appoints it. Select any point to see who "
                 "runs it, who appoints it, what it costs in the 2026 budget, and the document that places it there. Below the web, "
                 "every area is listed with its members, and every named person with all of their roles."),
        "footer": (f"An independent analysis, not a publication of the Township of Nutley. Placements come from the Board's "
                   f"portfolio resolutions of May 21, 2024 (Res. 116-24 to 127-24, still in force), Township web pages, 2025–26 "
                   f"resolutions and rosters, and the 2026 adopted budget. Every quote was matched word for word against its "
                   f"source on {CHECKED}."),
        "questions": QUESTIONS,
    }
    people = people_index(out_nodes, links)
    meta["people_note"] = ("Everyone named in an official role on this web: commissioners, department heads, board and committee "
                           "members, the Board of Education, and board attorneys and planners. Staff below department-head level "
                           "appear by job title only. Roles are grouped by name; where no document links two roles held under the "
                           "same name, the entry says so.")
    return {"meta": meta, "nodes": out_nodes, "links": links, "people": people}


def main():
    repo, work = sys.argv[1], sys.argv[2]
    data = build(repo, work)
    with open(os.path.join(repo, "data", "government-web.json"), "w") as f:
        json.dump(data, f, indent=1, ensure_ascii=False)
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    page = open(os.path.join(repo, "scripts", "web_template.html")).read().replace("__WEB_JSON__", payload)
    if len(sys.argv) > 3:
        with open(sys.argv[3], "w") as f:
            f.write(page)
    head = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            '<style>body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n')
    standalone = head + page.replace("</style>\n", "</style>\n</head>\n<body>\n", 1) + "\n</body>\n</html>\n"
    with open(os.path.join(repo, "analysis", "government-web.html"), "w") as f:
        f.write(standalone)
    kinds = {}
    for n in data["nodes"]:
        kinds[n["kind"]] = kinds.get(n["kind"], 0) + 1
    print(f"{len(data['nodes'])} nodes {kinds}; {len(data['links'])} links; {len(data['people'])} people; all quotes matched")


if __name__ == "__main__":
    main()
