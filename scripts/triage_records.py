"""Sort the 550 spreadsheet records into review tiers, without judging claims.

Usage: python3 -I scripts/triage_records.py REPO WORK_DIR

For each record this measures what can be checked mechanically:
  - whether its cited links are cached and readable,
  - how many of its checkable terms (resolution and ordinance numbers, dollar
    amounts, person and company names) appear in the cited documents
    (from WORK_DIR/vpackets/autocheck.csv, written by record_packets.py),
  - whether each resolution or ordinance it cites exists in the Township's
    2021-2026 actions catalog, and whether the catalog's year matches the
    record's date,
  - whether it uses kinship, motive or other characterizing language that
    needs a person's review before anything is drawn,
  - which areas of the government web it concerns (name match, a guide only).

Writes research/record-triage.csv (no free text from the records) and prints
the tier counts. Tiers:
  done        claim-by-claim review finished (research/record-verification.csv)
  light       links work and at least 70% of checkable terms are in the cited documents
  review      links work but only 30-70% of terms are found, or a cited action is missing
  full        under 30% of terms found, or no cited link is readable
  judgment    no checkable terms: analysis or characterization only
"""
import csv
import json
import os
import re
import sys

KINSHIP = re.compile(r"\b(brother|sister|cousin|nephew|niece|uncle|aunt|wife|husband|spouse|son|daughter|father|mother|in-law|related to|relative|family)\b", re.I)
MOTIVE = re.compile(r"\b(connection that helped|helped (him|her|them)|favor|favour|patronage|machine|loyal|reward|crony|cartel|insider|steer|kickback|quid|abuse|unlawful|illegal|corrupt|gatekeeper|power broker)\b", re.I)
ACTION = re.compile(r"(?:Res(?:olution)?s?\.?|R)\s*#?\s*(\d{1,3}-\d{2})\b|Ord(?:inance)?s?\.?\s*#?\s*(3[456]\d\d)\b")


def main():
    repo, work = sys.argv[1], sys.argv[2]
    sheet = list(csv.reader(open(os.path.join(work, "sheet.csv"))))
    auto = {int(r["record"]): r for r in csv.DictReader(open(os.path.join(work, "vpackets", "autocheck.csv")))}
    done = {int(r["record"]): r for r in csv.DictReader(open(os.path.join(repo, "research", "record-verification.csv")))}
    acts = {}
    for a in csv.DictReader(open(os.path.join(repo, "research", "actions.csv"))):
        acts.setdefault(a["number"], []).append(a)
    web = json.load(open(os.path.join(repo, "data", "government-web.json")))
    # name keys for the web areas: the area's own name and its head's surname
    keys = []
    for n in web["nodes"]:
        if n["kind"] in ("electorate",):
            continue
        for k in {n["name"].split(" (")[0], n.get("short") or ""}:
            if len(k) > 5:
                keys.append((re.compile(r"\b" + re.escape(k) + r"\b", re.I), n["id"]))
    out, tiers = [], {}
    for row in sheet[1:]:
        m = re.match(r"#?(\d+)", row[0].strip()) if row else None
        if not m:
            continue
        rid = int(m.group(1))
        text = " ".join(row[1:10])
        a = auto.get(rid, {})
        terms, found = int(a.get("terms", 0) or 0), int(a.get("terms_found_in_cited", 0) or 0)
        cited, cited_ok = int(a.get("cited_urls", 0) or 0), int(a.get("cited_ok", 0) or 0)
        cites = [x or y for x, y in ACTION.findall(text)]
        in_cat = [c for c in cites if c in acts]
        year = re.search(r"\b(20[12]\d)\b", row[8] if len(row) > 8 else "")
        year_ok = [c for c in in_cat if year and any(x["meeting_date"][:4] == year.group(1) or x["year"] == year.group(1) for x in acts[c])]
        share = found / terms if terms else None
        if rid in done:
            tier = "done"
        elif not terms:
            tier = "judgment"
        elif cited_ok == 0 or (share is not None and share < 0.3):
            tier = "full"
        elif share < 0.7 or len(in_cat) < len(cites):
            tier = "review"
        else:
            tier = "light"
        areas = sorted({nid for rx, nid in keys if rx.search(text)})
        tiers[tier] = tiers.get(tier, 0) + 1
        out.append({
            "record": rid, "category": row[1].strip()[:60], "tier": tier,
            "verdict": done[rid]["verdict"] if rid in done else "",
            "cited_links": cited, "cited_readable": cited_ok, "terms": terms, "terms_found": found,
            "share_found": f"{share:.2f}" if share is not None else "",
            "actions_cited": len(cites), "actions_in_catalog": len(in_cat), "action_year_matches": len(year_ok),
            "kinship_language": "yes" if KINSHIP.search(text) else "",
            "motive_language": "yes" if MOTIVE.search(text) else "",
            "web_areas": ";".join(areas),
        })
    with open(os.path.join(repo, "research", "record-triage.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0]))
        w.writeheader()
        w.writerows(out)
    print(len(out), "records;", dict(sorted(tiers.items(), key=lambda x: -x[1])))
    print("kinship language:", sum(1 for r in out if r["kinship_language"]), "· motive language:", sum(1 for r in out if r["motive_language"]),
          "· mapped to a web area:", sum(1 for r in out if r["web_areas"]))


if __name__ == "__main__":
    main()
