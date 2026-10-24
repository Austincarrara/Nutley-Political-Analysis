"""Same-surname scan across Nutley public roles and vendor principals.

A shared surname is a lead, not a finding: it never states or implies kinship. This script lists the surnames that
appear on two or more different people among the roles the naming policy allows to be named (officials, department
heads, board members, appointed professionals, and vendors' named principals). Rank-and-file staff are counted, never
named. Pairs that a document already ties together (research/family-ties.csv) are marked so they are not mistaken for
leads.

usage: python3 -I scripts/family_leads.py            writes research/family-leads.csv and prints a summary
       imported by scripts/build_graph.py            scan() returns the rows and the summary counts
"""
import collections
import csv
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = lambda *p: os.path.join(ROOT, *p)

NAMED_CLASSES = {
    "elected official", "department head / official", "board or committee member", "appointed professional",
}
PROFESSIONAL_TITLE = re.compile(r"attorney|engineer|planner|counsel", re.I)
SUFFIX = {"jr", "sr", "ii", "iii", "iv"}

# Pairs that documents already tie together: surname -> (tie id, what the documents say, grade, first names covered).
# A surname counts as documented only if every nameable person who has it is covered; otherwise it stays a lead.
DOCUMENTED = {
    "scarpelli": ("FT01", "official bio and an organization's statement: Commissioner and son", "B", {"joseph", "salvatore"}),
    "tucci": ("FT02", "Commissioner's own statement: brother", "A", {"mauro", "gerard"}),
    "kozyra": ("FT06", "a trustee's bio names her husband Barry; the full names match the roster (inference)", "C", {"barry", "cheryl"}),
}

SETTLE = ("Ask the Municipal Clerk for the Financial Disclosure Statements (public records) and any nepotism or "
          "conflict certifications; ask the person. A shared surname alone settles nothing.")

COLS = ["surname", "status", "named_people", "n_named", "n_rank_and_file", "documented_in", "grade", "what_would_settle_it"]


def core(name):
    """Drop credentials after the first comma: "Joseph L. Haines, AIA, PP" -> "Joseph L. Haines"."""
    return name.split(",")[0].strip()


def surname(name):
    parts = [p for p in re.sub(r"[.,]", " ", core(name)).split() if p.lower() not in SUFFIX]
    return parts[-1].lower() if parts else ""


def person_key(name):
    parts = [p.lower() for p in re.sub(r"[.,]", " ", core(name)).split() if p.lower() not in SUFFIX]
    if not parts:
        return ""
    # first token + last token ignores middle names and initials: "John V. Kelly, III" == "John Kelly"
    return parts[0] + " " + parts[-1]


def load_people():
    people = {}  # key -> dict
    for r in csv.DictReader(open(R("research", "staff-roster.csv"), encoding="utf-8")):
        name = r["name"].strip()
        if not name:
            continue
        rc = r["role_class"]
        named = rc in NAMED_CLASSES or (rc == "board professional/staff" and PROFESSIONAL_TITLE.search(r["title"]))
        k = person_key(name)
        p = people.setdefault(k, dict(name=name, surname=surname(name), named=False, roles=[], refs=[]))
        p["named"] = p["named"] or bool(named)
        if named:
            p["roles"].append(f'{r["title"].split(";")[0].strip()} ({r["body"][:40].strip()})')
        p["refs"].append(r["row_id"])
    for r in csv.DictReader(open(R("research", "vendor-owners.csv"), encoding="utf-8")):
        name = r["person"].strip()
        if not name:
            continue
        k = person_key(name)
        p = people.setdefault(k, dict(name=name, surname=surname(name), named=False, roles=[], refs=[]))
        p["named"] = True
        p["roles"].append(f'principal or party: {r["entity"][:48]}')
        p["refs"].append(r["owner_id"])
    return people


def scan():
    """Rows for research/family-leads.csv and the counts the page quotes."""
    people = load_people()
    by_surname = collections.defaultdict(list)
    for p in people.values():
        by_surname[p["surname"]].append(p)

    out, n_shared, n_pairs, n_one = [], 0, 0, 0
    for s, ps in sorted(by_surname.items()):
        if len(ps) < 2:
            continue
        n_shared += 1
        named = [p for p in ps if p["named"]]
        if not named:
            continue
        if len(named) < 2:
            n_one += 1  # one person in a nameable role plus rank-and-file staff: counted, never listed
            continue
        n_pairs += 1
        doc = DOCUMENTED.get(s)
        if doc and not {p["name"].split()[0].lower() for p in named} <= doc[3]:
            doc = None
        out.append(dict(
            surname=s.title(),
            status=f"documented tie, grade {doc[2]} (not a lead)" if doc else "lead, name only",
            named_people="; ".join(f'{p["name"]} ({", ".join(dict.fromkeys(p["roles"]))[:110]}) [{",".join(dict.fromkeys(p["refs"]))[:40]}]' for p in named),
            n_named=len(named),
            n_rank_and_file=len(ps) - len(named),
            documented_in=(doc[0] + ": " + doc[1]) if doc else "",
            grade=doc[2] if doc else "D",
            what_would_settle_it=SETTLE,
        ))
    out.sort(key=lambda r: (-r["n_named"], r["surname"]))
    summary = dict(
        people=len(people), nameable=sum(1 for p in people.values() if p["named"]), shared_surnames=n_shared, one_nameable_only=n_one,
        nameable_pairs=n_pairs, leads=sum(1 for r in out if r["status"].startswith("lead")), documented=sum(1 for r in out if r["status"].startswith("documented")),
        lead_surnames=[r["surname"] for r in out if r["status"].startswith("lead")],
    )
    return out, summary


def main():
    out, s = scan()
    with open(R("research", "family-leads.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    print(f"{s['people']} distinct people in the roster and the vendor-principal table ({s['nameable']} in roles that may be named)")
    print(f"{s['shared_surnames']} surnames are shared by two or more different people")
    print(f"{s['one_nameable_only']} of those pair one person in a nameable role with rank-and-file staff only (counted, not listed)")
    print(f"{s['nameable_pairs']} have two or more people in nameable roles: {s['leads']} are leads on name alone, {s['documented']} are already documented")
    print(f"{len(out)} rows written to research/family-leads.csv")


if __name__ == "__main__":
    main()
