"""Link award-type resolutions on Board of Commissioners agendas to payees in the bill lists.

Inputs : research/actions.csv (agenda listings), research/vendor_totals.csv (payees as the bill lists spell them)
Output : research/vendor-awards.csv, one row per contract-type agenda item, with
         award_type (read from the item's own words), the payee(s) it appears to name, and the amount.

A match is made when a payee's distinctive name tokens appear, in order, in the item's title. The
payee names in the bill lists are abbreviated by the finance office, so the keys below are short.
"Listed on agenda" is not "adopted": adoption of resolutions is shown only in the minutes.
"""
import csv, re, sys, os, collections

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vendor_ledger import PASS   # noqa: E402

PAT = re.compile(r"\b(award|awarded|contract|agreement|change order|confirming order|renew|renewal|extension)\b", re.I)
SKIP = re.compile(r"executive session|closed session|move into closed", re.I)

# short keys for payees whose bill-list names are not recoverable from tokens alone
ALIASES = {
    "F BASSO JR RUBBISH REMOVAL": ["BASSO"],
    "D L S CONTRACTING": ["DLS CONTRACTING", "D L S CONTRACTING"],
    "D & L PAVING CONTRACTORS": ["D L PAVING", "DL PAVING"],
    "INGLESINO WEBSTER WYCISKALA": ["INGLESINO"],
    "O TOOLE SCRIVO": ["TOOLE SCRIVO"],
    "PHILIP M CASCIANO PMC ASSOC": ["CASCIANO"],
    "NISIVOCCIA": ["NISIVOCCIA"],
    "GREYMORR": ["GREYMORR"],
    "ZUCCARO": ["ZUCCARO"],
    "TSUJ": ["TSUJ", "TRIAD"],
    "W B MASON": ["W B MASON", "WB MASON"],
    "S ROTONDI & SONS": ["ROTONDI"],
    "V E RALPH & SON": ["V E RALPH", "RALPH & SON"],
    "ANTONELLI KANTOR P C": ["ANTONELLI KANTOR"],
}


def compact(s):
    s = s.upper().replace("&", " AND ")
    s = re.sub(r"[^A-Z0-9 ]", " ", s)
    toks = s.split()
    out, i = [], 0
    while i < len(toks):          # join runs of single letters: "D L S" -> "DLS"
        if len(toks[i]) == 1 and i + 1 < len(toks) and len(toks[i + 1]) == 1:
            j = i
            while j < len(toks) and len(toks[j]) == 1:
                j += 1
            out.append("".join(toks[i:j])); i = j
        else:
            out.append(toks[i]); i += 1
    return out


STOP = {"INC", "LLC", "LLP", "CORP", "CO", "COMPANY", "THE", "OF", "AND", "LTD", "PC", "ASSOC", "ASSOCIATES", "GROUP", "SERVICE", "SERVICES",
        "NEW", "JERSEY", "NJ", "NUTLEY", "TOWNSHIP", "CONTRACTING", "CONSTRUCTION", "CONTRACTORS", "GENERAL", "SON", "SONS", "AMERICA", "AMERICAN"}


GENERIC = {"INC", "LLC", "CORP", "CO", "LLP", "PC", "THE", "NEW", "JERSEY", "NJ", "ESSEX", "COUNTY", "CTY", "OF", "NUTLEY", "TOWNSHIP",
           "CITY", "STATE", "UNITED", "STATES", "PB", "US", "AND"}


def match_tokens(s):
    """compact() tokens with generic words removed and single-letter runs re-joined ('D & L' -> 'DL')."""
    toks = [x for x in compact(s) if x not in GENERIC]
    out, i = [], 0
    while i < len(toks):
        if len(toks[i]) == 1 and i + 1 < len(toks) and len(toks[i + 1]) == 1:
            j = i
            while j < len(toks) and len(toks[j]) == 1:
                j += 1
            out.append("".join(toks[i:j])); i = j
        else:
            out.append(toks[i]); i += 1
    return out


def key_variants(payee):
    ks = [k for k in ALIASES.get(payee, [])]
    t = match_tokens(payee)
    if len(t) >= 2:
        ks.append(" ".join(t[:2]))
        ks.append(" ".join(t[:3]))
    elif len(t) == 1 and len(t[0]) >= 7 and t[0] not in STOP:
        ks.append(t[0])
    return [" ".join(match_tokens(k)) for k in ks if k]


def award_type(text):
    c = re.sub(r"[^a-z0-9]", "", text.lower())
    if "nonfair" in c and "open" in c: return "non-fair-and-open"
    if "fairandopen" in c: return "fair and open"
    if re.search(r"19:44A-20\.5", text): return "non-fair-and-open"
    if re.search(r"shared service|interlocal|municipal service agreement", text, re.I): return "shared / interlocal / municipal service agreement"
    if re.search(r"extraordinary\s*unspecifiable|\bEUS\b", text, re.I): return "extraordinary unspecifiable services"
    if re.search(r"cooperative\s+(purchas|pricing|agreement|program|contract|bid)|\bco-?op\b|purchasing (program|alliance|network|council)|state contract|joint powers|sourcewell|40A:11-12", text, re.I): return "cooperative / state contract"
    if re.search(r"\bemergency\s+(contract|purchase|repair|procurement|work|replacement|situation|condition|award|order|demolition)|40A:11-6(?![.\d])", text, re.I): return "emergency"
    if re.search(r"sole source|proprietary|40A:11-5\(1\)\(d\)", text, re.I): return "sole source / proprietary"
    if re.search(r"public utility|40A:11-5\(f\)", text, re.I): return "public utility exemption"
    if re.search(r"memorandum of", text, re.I): return "shared / interlocal / municipal service agreement"
    if re.search(r"professional services?", text, re.I): return "professional services (process unstated)"
    return "unstated"


AWARD_START = re.compile(r"^\W*(amended\s+)?(award|awarded|awarding|contract\s+award|authorize(\s+the)?\s+(award|execution|renewal|extension|payment|agreement)|authorizing\s+(the\s+)?(award|execution)|resolution\s+authorizing\s+(the\s+)?(award|renewal|execution|extension)|renewal\s+of|extension\s+of|authorize\s+(an\s+)?(agreement|contract|a\s+contract)|change\s+order|authorize\s+change\s+order|by\s+the\s+board)", re.I)
NOT_AWARD = re.compile(r"plenary|licen[cs]e|redevelop|developer|surplus|sale\s+of|salute|proclaim|rescind|\bgrant\b|liquor|raffle|honoree|body[\s-]*worn|executive session|closed session|temporary budget|appropriation|bond|ambulance transport", re.I)


REDEV_PROF = re.compile(r"professional\s+services?|counsel|consult(ant|ing)|engineer|planner|attorney|architect|appraisal", re.I)


def is_award(t):
    """A contract-type item that is not a license, sale, grant, bond, proclamation and so on. 'Redevelopment' alone does not disqualify a
    professional-services award (counsel, planner, architect, consultant) for a redevelopment area."""
    if not AWARD_START.search(t):
        return False
    hits = {m.group(0).lower() for m in NOT_AWARD.finditer(t)}
    return not hits or (hits <= {"redevelop", "developer"} and bool(REDEV_PROF.search(t)))


def action_kind(t):
    if re.search(r"change order", t, re.I): return "change order"
    if re.search(r"confirming order", t, re.I): return "confirming order"
    if re.search(r"\bextension|\brenew", t, re.I): return "extension / renewal"
    if re.search(r"\baward", t, re.I): return "award"
    if re.search(r"agreement", t, re.I): return "agreement"
    return "contract"


def main(actions, totals, out):
    pay = [r for r in csv.DictReader(open(totals, encoding="utf-8-sig"))
           if float(r["total"]) >= 5000 and not any(re.search(p, r["vendor"].upper()) for p, _ in PASS)]
    keys = []
    for r in pay:
        explicit = {" ".join(match_tokens(k)) for k in ALIASES.get(r["vendor"], [])}
        for k in set(key_variants(r["vendor"])):
            if len(k) >= 6 or k in explicit:
                keys.append((k, r["vendor"]))
    keys.sort(key=lambda x: -len(x[0]))
    rows = list(csv.DictReader(open(actions, encoding="utf-8")))
    outrows = []
    for a in rows:
        if a["kind"] != "resolution":
            continue
        t = a["title"]
        if not PAT.search(t) or SKIP.search(t):
            continue
        ct = " ".join(match_tokens(t))
        hit = []
        for k, p in keys:
            if re.search(r"(?<![A-Z0-9])" + re.escape(k) + r"(?![A-Z0-9])", ct) and p not in hit:
                hit.append(p)
        outrows.append({
            "action_id": a["action_id"], "meeting_date": a["meeting_date"], "year": a["year"], "number": a["number"],
            "sponsor": a["sponsor"], "department": a["department"], "action_kind": action_kind(t), "is_award": "yes" if is_award(t) else "no",
            "award_type": award_type(t + " " + a["text_excerpt"][:600]) if a["category"] != "change order" else award_type(t),
            "amount": a["amount"], "ledger_payees": " | ".join(hit[:3]), "title": re.sub(r"\s+", " ", t)[:420],
            "agenda_url": a["agenda_url"], "document_url": a["document_url"]})
    cols = list(outrows[0].keys())
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(outrows)
    n = len(outrows); m = sum(1 for r in outrows if r["ledger_payees"])
    print(n, "contract-type items;", m, "matched to a bill-list payee")
    print(collections.Counter(r["award_type"] for r in outrows).most_common())


if __name__ == "__main__":
    main(*sys.argv[1:4])
