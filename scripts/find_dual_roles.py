"""List people whose name appears in more than one government or in both a staff job and a board seat.

Matching is by first + last name only, so every hit is a *candidate*: it says "same name", not
"same person". research/dual-roles.csv records what evidence exists for each.

Usage: python3 -I find_dual_roles.py research/staff-roster.csv
"""
import csv, collections, sys

STAFFISH = {"staff", "supervisory", "command / supervisory", "department head / official", "supervisor", "appointed professional"}
BOARDISH = {"board or committee member", "board professional/staff"}


def arena(r):
    c = r["role_class"]
    if c in BOARDISH:
        return "board seat"
    if c.startswith("committee appointment"):
        return "appointed committee"
    if c == "elected official":
        return "elected"
    return "staff job"


def main(path):
    rows = list(csv.DictReader(open(path, encoding="utf-8")))
    by = collections.defaultdict(list)
    for r in rows:
        by[r["name_key"]].append(r)
    for key, rs in sorted(by.items()):
        govs = {r["government"] for r in rs}
        arenas = {(r["government"], arena(r)) for r in rs}
        kinds = {arena(r) for r in rs}
        if len(govs) >= 2 or ("staff job" in kinds and "board seat" in kinds):
            print(f"== {key}")
            for r in rs:
                print(f"   {r['row_id']} {r['name']} | {r['title'][:55]} | {r['government'][:22]} | {r['body'][:34]} | {arena(r)}")


if __name__ == "__main__":
    main(sys.argv[1])
