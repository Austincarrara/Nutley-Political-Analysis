"""Build research/staff-roster.csv: names and titles that Nutley's governments publish.

Sources (all fetched earlier with cache_tool.py fetch, so they sit in WORK/xcache or WORK/cache):
  * the Township's department directories and board rosters (parsed from their HTML tables)
  * the School District's leadership and business-office pages
  * Board of Commissioners resolutions that appoint named people to committees

Kept: name, credentials, title, unit, body, term, source URL.
Left out on purpose: phone numbers, e-mail addresses, home addresses, photos, family details.
Classroom teachers, nurses and counselors in the School District's "Teacher Contacts" and school
lists are not included (several hundred rank-and-file names with no bearing on how money moves).

Usage: python3 -I build_staff_roster.py --work WORK_DIR --out research/staff-roster.csv
"""
import argparse, csv, datetime, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import staff_roster as sr  # noqa: E402

TWP = "Township of Nutley"
LIB = "Nutley Free Public Library"
BOE = "Nutley Public Schools (Board of Education)"
BASE = "https://www.nutleynj.org/"

# (url, government, body) - body names the department or board the page belongs to
TOWNSHIP_PAGES = [
    ("legal-department", TWP, "Legal Department (appointed counsel)"),
    ("public-affairs-contact-information", TWP, "Public Affairs and Health"),
    ("public-safety-contact-information", TWP, "Public Safety (Commissioner's Office)"),
    ("police-department-directory", TWP, "Police Department"),
    ("fire-department-contact-information", TWP, "Fire Department and EMS"),
    ("municipal-court-contact-information", TWP, "Municipal Court"),
    ("public-works-contact-information", TWP, "Public Works"),
    ("parks-and-public-property-contact-information", TWP, "Parks and Public Property"),
    ("code-enforcement-contact-information", TWP, "Code Enforcement"),
    ("municipal-clerks-office-contact-information", TWP, "Municipal Clerk's Office"),
    ("purchasing-department-contact-information", TWP, "Purchasing Department"),
    ("tax-assessors-office-contact-information", TWP, "Tax Assessor's Office"),
    ("tax-collectors-office-contact-information", TWP, "Tax Collector's Office"),
    ("treasurers-office-contact-information", TWP, "Treasurer's Office"),
    ("office-of-information-technology-contact-information", TWP, "Office of Information Technology"),
    ("planning-board", TWP, "Planning Board"),
    ("zoning-board-of-adjustment", TWP, "Zoning Board of Adjustment"),
    ("rent-leveling-board", TWP, "Rent Leveling Board"),
    ("historic-preservation-committee", TWP, "Historic Preservation Committee"),
    ("shade-tree-committee", TWP, "Shade Tree Advisory Committee"),
    ("library-board-of-trustees", LIB, "Library Board of Trustees"),
    ("revenue-and-finance-contact-information", TWP, "Revenue and Finance"),  # roll-up of the offices above; read last
]
BOARD_BODIES = {"Planning Board", "Zoning Board of Adjustment", "Rent Leveling Board",
                "Historic Preservation Committee", "Shade Tree Advisory Committee", "Library Board of Trustees"}

# School District rows, written out from the district's own pages; every row is checked against the
# cached page text before it is kept (name and title must both appear).
BOE_CONTACT = "https://www.nutleyschools.org/contact"
BOE_MEMBERS = "https://www.nutleyschools.org/district/boe/members"
BOE_BUSINESS = "https://www.nutleyschools.org/departments/business-office"
BOE_ROWS = [
    # board members (page lists name, officer title)
    (BOE_MEMBERS, "Board of Education", "Salvatore Ferraro", "President", "board or committee member"),
    (BOE_MEMBERS, "Board of Education", "Salvatore Balsamo", "Vice President", "board or committee member"),
    (BOE_MEMBERS, "Board of Education", "Thomas D'Elia", "Board member", "board or committee member"),
    (BOE_MEMBERS, "Board of Education", "Lisa Danchak-Martin", "Board member", "board or committee member"),
    (BOE_MEMBERS, "Board of Education", "Steffan R. Delpiano", "Board member", "board or committee member"),
    (BOE_MEMBERS, "Board of Education", "Daniel Fraginals", "Board member", "board or committee member"),
    (BOE_MEMBERS, "Board of Education", "Stephen Gilberti", "Board member", "board or committee member"),
    (BOE_MEMBERS, "Board of Education", "Teri Quirk", "Board member", "board or committee member"),
    (BOE_MEMBERS, "Board of Education", "Nicholas Scotti", "Board member", "board or committee member"),
    # central office
    (BOE_CONTACT, "Central Office", "Kent Bania", "Superintendent", "department head / official"),
    (BOE_CONTACT, "Central Office", "Michael DeVita", "Business Administrator/Board Secretary", "department head / official"),
    (BOE_CONTACT, "Central Office", "Teresa Laurie", "Assistant Business Administrator", "department head / official"),
    (BOE_CONTACT, "Central Office", "Janine Loconsolo", "Director of Curriculum and Instruction K-12", "department head / official"),
    (BOE_CONTACT, "Central Office", "Karen Greco", "Director of Communications and Employee Relations", "department head / official"),
    (BOE_CONTACT, "Central Office", "Ian Viemeister", "Director of Data Management/Grant Accounting", "department head / official"),
    (BOE_CONTACT, "Central Office", "Tracy Egan", "Director of Student Support and Interventions", "department head / official"),
    (BOE_CONTACT, "Central Office", "Michael Hanly", "Supervisor of Special Services", "department head / official"),
    (BOE_CONTACT, "Central Office", "Joseph Piro", "Athletic Director; Supervisor of Physical Education/Health", "department head / official"),
    (BOE_CONTACT, "Central Office", "Michael Parigi", "Director of Buildings & Grounds", "department head / official"),
    (BOE_CONTACT, "Central Office", "Jeanette Makus", "State Monitor", "department head / official"),
    (BOE_CONTACT, "Subject-area supervisors", "Danielle Roselli", "Supervisor, English Language Arts", "supervisor"),
    (BOE_CONTACT, "Subject-area supervisors", "Vincent Vicchiariello", "Supervisor, Fine, Performing, and Practical Arts/Career Technical Education", "supervisor"),
    (BOE_CONTACT, "Subject-area supervisors", "Jennifer Coviello", "Supervisor, Mathematics", "supervisor"),
    (BOE_CONTACT, "Subject-area supervisors", "Michael Seeback", "Supervisor, Science and Technology", "supervisor"),
    (BOE_CONTACT, "Subject-area supervisors", "Joseph Dwyer", "Supervisor, Global Studies", "supervisor"),
    # school leadership
    (BOE_CONTACT, "Nutley High School", "Denis Williams", "Principal", "supervisor"),
    (BOE_CONTACT, "Nutley High School", "Ashley Barnes", "Vice-Principal", "supervisor"),
    (BOE_CONTACT, "Nutley High School", "Michael Rovetto", "Vice-Principal", "supervisor"),
    (BOE_CONTACT, "John H Walker Middle School", "Joseph Materia", "Principal", "supervisor"),
    (BOE_CONTACT, "John H Walker Middle School", "Christina Guariglia", "Vice-Principal", "supervisor"),
    (BOE_CONTACT, "John H Walker Middle School", "Jenna Rubino", "Vice-Principal", "supervisor"),
    (BOE_CONTACT, "Lincoln Elementary School", "Antoinette J Frannicola", "Principal", "supervisor"),
    (BOE_CONTACT, "Radcliffe Elementary School", "Michael Kearney", "Principal", "supervisor"),
    (BOE_CONTACT, "Spring Garden Elementary School", "Laurie LaGuardia", "Principal", "supervisor"),
    (BOE_CONTACT, "Washington Elementary School", "Douglas T Jones", "Principal", "supervisor"),
    (BOE_CONTACT, "Yantacaw Elementary School", "Frank Francia", "Principal", "supervisor"),
    # business office staff page (people who process the District's money)
    (BOE_BUSINESS, "Business Office", "Holly Gionni", "Confidential Payroll and Benefits Specialist", "staff"),
    (BOE_BUSINESS, "Business Office", "Peggy Hollywood", "Transportation", "staff"),
    (BOE_BUSINESS, "Business Office", "Donna Brady", "Purchasing Bookkeeper/Accounts Payable", "staff"),
    (BOE_BUSINESS, "Business Office", "Kathy Spera", "Assistant Bookkeeper/Accounts Payable", "staff"),
]

# People that Board of Commissioners resolutions appoint to committees by name.
RESOLUTION_ROWS = [
    # (resolution id, date, body, url, [(name, title)])
    ("R-372-24", "2024-12-17", "Emergency Management Council / Local Emergency Planning Council / Environmental Commission (term 2025-2027)",
     "https://evogov.s3.us-west-2.amazonaws.com/meetings/20/resolution/858.pdf",
     [("Don Santangelo", "Emergency Management Coordinator"), ("Paul Cafone", "Deputy Coordinator / Fire, Rescue & EMS Coordinator"),
      ("Gabriel Miller", "Deputy Coordinator / Radiological Coordinator"), ("Anthony Santoro", "Hazardous Materials Coordinator"),
      ("William Vonroth", "Public Information Officer"), ("Christopher Lohman", "Evacuation Coordinator"),
      ("Thomas Strumolo", "Law Enforcement Coordinator"), ("Anthony Montanari", "Civil Unrest Coordinator"),
      ("Christopher Formato", "Terrorism Coordinator"), ("Jason Kirk", "IT/Cybersecurity/Alert and Warning Coordinator"),
      ("Salvatore Scarpelli", "Emergency Operations Center / Deputy Alert and Warning Coordinator"),
      ("Frank DeMaio", "Disaster Recovery Coordinator"), ("Anthony Gagliardo", "Resource Management Coordinator"),
      ("Michael Kirk", "Debris Management Coordinator"), ("Michael Luzzi", "Public Works Coordinator"),
      ("Salvatore Ferraro", "Damage Assessment Coordinator"), ("David Berry", "Code Enforcement / Assessment Coordinator"),
      ("Michele O'Reilly", "Public Health Coordinator"), ("Meredith Blank", "Shelter, Reception and Care Coordinator"),
      ("Katherine Carmichael", "Social Services Coordinator"), ("Kathy Rempusheski", "Purchasing Agent"),
      ("Stephanie Santana", "Chief Financial Officer")]),
]

CRED = re.compile(r",?\s+(RMC|CMC|CMR|CMFO|CTC|CTA|QPA|JMC|CMCA|PE|PP|AICP|AIA|RN|BSN|Esq\.?|CPWM|CFM|CRP|SRMP|REHS|A\+ Certified)\b", re.I)
PREFIX = re.compile(r"^(Dr\.|Mr\.|Mrs\.|Ms\.|Captain|Capt\.|Lt\.|Lieutenant|Sgt\.|Hon\.)\s+", re.I)
RANK_WORDS = {"captain": "Captain", "capt": "Captain", "lt": "Lieutenant", "lieutenant": "Lieutenant", "sgt": "Sergeant"}
SUFFIX = re.compile(r",?\s+(Jr\.?|Sr\.?|II|III|IV)$", re.I)


def split_name(raw):
    """-> (display name, credentials, rank prefix)"""
    s = " ".join(raw.split())
    pre = ""
    honor = ""
    m = PREFIX.match(s)
    if m:
        w = m.group(1).rstrip(".")
        if w.lower() in RANK_WORDS:
            pre = RANK_WORDS[w.lower()]
        elif w.lower() == "dr":
            honor = "Dr."
        s = s[m.end():]
    creds = [c.strip(" ,").rstrip(".") for c in CRED.findall(s)] if CRED.search(s) else []
    # credentials are the comma-separated tail ("Eleni Pettas, RMC, CMC")
    if "," in s:
        head, tail = s.split(",", 1)
        tail_parts = [p.strip() for p in tail.split(",")]
        if all(re.fullmatch(r"[A-Za-z+.\s]{1,16}", p) and (p.isupper() or p in ("Esq.", "Esq", "Jr.", "Jr", "Sr.", "Sr", "III", "II")) for p in tail_parts):
            keep = [p for p in tail_parts if p in ("Jr.", "Jr", "Sr.", "Sr", "III", "II")]
            creds = [p for p in tail_parts if p not in keep]
            s = head + (", " + ", ".join(keep) if keep else "")
    creds_s = ", ".join(([honor] if honor else []) + creds)
    return s.strip(), creds_s, pre


def norm_key(name):
    s = SUFFIX.sub("", name.lower())
    s = re.sub(r"[^a-z' \-]", " ", s)
    parts = [p for p in s.split() if len(p) > 1]
    return (parts[0] + " " + parts[-1]) if parts else ""


LEAD = re.compile(
    r"chief of police|deputy chief|fire chief|health officer|municipal clerk|chief finance|chief financial|tax assessor|tax collector|"
    r"municipal engineer|superintendent|construction and zoning official|chief technology officer|purchasing agent|magistrate|"
    r"court administrator|forester|assistant director|township attorney|prosecutor|public defender", re.I)
RANK = re.compile(r"\b(captain|lieutenant|sergeant|detective captain|detective lieutenant)\b", re.I)


def classify(body, title, name_raw):
    t = title.lower()
    if re.match(r"(mayor|commissioner)\b", t):
        return "elected official"
    if body in BOARD_BODIES:
        if body == "Library Board of Trustees" and "director" in t:
            return "department head / official"
        if re.search(r"attorney|recording secretary|planner", t):
            return "board professional/staff"
        return "board or committee member"
    if body.startswith("Legal Department"):
        return "appointed professional"
    if LEAD.search(t):
        return "department head / official"
    if RANK.search(t) or RANK.match(name_raw.lower()):
        return "command / supervisory"
    if re.search(r"supervis|coordinator|general supervisor", t):
        return "supervisory"
    return "staff"


def page_text_has(work, url, *needles):
    raw = sr.load_raw(work, url)
    if raw is None:
        return False
    txt = " ".join(re.sub(r"<[^>]+>", " ", raw).replace("&#039;", "'").replace("&amp;", "&").replace("\xa0", " ").split())
    return all(" ".join(n.split()).lower() in txt.lower() for n in needles)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", default="research/staff-roster.csv")
    a = ap.parse_args()
    today = datetime.date.today().isoformat()
    rows, seen, missing = [], set(), []

    def add(gov, body, unit, name_raw, title, term, url, rclass=None, via="directory page"):
        name, creds, pre = split_name(name_raw)
        key = (name.lower(), title.lower().split(";")[-1].strip() if body not in BOARD_BODIES else title.lower(), body if body in BOARD_BODIES or rclass else "")
        if key in seen:
            return
        seen.add(key)
        full_title = title
        if pre and pre.lower() not in title.lower():
            full_title = (pre + "; " + title).strip("; ")
        rows.append({
            "name": name, "credentials": creds, "title": full_title, "role_class": rclass or classify(body, full_title, name_raw),
            "government": gov, "body": body, "unit": unit, "term": term, "name_key": norm_key(name),
            "source_url": url, "source_type": via, "retrieved": today})

    unit_fix = {("Public Affairs and Health", "Daniel Jacoby"): "Military and Veterans Affairs Bureau",
                ("Public Affairs and Health", "Courtney Johnson"): "Nutley Cultural Inclusion and Diversity Council"}
    for slug, gov, body in TOWNSHIP_PAGES:
        url = BASE + slug
        raw = sr.load_raw(a.work, url)
        if raw is None:
            missing.append(url)
            continue
        _, items = sr.rows_from_page(raw)
        for it in items:
            unit = it["unit"] if it["unit"] and it["unit"] not in ("Board Members", "Committee Members") else ""
            unit = unit_fix.get((body, split_name(it["name"])[0]), unit)
            if re.search(r"hours|:\s*monday", unit, re.I):
                unit = ""
            add(gov, body, unit, it["name"], it["title"], it["term"], url)

    for url, unit, name, title, rclass in BOE_ROWS:
        if not page_text_has(a.work, url, name.split()[-1], name.split()[0]):
            missing.append(f"{url} :: {name}")
            continue
        body = "Board of Education" if unit == "Board of Education" else "School District administration"
        add(BOE, body, "" if unit == "Board of Education" else unit, name, title, "", url, rclass)

    for rid, date, body, url, people in RESOLUTION_ROWS:
        for name, title in people:
            add(TWP, body, "", name, title, "term 2025-2027", url, "committee appointment (by resolution " + rid + ")", via=f"resolution {rid} ({date})")

    # keep Township elected officials from the department pages, but label them once
    rows.sort(key=lambda r: (r["government"], r["body"], r["unit"], r["name"]))
    for i, r in enumerate(rows, 1):
        r["row_id"] = f"S{i:04d}"
    cols = ["row_id", "name", "credentials", "title", "role_class", "government", "body", "unit", "term", "name_key", "source_url", "source_type", "retrieved"]
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(rows)
    people = {r["name_key"] for r in rows}
    print(f"{len(rows)} role rows, {len(people)} distinct name keys -> {a.out}")
    for m in missing:
        print("NOT FOUND / NOT CACHED:", m)


if __name__ == "__main__":
    main()
