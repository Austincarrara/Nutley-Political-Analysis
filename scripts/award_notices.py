"""Parse the Township's posted "Notice of Contract Awarded" PDFs (2021-2026) into research/award-notices.csv.

The Clerk posts a notice for each contract award, extension and change order on the year pages of
nutleynj.org (/publicnotices, /2025PublicNotices ... /2021PublicNotices). Each notice states the
resolution number, the award date, the awardee with its business address, the term, the nature of the
contract, the amount and, in the Township's own words, how the contract was awarded.

usage: award_notices.py --work WORKDIR [--out research/award-notices.csv] [--fetch]

WORKDIR holds xcache/ (see cache_tool.py). The year pages must be in the cache already
(`cache_tool.py fetch https://www.nutleynj.org/publicnotices ...`). With --fetch the notice PDFs the year
pages link to are downloaded first.

stated_class is my normalisation of the Township's wording:
  cooperative/state    cooperative pricing or purchasing program, state contract
  emergency            "emergency contract" (N.J.S.A. 40A:11-6)
  sole source          "proprietary", "sole source"
  non-fair-and-open    "non-fair and open", "without competitive bidding", N.J.S.A. 19:44A-20.5
  fair-and-open        "fair and open" (a sealed bid or a public RFP)
  shared-service       municipal or shared services agreement
  other                none of the above
Extensions and change orders carry no class of their own; they inherit the original award's.
"""
import argparse, collections, csv, html, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from vendor_ledger import NAMES, looks_individual  # noqa: E402  (first-name list and the ledger's person-shaped test)

PAGES = ["https://www.nutleynj.org/publicnotices"] + [f"https://www.nutleynj.org/{y}PublicNotices" for y in range(2025, 2020, -1)]
SKIP = re.compile(r"annual notice|meeting schedule|holiday|newspaper|ordinance|ord[ _.-]|\bord\b|budget|bond|affidavit|polling|"
                  r"election|historic|public hearing|bid advert|sealed bid|bid announcement|location change|salary|specs|"
                  r"bicycles|advertisement|synopsis|audit", re.I)
WANT = re.compile(r"award|contract|change.?order|coop|co-op|cooperative|agreement|extend|amend|reso", re.I)


CACHES = ("xcache", "cache", "mcache")  # newest fetches first; year pages cited earlier sit in cache/


def index(work, name="xcache"):
    p = os.path.join(work, name, "index.json")
    return json.load(open(p)) if os.path.exists(p) else {}


def cached_file(work, url, ext):
    for name in CACHES:
        e = index(work, name).get(url)
        if e:
            p = os.path.join(work, name, str(e.get("key") or e.get("file")).split(".")[0] + ext)
            if os.path.exists(p):
                return p
    return None


def raw_html(work, url):
    p = cached_file(work, url, ".bin")
    return open(p, "rb").read().decode("utf-8", "replace") if p else None


def text_of(work, url):
    p = cached_file(work, url, ".txt")
    return " ".join(open(p, encoding="utf-8", errors="replace").read().split()) if p else None


def discover(work):
    """(notice url, link label, year page) for every contract-type notice linked from the year pages."""
    out, seen = [], set()
    for page in PAGES:
        raw = raw_html(work, page)
        if raw is None:
            print(f"year page not cached: {page}", file=sys.stderr)
            continue
        for m in re.finditer(r'<a\s[^>]*href="([^"]+)"[^>]*>(.*?)</a>', raw, re.S | re.I):
            href = html.unescape(m.group(1))
            label = " ".join(html.unescape(re.sub(r"<[^>]+>", " ", m.group(2))).split())
            if not re.search(r"/media/|evogov", href):
                continue
            if SKIP.search(label + " " + href) or not WANT.search(label + " " + href) or href in seen:
                continue
            seen.add(href)
            out.append((href, label, page))
    return out


# labels that start a field inside an entry; the value runs to the next label
LAB = {
    "res": r"(?<!Contract )(?<!Award )Resolution\s+(?:Number|No\.?)\s*(?:\(s\))?\s*:",
    "type": r"(?:Contract\s+)?(?:Award\s+)?Type\s*:",
    "orig": r"Original\s+Award\s+(?:Date|Term)\s*:|Original\s+Contract(?:\s+Award)?\s+Resolution\s+Number\s*:",
    "date": r"Award(?:ed)?\s+Date\s*:",
    "to": r"(?:Renewal\s+)?(?:Originally\s+)?Awarded\s+(?:to|between)\s*:|Extension\s+Given\s+To\s*:|Agreement\s+With\s*:",
    "dur": r"Duration(?:\s+of\s+Extension)?\s*:",
    "nat": r"Nature\s+and\s+Type\s+of\s+(?:Contract|Agreement)\s*:|Nature\s+of\s+(?:the\s+)?(?:Contract|Change\s+Order)\s*:",
    "amt": r"(?:Renewal\s+)?Amount(?:\s+(?:of\s+(?:Contract|Agreement)|to\s+be\s+Received\s+from\s+Bidder))?\s*:|Total\s+Increase\s*:|Cost\s*:",
    "co": r"Change\s+Order\s+No\.?\s*\d+",
}
END = r"Eleni\s+Pettas|Municipal\s+Clerk|Nutley\s+Sun|Contract\s+File|Post:|Cc:"
ANY = re.compile("|".join(f"(?P<{k}>{v})" for k, v in LAB.items()) + "|(?P<end>" + END + ")", re.I)


def fields(seg):
    marks = [(m.start(), m.end(), m.lastgroup, m.group(0)) for m in ANY.finditer(seg)]
    out = {}
    for i, (s, e, k, g) in enumerate(marks):
        if k == "end":
            continue
        nxt = marks[i + 1][0] if i + 1 < len(marks) else len(seg)
        v = seg[e:nxt].strip(" ;,")
        if k == "co":
            out.setdefault("co", re.search(r"\d+", g).group(0))
        elif k == "orig":
            out.setdefault("orig", (g.split(":")[0] + ": " + v).strip())
        else:
            out.setdefault(k, v)
    return out


NUM = re.compile(r"(\d{1,3})\s*-\s*(\d{2})\b")


def res_number(s):
    m = NUM.search(s or "")
    return f"{int(m.group(1))}-{m.group(2)}" if m else ""


MONTHS = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july", "august",
                                      "september", "october", "november", "december"], 1)}


def iso_date(s):
    m = re.search(r"([A-Za-z]+)\.?\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(\d{4})", s or "")
    if m and m.group(1).lower() in MONTHS:
        return f"{m.group(3)}-{MONTHS[m.group(1).lower()]:02d}-{int(m.group(2)):02d}"
    return ""


ADDR = re.compile(r"(?<=[\s,])(?:P\.?\s?O\.?\s+Box\b|\d{1,5}(?:[-–]\d{1,5})?[A-Za-z]?\s+(?:[A-Z0-9]|[a-z]{2,}\s)|"
                  r"(?:One|Two|Three|Four|Five|Six|Seven|Eight|Nine|Ten)\s+[A-Z][a-z]+\s+(?:Drive|Road|Street|Avenue|Place|Plaza|Court|Way|Center))")
ZIP = re.compile(r"(\d{5})(?:-\d{4})?\s*\.?$")
STATES = {"new jersey": "NJ", "nj": "NJ", "n.j.": "NJ", "new york": "NY", "ny": "NY", "california": "CA", "ca": "CA",
          "iowa": "IA", "ia": "IA", "pennsylvania": "PA", "pa": "PA", "maryland": "MD", "md": "MD", "connecticut": "CT", "ct": "CT"}
STREET = r"(?:Street|Avenue|Ave\.?|Road|Rd\.?|Drive|Dr\.?|Place|Plaza|Court|Boulevard|Blvd\.?|Highway|Route\s+\d+|Way|Lane|Center|Suite\s+\w+|Box\s+\d+|Floor)"


def split_awardee(s):
    """name, street address, town, state, zip from 'Name, 12 Main Street, Town, New Jersey 07110'."""
    s = " ".join((s or "").split()).strip(" ,.;")
    m = next((x for x in ADDR.finditer(s) if x.start() > 0), None)
    if not m:
        return s, "", "", "", ""
    name, addr = s[:m.start()].strip(" ,"), s[m.start():].strip(" ,.")
    cut = re.search(r"(?:New Jersey|N\.J\.|NJ|New York|NY|California|CA|Iowa|IA|Pennsylvania|PA|Maryland|MD|Connecticut|CT)\s*,?\s*(\d{5})(?:-\d{4})?", addr, re.I)
    if cut:  # keep the address to the ZIP; later words in the same field belong to the next label
        addr = addr[:cut.end()]
    zm = ZIP.search(addr)
    zipc = zm.group(1) if zm else ""
    body = addr[:zm.start()].strip(" ,") if zm else addr
    state, town = "", ""
    sm = re.search(r"[,\s]\s*(New Jersey|N\.J\.|NJ|New York|NY|California|CA|Iowa|IA|Pennsylvania|PA|Maryland|MD|Connecticut|CT)\s*,?\s*$", body, re.I)
    if sm:
        state = STATES.get(sm.group(1).lower(), sm.group(1))
        rest = body[:sm.start()].strip(" ,")
        parts = [p.strip() for p in rest.split(",") if p.strip()]
        if len(parts) > 1 and not re.fullmatch(STREET + r"\s*\w*", parts[-1], re.I) and not re.match(r"(Suite|Floor|\d)", parts[-1], re.I):
            town = parts[-1]
        else:
            tm = re.search(STREET + r"\s+([A-Z][A-Za-z.' ]+)$", rest)
            town = tm.group(1).strip() if tm else ""
    return name, addr, town, state, zipc


PERSON_OF_FIRM = re.compile(r"^(?:Mr\.|Ms\.|Mrs\.|Dr\.)?\s*([A-Z][A-Za-z'\.]+)(?: [A-Z]\.?)?(?: [A-Z][A-Za-z'\-]+){1,2},? (?:of|t/a|d/b/a|dba) ")
LAW_OFFICE = re.compile(r"law firm|\besq|\bp\.?c\.?\b|\bllp\b|ricci planning", re.I)  # professional offices whose addresses the Board's minutes already print


def withhold_street(name, addr):
    """A private person's street address is not reproduced: a bare personal name, or 'Person of Firm' (a one-person practice).
    Law offices, firms named for a person ('Thomas Greco Publishing') and post-office boxes are kept."""
    if not addr or re.match(r"P\.?\s?O\.?\s+Box", addr, re.I) or LAW_OFFICE.search(name):
        return False
    if looks_individual(name.upper()):
        return True
    m = PERSON_OF_FIRM.match(name)
    return bool(m and m.group(1).upper() in NAMES)


def money(s):
    m = re.search(r"\$\s*(\d[\d,\s]*(?:\.\d+)?)", s or "")
    if not m:
        return ""
    try:
        return f"{float(re.sub(r'[,\s]', '', m.group(1))):.2f}"
    except ValueError:
        return ""


def classify(t):
    t = t or ""
    if re.search(r"surplus", t, re.I):
        return "surplus sale"
    if re.search(r"co-?op\b|cooperative|state\s+contract|52:34|40A:11-1[012]\b", t, re.I):
        return "cooperative/state"
    if re.search(r"emergency", t, re.I):
        return "emergency"
    if re.search(r"proprietary|sole\s+source", t, re.I):
        return "sole source"
    if re.search(r"non[\s\-–]*fair|without\s+competitive\s+bidding", t, re.I):
        return "non-fair-and-open"
    if re.search(r"fair[\s\-–]*(and|&)[\s\-–]*open", t, re.I):
        return "fair-and-open"
    if re.search(r"19:44\s?A-?\s?20\.[45]|competitive\s+contracting", t, re.I):
        return "non-fair-and-open"
    if re.search(r"40A:11-6\.1|quotation|quote", t, re.I):
        return "quotes"
    if re.search(r"shared\s+services?|municipal\s+services\s+agreement", t, re.I):
        return "shared-service"
    if re.search(r"professional\s+services?", t, re.I):
        return "professional services (basis not stated)"
    return "other"


def classify_all(t):
    """Every process the wording names (a notice can cite a cooperative contract and a proprietary exemption together)."""
    t = t or ""
    found = []
    for name, pat in (("cooperative/state", r"co-?op\b|cooperative|state\s+contract|52:34|40A:11-1[012]\b"), ("emergency", r"emergency"),
                      ("sole source", r"proprietary|sole\s+source"), ("non-fair-and-open", r"non[\s\-–]*fair|without\s+competitive\s+bidding"),
                      ("fair-and-open", r"(?<!non)(?<!non-)fair[\s\-–]*(and|&)[\s\-–]*open"), ("quotes", r"40A:11-6\.1|quotation|quote"),
                      ("shared-service", r"shared\s+services?|municipal\s+services\s+agreement")):
        if re.search(pat, t, re.I):
            found.append(name)
    return "; ".join(found)


def statute(t):
    return "; ".join(dict.fromkeys(re.sub(r"\s+", "", m).rstrip(".,;") for m in re.findall(r"N\.J\.S\.A\.?\s*([0-9]+[A-Za-z]?:[0-9A-Za-z\-\.()]+(?:\([^)]*\))*)", t or "")))


def entry_kind(seg):
    if re.search(r"Original\s+Contract\s+Resolution", seg, re.I) or re.search(r"Nature\s+of\s+Change\s+Order", seg, re.I):
        return "change order"
    if re.search(r"Extension\s+Given|Duration\s+of\s+Extension|Original\s+Award\s+(Date|Term)", seg, re.I):
        return "extension"
    if re.search(r"Originally\s+Awarded", seg, re.I):
        return "amendment"
    if re.search(r"Renewal\s+Awarded|Renewal\s+Amount", seg, re.I):
        return "renewal"
    if re.search(r"Awarded\s+between|Agreement\s+With\s*:", seg, re.I):
        return "shared services agreement"
    return "award"


def dedupe_pages(t):
    """Some PDFs repeat the notice on a second page; cut the text at the repeat."""
    head = t[:140]
    i = t.find(head, 140)
    return t[:i].strip() if i > 0 else t


COLS = ["notice_id", "year", "notice_kind", "resolution", "award_date", "stated_class", "stated_classes", "stated_award_type", "statute_cited",
        "awardee", "awardee_address", "awardee_town", "awardee_state", "awardee_zip", "term", "nature", "amount", "amount_text",
        "original", "change_order", "notice_label", "notice_url", "parse_note"]


def norm_res_token(tok):
    """'204-22' stays; '20422' or '0925' (the OCR lost the hyphen) becomes '204-22' / '9-25'."""
    tok = re.sub(r"\s", "", tok)
    if NUM.fullmatch(tok):
        return res_number(tok)
    return f"{int(tok[:-2])}-{tok[-2:]}" if tok.isdigit() and len(tok) >= 3 else tok


def parse_change_order_notice(t):
    """Single-change-order notices. 2022-24 wording: 'the Township of Nutley and X, address, entered into a contract ...';
    2025 wording: 'the Township of Nutley entered a non-fair-and-open contract with X for ...'."""
    row = {"notice_kind": "change order"}
    who = ""
    m = re.search(r"Township of Nutley and (.+?),?\s+entered\s+into\s+(?:a|an)\s+(?:professional\s+)?(?:services?\s+)?(?:contract|agreement)\b(.*?)PLEASE TAKE NOTICE", t, re.I)
    if m:
        who, row["nature"] = m.group(1), " ".join(m.group(2).split()).strip(" .")[:300]
    else:
        m = re.search(r"Township of Nutley entered\s+(?:into\s+)?(?:a|an)\s+[^.]{0,80}?(?:contract|agreement)\s+with\s+(.+?)(?:\s+(?:for|as)\s+(.+?))?\.\s+PLEASE TAKE NOTICE", t, re.I)
        if m:
            who, row["nature"] = m.group(1), " ".join((m.group(2) or "").split())[:300]
    if not who:
        m = re.search(r"entered into a contract for \$[\d,\.]+ with (.+?),? for [“\"](.+?)[”\"]", t, re.I)
        if m:
            who, row["nature"] = m.group(1), " ".join(m.group(2).split())[:300]
    if who:
        row["awardee"], row["awardee_address"], row["awardee_town"], row["awardee_state"], row["awardee_zip"] = split_awardee(who)
        if withhold_street(row["awardee"], row["awardee_address"]):
            row["awardee_address"] = ""
    om = re.search(r"awarded\s+via\s+Resolution\s+(?:Number|No\.?)\s*:?\s*(.+?)(?:\s*,\s*adopted|\s+by\s+the|\.\s)", t, re.I)
    if om:
        toks = [x for x in re.split(r"\s*(?:,|and|&)\s*", om.group(1)) if x.strip()]
        row["original"] = "Original Contract Resolution Number: " + "; ".join(norm_res_token(x) for x in toks)
    cm = re.search(r"Change\s+Order\s+No\.?\s*(\d+)", t, re.I)
    row["change_order"] = cm.group(1) if cm else ""
    am = re.search(r"authorized\s+(?:via|by)\b.*?Resolution\s+(?:Number|No\.?)\s*:?\s*([\d-]+)", t, re.I | re.S)
    if am:
        row["resolution"] = norm_res_token(am.group(1))
    dm = re.search(r"(?:adopted by|authorized by) the Board of Commissioners[^.]*?on\s+((?:[A-Za-z]+day,\s+)?[A-Z][a-z]+\s+\d{1,2},\s+\d{4})", t, re.S)
    row["award_date"] = iso_date(dm.group(1)) if dm else ""
    desc = re.search(r"Change\s+Order\s+No\.?\s*\d+\s+(.+?)\s*(?:/|\$)", t, re.S)
    if desc and not row.get("nature"):
        row["nature"] = " ".join(desc.group(1).split())[:300]
    elif desc:
        row["nature"] = (row["nature"] + " | change order: " + " ".join(desc.group(1).split()))[:300]
    amt = re.findall(r"\$\s*[\d,]+(?:\.\d{2})?", t)
    row["amount_text"] = "; ".join(dict.fromkeys(amt[:3]))
    row["amount"] = money(amt[0]) if amt else ""
    return row


def repair_fields(f):
    """Fix the odd layouts: number printed after 'Award Date', awardee printed after 'Duration'."""
    f = dict(f)
    if not res_number(f.get("res", "")):
        for k in ("date", "to"):
            m = re.match(r"\s*(\d{1,3}\s*-\s*\d{2})\s+(.*)", f.get(k, ""))
            if m:
                f["res"] = m.group(1)
                f[k] = m.group(2)
                break
    if not f.get("to") and f.get("dur"):
        zm = re.search(r"\b\d{5}\b", f["dur"])
        if zm:
            f["to"], f["dur"] = f["dur"][:zm.end()], f["dur"][zm.end():].strip()
    return f


def parse_resolution_text_notice(t):
    """Notices that quote the resolution instead of using the standard fields (a 2022 Banker Group notice, a 2021 Musco notice)."""
    m = re.search(r"PUBLIC NOTICE OF RESOLUTION NO\.\s*(\d{1,3}-\d{2}).*?authorizes the Township of Nutley to enter into a contract with (.+?) for (professional services.+?)(?:relating to .+?)? at a cost and contract amount not to exceed (\$[\d,\.]+)", t, re.I | re.S)
    if m:
        dm = re.search(r"meeting held on ([A-Z][a-z]+ \d{1,2}, \d{4})", t)
        return [{"notice_kind": "award", "resolution": res_number(m.group(1)), "award_date": iso_date(dm.group(1)) if dm else "",
                 "awardee": m.group(2).strip(), "nature": " ".join(m.group(3).split())[:300], "amount_text": "Not to exceed " + m.group(4).rstrip("."),
                 "amount": money(m.group(4)), "stated_award_type": "Resolution authorizing a contract for professional services (no award-process wording in the notice)",
                 "stated_class": "professional services (basis not stated)"}]
    m = re.search(r"Resolution No\. (\d{1,3}-\d{2}) was introduced.*?purchase a (.+?) in the amount of (\$[\d,\.]+) (.+?),? who is an approved (.+?) vendor", t, re.I | re.S)
    if m:
        dm = re.search(r"on the (\d{1,2})(?:st|nd|rd|th) day of ([A-Z][a-z]+), (\d{4})", t)
        return [{"notice_kind": "award", "resolution": res_number(m.group(1)),
                 "award_date": iso_date(f"{dm.group(2)} {dm.group(1)}, {dm.group(3)}") if dm else "",
                 "awardee": m.group(4).strip(), "nature": "Purchase of " + " ".join(m.group(2).split())[:300],
                 "amount_text": m.group(3).rstrip("."), "amount": money(m.group(3)),
                 "stated_award_type": "Purchase from " + m.group(5) + " vendor under a national cooperative purchasing program", "stated_class": "cooperative/state"}]
    return None


def parse_table_notice(t):
    """'Resolution No: Awarded to: Duration: Service: Cost:' header followed by one run of values per resolution."""
    last = list(re.finditer(r"Cost\s*:", t))[-1]
    body = t[last.end():]
    body = re.split(r"Eleni\s+Pettas|Municipal\s+Clerk", body)[0]
    head = t[:t.find("Resolution No:")]
    cls = classify(head)
    parts = re.split(r"(?:(?<=\s)|^)(\d{1,3}-\d{2})\s+(?=[A-Z])", " " + body.strip())
    rows = []
    for i in range(1, len(parts) - 1, 2):
        num, rest = parts[i], parts[i + 1].strip()
        zm = re.search(r"\b\d{5}\b", rest)
        who = rest[:zm.end()] if zm else rest
        after = rest[zm.end():].strip() if zm else ""
        dm = re.match(r"((?:[A-Z][a-z]+\.? \d{1,2}, \d{4})\s*[–-]\s*(?:[A-Z][a-z]+\.? \d{1,2}, \d{4}))\s*(.*)", after)
        term, after = (dm.group(1), dm.group(2)) if dm else ("", after)
        cm = re.search(r"(Not to exceed[^A-Za-z]*\$[\d,\.]+|No cost to the Township|\$[\d,\.]+)\s*$", after)
        cost = cm.group(1) if cm else ""
        service = after[:cm.start()].strip() if cm else after
        row = {"notice_kind": "award", "resolution": res_number(num), "term": term, "nature": service[:400], "amount_text": cost,
               "amount": money(cost), "stated_award_type": " ".join(head.split())[-300:], "stated_class": cls,
               "statute_cited": statute(head)}
        row["awardee"], row["awardee_address"], row["awardee_town"], row["awardee_state"], row["awardee_zip"] = split_awardee(who)
        rows.append(row)
    return rows


def parse_doc(t, label, url):
    t = dedupe_pages(t)
    head = t[:400].lower()
    if "change order notice" in head:
        return [parse_change_order_notice(t)]
    if "intent to award" in head:
        m = re.search(r"Intent to Award Contract under a National Cooperative Purchasing Agreement to (.+?)\s+The Township", t, re.I)
        return [{"notice_kind": "intent to award (national cooperative)", "stated_class": "cooperative/state", "stated_award_type": t[:260],
                 "statute_cited": statute(t), "awardee": m.group(1) if m else "", "nature": ""}]
    if re.search(r"Resolution\s+No:\s*Awarded\s+to:", t):
        return parse_table_notice(t)
    odd = parse_resolution_text_notice(t)
    if odd:
        return odd
    starts = [m.start() for m in re.finditer(LAB["res"], t, re.I)]
    if len(starts) == 0:
        m = re.search(r"Resolution\s+(?:Number|No\.?)\s*:?\s*(\d{1,3}\s*-\s*\d{2})", t, re.I)
        return [{"notice_kind": "other notice", "resolution": res_number(m.group(1)) if m else "", "nature": t[:200],
                 "parse_note": "no awardee fields"}]
    pre = t[:starts[0]] if len(starts) > 1 else re.split(r"Resolution\s+(?:Number|No)\s*:", t, maxsplit=1, flags=re.I)[0]
    segs = [t[s:(starts[i + 1] if i + 1 < len(starts) else len(t))] for i, s in enumerate(starts)] if len(starts) > 1 else [t]
    rows = []
    for seg in segs:
        f = fields(seg)
        f = repair_fields(f)
        kind = entry_kind(seg)
        if len(segs) == 1:
            if re.search(r"municipal\s+services\s+agreement|shared\s+services", head):
                kind = "municipal / shared services agreement"
            elif re.search(r"cooperative purchasing program|cooperative pricing system", head) and not f.get("to"):
                kind = "cooperative program authorization"
        stated = f.get("type", "")
        ctx = stated or pre
        if kind in ("extension", "change order"):
            ctx = ""
        row = {"notice_kind": kind, "resolution": res_number(f.get("res", "")), "award_date": iso_date(f.get("date", "")),
               "term": f.get("dur", ""), "nature": f.get("nat", "")[:400], "amount_text": f.get("amt", "")[:200],
               "amount": money(f.get("amt", "")), "original": f.get("orig", ""), "change_order": f.get("co", "")}
        to = f.get("to", "")
        if not to and kind in ("municipal / shared services agreement",):
            wm = (re.search(r"Agreement\s+(?:for\s+[“\"]?[^”\"]*[”\"]?\s+)?with\s+(.+?\d{5})", t)
                  or re.search(r"between the Township of Nutley and the (.+?) to ", t)
                  or re.search(r"municipal services to the (.+?)\s*\(the", t))
            to = wm.group(1) if wm else ""
        row["awardee"], row["awardee_address"], row["awardee_town"], row["awardee_state"], row["awardee_zip"] = split_awardee(to)
        if withhold_street(row["awardee"], row["awardee_address"]):
            row["awardee_address"] = ""  # a private person's street address is withheld; town and state are kept
            row["parse_note"] = "individual awardee: street address withheld"
        if kind in ("award", "renewal", "amendment", "shared services agreement", "municipal / shared services agreement", "cooperative program authorization"):
            text = stated or re.sub(r"^.*?07110\s*", "", pre)
            row["stated_award_type"] = " ".join(text.split())[:420]
            row["stated_class"] = classify(ctx)
            row["stated_classes"] = classify_all(ctx)
            if kind == "renewal" and row["stated_class"] == "other":
                row["stated_class"] = classify(pre)
            if kind in ("shared services agreement", "municipal / shared services agreement") and row["stated_class"] in ("other", "shared-service"):
                row["stated_class"] = "shared-service"
            row["statute_cited"] = statute(ctx or text)
        if not row["resolution"] or (not row["awardee"] and kind not in ("cooperative program authorization",)):
            if kind == "award" and not row["awardee"] and not row["nature"]:
                row["notice_kind"] = "other notice"
            row["parse_note"] = "awardee not stated in the notice" if row["resolution"] and not row["awardee"] and kind == "extension" else "check fields"
        rows.append(row)
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--out", default="research/award-notices.csv")
    ap.add_argument("--fetch", action="store_true", help="download the notice PDFs the year pages link to")
    a = ap.parse_args()
    found = discover(a.work)
    if a.fetch:
        todo = [u for u, _, _ in found if cached_file(a.work, u, ".txt") is None]
        for i in range(0, len(todo), 20):
            subprocess.run([sys.executable, "-I", os.path.join(HERE, "cache_tool.py"), "--work", a.work, "fetch"] + todo[i:i + 20],
                           capture_output=True)
    rows, seen = [], set()
    for url, label, page in found:
        t = text_of(a.work, url)
        ym = re.search(r"/Public(?:%20| )Notices/(\d{4})/", url)
        year = ym.group(1) if ym else ""
        parsed = parse_doc(t, label, url) if t else [{"notice_kind": "not cached", "parse_note": "not cached"}]
        for r in parsed:
            r.update(notice_label=label, notice_url=url, year=year)
            key = (r.get("notice_kind"), r.get("resolution"), (r.get("awardee") or "").lower(), r.get("change_order"))
            if r.get("resolution") and key in seen:
                continue  # the same entry posted in two notices
            seen.add(key)
            rows.append(r)
    for i, r in enumerate(rows, 1):
        r["notice_id"] = f"N{i:03d}"
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({c: r.get(c, "") for c in COLS})
    print(f"{len(found)} notice files, {len(rows)} entries")
    print(collections.Counter(r.get("notice_kind", "?") for r in rows).most_common())
    print(collections.Counter(r.get("stated_class", "") for r in rows if r.get("stated_class")).most_common())
    print("entries needing a check:", sum(1 for r in rows if r.get("parse_note")))


if __name__ == "__main__":
    main()
