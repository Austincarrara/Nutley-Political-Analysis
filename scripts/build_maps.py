"""Generate the layer maps, the explorer data file and the verification
report from the curated dataset in data/.

Usage: python3 build_maps.py REPO_DIR [CACHE_INDEX_JSON]

Reads data/entities.csv, relationships.csv, events.csv, conflicts.csv.
Writes analysis/maps/*.md (one Mermaid diagram per layer), data/network.json
and analysis/verification-report.md. CACHE_INDEX_JSON (from fetch_sources.py)
adds the source-check counts to the report.
"""
import collections
import csv
import json
import os
import re
import sys

GRADE_TEXT = {"A": "confirmed in an official document",
              "B": "official record exists; specific point not confirmed",
              "C": "press report, or strongly implied by official records"}
TIER_TITLE = {"1": "Tier 1 · Board of Commissioners & departments",
              "2": "Tier 2 · Local boards, agencies & professionals",
              "3a": "Tier 3 · State, county & regional",
              "3b": "Tier 3 · Commercial & property stakeholders"}
DIRECTED = {"heads", "appoints", "pays", "contracts_with", "transacts", "owns", "sponsors", "decision_benefits",
            "oversees", "regulates", "endorses", "chairs", "supervises", "leads", "approves", "designates",
            "redevelops", "designs", "appears_before", "litigates_settles"}
COMMISSIONER_DEPT = {"KELLY": "PAH", "EVANS": "RF", "PETRACCO": "PS", "SCARPELLI": "PW", "TUCCI": "PPP"}

LAYERS = [
    dict(n=0, slug="0-overview", title="Overview: core structure, money and property",
         intro="The main lines from every layer on one page. Commissioners are drawn together with the department each one runs, as in Nutley's commission form of government.",
         rels=["G24", "G27", "G30", "G31", "G32", "M01", "M02", "M03", "M04", "P01", "P05", "P10",
               "R01", "R02", "R09", "R10", "F03"],
         collapse=True, board_box=True),
    dict(n=1, slug="1-governance", title="Layer 1: Governance, reporting lines & appointments",
         intro="Who runs which department, who reports to whom, and who appoints the local boards. Department heads are listed inside their department's box.",
         layer="1", collapse=True, fold_staff=True),
    dict(n=2, slug="2-money", title="Layer 2: Money flows",
         intro="Payments into and out of the Township, with amounts from the 2026 budget, the state user-friendly budget form (UFB-6) and contract notices.",
         layer="2", collapse=True, board_box=True),
    dict(n=3, slug="3-property", title="Layer 3: Property & redevelopment chains",
         intro="Who owns each site, and what the Township did about it: purchase, PILOT, approval or litigation. Ownership comes from Planning Board disclosure forms and ordinances.",
         layer="3", collapse=True, board_box=True,
         parts=[("777-789 Bloomfield Ave & 413 Kingsland St",
                 ["P01", "P02", "P03", "P04", "P05", "P06", "P07", "P08", "P09", "P10", "M04", "M05", "M02"]),
                ("Diamond Spring site (shares two owners with 777 Nutley, LLC)",
                 ["P11", "P12", "P13", "P14", "M13", "P02", "P03"]),
                ("ON3 campus (former Hoffmann-La Roche site)",
                 ["P15", "P16", "P17", "P18", "M01", "M14", "R06"])]),
    dict(n=4, slug="4-regional", title="Layer 4: Regional, county & state links",
         intro="Officials' roles outside Township government, plus state oversight. Commissioners are drawn as individuals here, because these roles are personal.",
         layer="4", collapse=False),
    dict(n=5, slug="5-family", title="Layer 5: Family ties where an official decision touched a relative",
         intro="Only documented family relationships where an official decision (purchase, sale, hire, appointment, benefit) affected the relative. Ties resting only on shared surnames are excluded (see the verification report). Rank-and-file employees are shown by job title.",
         layer="5", collapse=False, direction="LR",
         groups=[("Tucci family", ["TUCCI", "GTUCCI", "TTUCCIJR"]),
                 ("Scarpelli family", ["SCARPELLI", "SSCARPELLI"]),
                 ("Evans family", ["EVANS", "YEVANS"]),
                 ("Berry (Sr. / Jr.)", ["CONSTR", "BERRYJR"]),
                 ("Decision-makers", ["BOC", "CTO", "KELLY", "ZBA"])]),
    dict(n=6, slug="6-campaign-finance", title="Layer 6: Pay-to-play rules, political roles & contracts awarded without competitive bidding",
         intro="Donation records from NJ ELEC are not yet in the dataset (see campaign-finance-request.md). This layer shows the rule change, the documented political roles, and the non-fair-and-open contracts whose vendors' donations need checking.",
         layer="6", collapse=False),
]


def read(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def mm_text(s):
    s = s.replace('"', "'").replace("|", "/").replace("[", "(").replace("]", ")").replace("#", "no.")
    return s.replace("<", "&lt;").replace(">", "&gt;")


def node_id(eid):
    return re.sub(r"[^A-Za-z0-9]", "_", eid)


def short_url(u):
    if not u:
        return ""
    m = re.match(r"https?://(?:www\.)?([^/]+)/?(.*)", u)
    host, path = m.group(1), m.group(2)
    tail = path.rstrip("/").split("/")[-1] if path else ""
    tail = re.sub(r"%20", " ", tail)
    return f"[{host}{(' · ' + tail[:40]) if tail else ''}]({u})"


def build_layer(spec, ents, rels):
    if "rels" in spec:
        chosen = [r for r in rels if r["rel_id"] in spec["rels"]]
    else:
        chosen = [r for r in rels if spec["layer"] in r["layers"].split("|")]
    collapse = spec.get("collapse")
    fold = spec.get("fold_staff")

    def mapped(eid):
        return COMMISSIONER_DEPT.get(eid, eid) if collapse else eid

    # Each label is a list of lines, escaped separately and joined with <br/>.
    labels = {e["entity_id"]: [e["name"]] for e in ents}
    if collapse:
        for person, dept in COMMISSIONER_DEPT.items():
            labels[dept] = [labels[dept][0].replace("Dept. of ", ""), labels[person][0]]
    staff = collections.defaultdict(list)
    edges = []
    for r in chosen:
        s, t = mapped(r["source"]), mapped(r["target"])
        if s == t:
            continue
        if fold and r["rel_type"] in ("reports_to", "serves") and r["grade"] in "AB":
            staff[t].append(labels[r["source"]][0] + (" (pending)" if r["grade"] == "B" else ""))
            continue
        edges.append((s, t, r))
    used = []
    for s, t, _ in edges:
        for x in (s, t):
            if x not in used:
                used.append(x)
    for holder in staff:
        if holder not in used:
            used.append(holder)
    tier = {e["entity_id"]: e["tier"] for e in ents}
    board_box = spec.get("board_box")
    depts = set(COMMISSIONER_DEPT.values())

    def node_line(x, indent):
        text = "<br/>".join(mm_text(p) for p in labels[x])
        if staff.get(x):
            text += "<br/><small>" + "<br/>".join(mm_text(p) for p in sorted(staff[x])) + "</small>"
        return f'{indent}{node_id(x)}["{text}"]'

    def ref(x):  # with the board box, the Board's own lines start from the box around the five departments
        return "BOARD" if board_box and x == "BOC" else node_id(x)

    # ELK routes lines around boxes; Mermaid's default layout can draw a line
    # through an unrelated box, which on this map would suggest a false link.
    lines = ["---", "config:", "  layout: elk", "---", f"graph {spec.get('direction', 'TD')}"]
    if spec.get("groups"):
        boxes = [(f"G{i}", title, [x for x in members if x in used]) for i, (title, members) in enumerate(spec["groups"])]
    else:
        boxes = [(f"T{k.upper()}", TIER_TITLE[k], [x for x in used if tier.get(x) == k]) for k in ["1", "2", "3a", "3b"]]
    for box_id, title, members in boxes:
        if not members:
            continue
        lines.append(f'  subgraph {box_id}["{title}"]')
        if board_box and box_id == "T1":
            lines.append('    subgraph BOARD["Board of Commissioners: five elected commissioners, each running one department"]')
            lines += [node_line(x, "      ") for x in members if x in depts]
            lines.append("    end")
            members = [x for x in members if x not in depts and x != "BOC"]
        lines += [node_line(x, "    ") for x in members]
        lines.append("  end")
    rank = {"1": 0, "2": 1, "3a": 2, "3b": 3}

    def order(x):  # the Board itself sits above everything else in its tier
        return (rank.get(tier.get(x), 4), 0 if x == "BOC" else 1)

    for s, t, r in edges:
        label = mm_text(r["label"]) + (" (pending)" if r["grade"] == "B" else "")
        directed = r["rel_type"] in DIRECTED
        dashed = r["grade"] == "C"
        arrow = ("-.->" if dashed else "-->") if directed else ("-.-" if dashed else "---")
        if not directed and order(t) < order(s):
            s, t = t, s  # undirected: declare the higher-tier end first so it is drawn above
        lines.append(f'  {ref(s)} {arrow}|"{label}"| {ref(t)}')
    present = [b for b, _, members in boxes if members]
    for a, b in zip(present, present[1:]):
        lines.append(f"  {a} ~~~ {b}")  # invisible links keep the boxes in reading order
    return "\n".join(lines), chosen


def edge_table(chosen, ents):
    names = {e["entity_id"]: e["name"] for e in ents}
    out = ["| ID | From | To | What | Grade | Evidence | Records |", "|---|---|---|---|---|---|---|"]
    for r in chosen:
        what = r["detail"].replace("|", "/")
        if r["note"]:
            what += f" *{r['note']}*"
        out.append(f"| {r['rel_id']} | {names[r['source']]} | {names[r['target']]} | {what} | {r['grade']} | "
                   f"{short_url(r['evidence_url'])} | {r['records'].replace(';', ', ')} |")
    return "\n".join(out)


LEGEND = ("**Reading the diagram:** an arrow means authority or money flowing one way (appoints, pays, awards, owns); "
          "a plain line means membership, service or a family tie. A **solid** line is grade A or B; a **dashed** "
          "line is grade C. \"(pending)\" marks grade B. Grades: **A** = confirmed in an official document; "
          "**B** = official record exists but this specific point is not confirmed; **C** = press report, or strongly "
          "implied by official records. Record numbers are the spreadsheet's (Source of Truth, 550-record edition).")


def timeline(events, title):
    by_year = collections.OrderedDict()
    for e in sorted(events, key=lambda x: x["date"]):
        by_year.setdefault(e["date"][:4], []).append(e)
    lines = ["timeline", f"  title {title}"]
    for year, evs in by_year.items():
        lines.append(f"  section {year}")
        for e in evs:
            mark = " (C)" if e["grade"] == "C" else ""
            text = mm_text(e["event"]).replace(":", " -").replace(";", ",")
            lines.append(f"    {e['date']} : {text}{mark}")
    return "\n".join(lines)


def staged_research(repo):
    """Verified-but-unmapped findings from research/ for the explorer's staging sections."""
    out = {"ties": [], "records": []}
    path = os.path.join(repo, "research", "new-ties.csv")
    if os.path.exists(path):
        keep = ("tie_id", "sweep", "source", "rel_type", "target", "label", "detail", "amount", "date",
                "authority", "evidence_url", "quote", "grade", "verdict", "fixes")
        for r in csv.DictReader(open(path)):
            if r["verdict"] in ("confirmed", "modified") and not r.get("privacy"):
                out["ties"].append({k: r.get(k, "") for k in keep})
    path = os.path.join(repo, "research", "record-verification.csv")
    if os.path.exists(path):
        keep = ("record", "verdict", "grade", "claims", "supported", "corrected", "contradicted",
                "unsupported", "characterization", "privacy_flags")
        out["records"] = [{k: r.get(k, "") for k in keep} for r in csv.DictReader(open(path))]
    return out


def main():
    repo = sys.argv[1]
    data = os.path.join(repo, "data")
    ents = read(os.path.join(data, "entities.csv"))
    rels = read(os.path.join(data, "relationships.csv"))
    events = read(os.path.join(data, "events.csv"))
    conflicts = read(os.path.join(data, "conflicts.csv"))
    outdir = os.path.join(repo, "analysis", "maps")
    os.makedirs(outdir, exist_ok=True)
    index_lines = []
    for spec in LAYERS:
        if spec.get("parts"):  # one diagram per site, one table for the whole layer
            diagrams = []
            for title, ids in spec["parts"]:
                part = dict(spec, rels=ids)
                part.pop("parts")
                diagrams.append((title, build_layer(part, ents, rels)[0]))
            _, chosen = build_layer({k: v for k, v in spec.items() if k != "parts"}, ents, rels)
            mermaid = diagrams[0][1]
            figure = []
            for title, diagram in diagrams:
                figure += [f"### {title}", "", "```mermaid", diagram, "```", ""]
        else:
            mermaid, chosen = build_layer(spec, ents, rels)
            figure = ["```mermaid", mermaid, "```", ""]
        body = [f"# {spec['title']}", "", spec["intro"], "", LEGEND, ""] + figure + [
                "## Relationships in this layer", "", edge_table(chosen, ents), ""]
        with open(os.path.join(outdir, spec["slug"] + ".md"), "w") as f:
            f.write("\n".join(body))
        index_lines.append((spec["slug"], spec["title"], len(chosen)))
        if spec["n"] == 0:  # refresh the diagram inside the hand-written start-here document
            start = os.path.join(repo, "analysis", "nutley-connection-map.md")
            if os.path.exists(start):
                text = open(start).read()
                block = f"<!-- overview:start -->\n```mermaid\n{mermaid}\n```\n<!-- overview:end -->"
                text = re.sub(r"<!-- overview:start -->.*?<!-- overview:end -->", lambda _: block, text, flags=re.S)
                with open(start, "w") as f:
                    f.write(text)
    early = [e for e in events if e["date"] < "2024"]
    late = [e for e in events if e["date"] >= "2024"]
    body = ["# Layer 7: Timeline", "",
            "Dated events from official records (grade A) and press (marked C), for checking the order of events.",
            "", "```mermaid", timeline(early, "2015-2023"), "```", "",
            "```mermaid", timeline(late, "2024-2026"), "```", "",
            "| Date | Event | Grade | Evidence | Records |", "|---|---|---|---|---|"]
    for e in sorted(events, key=lambda x: x["date"]):
        body.append(f"| {e['date']} | {e['event']} | {e['grade']} | {short_url(e['evidence_url'])} | {e['records'].replace(';', ', ')} |")
    with open(os.path.join(outdir, "7-timeline.md"), "w") as f:
        f.write("\n".join(body) + "\n")
    index_lines.append(("7-timeline", "Layer 7: Timeline", len(events)))

    network = dict(entities=ents, relationships=rels, events=events, conflicts=conflicts,
                   layers=[dict(n=s["n"], title=s["title"], intro=s["intro"], rels=s.get("rels")) for s in LAYERS] +
                   [dict(n=7, title="Layer 7: Timeline", intro="Dated events.")])
    with open(os.path.join(data, "network.json"), "w") as f:
        json.dump(network, f, indent=1, ensure_ascii=False)
    template = os.path.join(repo, "scripts", "explorer_template.html")
    if os.path.exists(template):  # the explorer carries its own copy of the data
        payload = json.dumps(dict(network, staged=staged_research(repo)), ensure_ascii=False).replace("</", "<\\/")
        page = open(template).read().replace("__NETWORK_JSON__", payload)
        # The template is written to be published as-is (the publisher adds the
        # document skeleton); the local copy gets a minimal standards-mode one.
        head = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
                '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
                '<style>body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n')
        page = head + page.replace("</style>\n", "</style>\n</head>\n<body>\n", 1) + "\n</body>\n</html>\n"
        with open(os.path.join(repo, "analysis", "explorer.html"), "w") as f:
            f.write(page)

    # verification report
    rep = ["# Verification Report", "",
           "How the claims in the source files were checked, and what did not hold up.", ""]
    if len(sys.argv) > 2:
        idx = json.load(open(sys.argv[2]))
        verdicts = collections.Counter(e["verdict"] for e in idx.values())
        rep += ["## 1. Source links", "",
                f"The spreadsheet's 1,100 citation cells point to **{len(idx)} unique URLs**. Each was downloaded and its text extracted:", "",
                "| Result | Count |", "|---|---|"]
        for v, n in verdicts.most_common():
            rep.append(f"| {v} | {n} |")
        dom = collections.Counter()
        for e in idx.values():
            if e["verdict"].startswith("broken (HTTP 404)") and "nutleynj.org" in e["url"]:
                dom["nutleynj.org 404"] += 1
        rep += ["", f"{dom['nutleynj.org 404']} of the dead links are on nutleynj.org. Several ELEC links return a 212-byte bot-protection page instead of a document.", ""]
    grades = collections.Counter(r["grade"] for r in rels)
    rep += ["## 2. Relationships kept in the dataset", "",
            f"**{len(rels)} relationships** among **{len(ents)} entities**, each tied to the document that supports it:", "",
            "| Grade | Meaning | Count |", "|---|---|---|"]
    for g in "ABC":
        rep.append(f"| {g} | {GRADE_TEXT[g]} | {grades.get(g, 0)} |")
    rep += ["", "Claims that are contradicted or unsupported are **not** mapped. They are listed below.", "",
            "## 3. Claims in the source files that did not hold up", "",
            "| ID | Claim | Records | What the sources show | Status | Evidence |", "|---|---|---|---|---|---|"]
    order = {"contradicted": 0, "misread": 1, "unsupported": 2, "unverified": 3, "corrected": 4}
    for c in sorted(conflicts, key=lambda c: (order.get(c["status"], 9), c["conflict_id"])):
        rep.append(f"| {c['conflict_id']} | {c['claim']} | {c['records'].replace(';', ', ')} | {c['sources_show']} | "
                   f"**{c['status']}** | {short_url(c['evidence_url'])} |")
    rep += ["", "## 4. Method", "",
            "1. `scripts/fetch_sources.py` downloads every cited URL and extracts text (PDF and HTML).",
            "2. `scripts/check_evidence.py` searches each relationship's cited documents for the terms that would confirm it and prints the passages, which were read before assigning a grade. A term match alone was never treated as proof.",
            "3. Scanned PDFs (no text layer) were rendered and read visually where they mattered (the 777 Nutley LLC and Diamond Springs ownership disclosures).",
            "4. Officials' own Township biographies were used for family ties and outside jobs, along with Planning Board rosters and minutes, contract notices, ordinances and budget forms.",
            "5. Spreadsheet record numbers are used throughout; `data/id-crosswalk.csv` maps them to the Word document's numbers (#1-#25 and #51-#75 differ).", ""]
    with open(os.path.join(repo, "analysis", "verification-report.md"), "w") as f:
        f.write("\n".join(rep))
    for slug, title, n in index_lines:
        print(f"{slug:24} {n:3} items  {title}")


if __name__ == "__main__":
    main()
