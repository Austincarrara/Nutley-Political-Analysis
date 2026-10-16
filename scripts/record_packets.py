"""Build one evidence packet per spreadsheet record for claim-by-claim review.

Usage: python3 -I record_packets.py WORK_DIR ACTIONS_CSV OUT_DIR [BATCH_SIZE]

For every record in WORK_DIR/sheet.csv the packet lists:
  - the record's cells,
  - the status of each cited URL (from the caches),
  - each resolution and ordinance number it cites, matched against the
    actions catalog (official title, sponsor, meeting date, amount),
  - each dollar amount and each person or company name it mentions, with
    whether the cited documents contain it and up to two passages from other
    official documents that do.
Packets are grouped into OUT_DIR/batch_NN.md files of BATCH_SIZE records
(default 20), plus OUT_DIR/autocheck.csv with the term-match counts.
"""
import csv
import json
import os
import re
import sys

STOP_NAMES = {"Board Of", "Township Of", "New Jersey", "Essex County", "Public Works", "Public Safety",
              "Public Affairs", "Revenue And", "Parks And", "Planning Board", "Zoning Board",
              "Board Of Commissioners", "Nutley Township", "Town Hall", "United States"}


def load_caches(work):
    docs = {}
    for name in ("cache", "mcache", "xcache"):
        path = os.path.join(work, name, "index.json")
        if not os.path.exists(path):
            continue
        for url, e in json.load(open(path)).items():
            if str(e.get("verdict", "")).startswith(("ok", "scanned")):
                p = os.path.join(work, name, e["key"] + ".txt")
                if os.path.exists(p):
                    text = " ".join(open(p, errors="replace").read().split())
                    docs[url] = (e.get("verdict"), text, text.lower())
            else:
                docs.setdefault(url, (e.get("verdict"), "", ""))
    return docs


def meeting_labels(work):
    path = os.path.join(work, "scout", "meeting_files.csv")
    return {r["url"]: f"{r['body']} {r['date']} {r['label']}" for r in csv.DictReader(open(path))} if os.path.exists(path) else {}


def terms(row):
    text = " ".join(row[1:10])
    res = sorted(set(re.findall(r"(?:Res(?:olution)?s?\.?|RR|R)\s*#?\s*(\d{1,3}-\d{2})\b", text)
                     + re.findall(r"#\s?(\d{1,3}-2[0-6])\b", text)))
    ords = sorted(set(re.findall(r"Ord(?:inance)?s?\.?\s*#?\s*(3[45]\d\d|36\d\d)\b", text)
                      + re.findall(r"#\s?(3[456]\d\d)\b", text)))
    amounts = sorted(set(re.findall(r"\$\s?(\d{1,3}(?:,\d{3})+(?:\.\d{2})?|\d+\.\d{2})", text)))
    names = []
    for cell in (row[2], row[5], row[4]):
        for m in re.finditer(r"\b([A-Z][a-z]+(?:\s+[A-Z]\.)?(?:\s+(?:De|Di|Mc|Van|La)?[A-Z][a-zA-Z'\-]+){1,2})\b", cell):
            n = m.group(1)
            if n not in STOP_NAMES and not re.match(r"(Commissioner|Mayor|Director|Deputy|Department|Board|Township|Chairman|Chair|Member|Class|Alternate|Former|Sponsored|Appointed|Elected)\b", n):
                names.append(n)
        for m in re.finditer(r"\b([A-Z][\w&.'\- ]{2,40}?\s(?:LLC|L\.L\.C\.|Inc\.?|P\.?C\.|P\.?A\.|LLP|Associates|Group|Partners))\b", cell):
            names.append(m.group(1).strip())
    return res, ords, amounts, list(dict.fromkeys(names))[:8]


def passages(docs, needles, exclude, labels, limit=2, width=220):
    """Up to `limit` passages containing any of the literal `needles` (case-insensitive)."""
    out = []
    needles = [n.lower() for n in needles]
    for url, (verdict, text, low) in docs.items():
        if url in exclude or not text:
            continue
        hit = next(((low.find(n), n) for n in needles if n in low), None)
        if hit:
            pos, n = hit
            s = max(0, pos - width)
            out.append(f"[{labels.get(url, url)}]({url}) …{text[s:pos + len(n) + width]}…")
            if len(out) >= limit:
                break
    return out


def amount_variants(amt):
    bare = amt.replace(",", "")
    out = {"$" + amt, "$ " + amt, "$" + bare}
    if bare.endswith(".00"):
        out |= {"$" + amt[:-3], "$" + bare[:-3]}
    return sorted(out)


def main():
    work, actions_csv, out_dir = sys.argv[1], sys.argv[2], sys.argv[3]
    size = int(sys.argv[4]) if len(sys.argv) > 4 else 20
    os.makedirs(out_dir, exist_ok=True)
    docs, labels = load_caches(work), meeting_labels(work)
    actions = {}
    for a in csv.DictReader(open(actions_csv)):
        actions.setdefault(a["number"], []).append(a)
    sheet = list(csv.reader(open(os.path.join(work, "sheet.csv"))))
    header, rows = sheet[0], sheet[1:]
    auto, batch, batch_no = [], [], 1

    def flush():
        nonlocal batch, batch_no
        if batch:
            open(os.path.join(out_dir, f"batch_{batch_no:02d}.md"), "w").write("\n\n".join(batch))
            batch, batch_no = [], batch_no + 1

    for row in rows:
        rid = int(float(re.sub(r"[^\d.]", "", row[0]) or 0))
        cited = re.findall(r"https?://[^\s,;]+", " ".join(row[10:12]))
        cited_low = " ".join(docs.get(u, ("", "", ""))[2] for u in cited)
        res, ords, amounts, names = terms(row)
        lines = [f"## Record #{rid}"]
        for h, v in zip(header[1:], row[1:]):
            if v.strip():
                lines.append(f"- **{h}:** {v}")
        lines.append("\n**Cited sources:**")
        for u in cited:
            lines.append(f"- {u} → {docs.get(u, ('not in cache', ''))[0]}")
        found = total = 0
        if res or ords:
            lines.append("\n**Resolutions/ordinances cited, as recorded in the Township's own files:**")
        for n in res + ords:
            total += 1
            hits = actions.get(n, [])
            if hits:
                found += 1
                for a in hits[:2]:
                    lines.append(f"- {n}: {a['meeting_date']} · {a['sponsor'] or 'sponsor not parsed'} · "
                                 f"{a['category']} · ${a['amount'] or '—'} · {a['title'][:300]} · {a['document_url'] or a['agenda_url']}")
            else:
                lines.append(f"- {n}: not found in the 2021–2026 actions catalog")
        if amounts:
            lines.append("\n**Dollar amounts:**")
        for amt in amounts[:8]:
            total += 1
            variants = amount_variants(amt)
            in_cited = any(v.lower() in cited_low for v in variants)
            found += in_cited
            lines.append(f"- ${amt}: {'in a cited source' if in_cited else 'NOT in the cited sources'}")
            if not in_cited:
                for p in passages(docs, variants, set(cited), labels, 1):
                    lines.append(f"  - elsewhere: {p}")
        if names:
            lines.append("\n**Names:**")
        for n in names:
            total += 1
            in_cited = n.lower() in cited_low
            found += in_cited
            others = passages(docs, [n], set(cited), labels, 2, 160)
            lines.append(f"- {n}: {'in a cited source' if in_cited else 'NOT in the cited sources'}"
                         f"{'' if others else '; no other official document mentions it'}")
            for p in others:
                lines.append(f"  - elsewhere: {p}")
        auto.append({"record": rid, "cited_urls": len(cited),
                     "cited_ok": sum(1 for u in cited if str(docs.get(u, ("",))[0]).startswith("ok")),
                     "terms": total, "terms_found_in_cited": found})
        batch.append("\n".join(lines))
        if len(batch) >= size:
            flush()
    flush()
    with open(os.path.join(out_dir, "autocheck.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(auto[0]))
        w.writeheader()
        w.writerows(auto)
    print(f"{len(rows)} records in {batch_no - 1} batches")


if __name__ == "__main__":
    main()
