"""Match each Master Knowledge Document record to its spreadsheet record.

Usage: python3 crosswalk.py SHEET_XLSX WORD_DOCX OUT_CSV

The two files share most record numbers but not all (#1-#25 and #51-#75
hold different records). Each Word record is matched to the spreadsheet
record with the most similar text, weighting the primary person/entity
name (60%) over the rest of the row (40%); 'confidence' is that weighted
word overlap, and 'same_number' says whether the numbers agree.
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sources import load_sheet, load_word_records, tokens  # noqa: E402

# Profile records the text match can't place, checked by hand: Word record
# -> spreadsheet record, or None where the spreadsheet has no equivalent.
OVERRIDES = {1: 1, 2: 5, 3: 2, 4: 4, 5: 3, 6: 303, 7: 326, 21: 60, 22: 70, 24: 56,
             25: 26, 61: None, 64: 127, 65: None, 67: 314, 69: None, 71: 274, 72: 497}


def main():
    sheet = load_sheet(sys.argv[1])
    word = load_word_records(sys.argv[2])
    full = {r["id"]: tokens(" ".join(v for k, v in r.items() if k != "id")) for r in sheet}
    prim = {r["id"]: tokens(r["Primary Entity / Official"]) for r in sheet}

    def jac(a, b):
        return len(a & b) / (len(a | b) or 1)

    def score(wp, wt, sid):
        return 0.6 * jac(wp, prim[sid]) + 0.4 * jac(wt, full[sid])

    rows = []
    for wid in sorted(word):
        wp, wt = tokens(word[wid][0]), tokens(word[wid][1])
        best, sid = max((score(wp, wt, s), s) for s in full)
        same = score(wp, wt, wid) if wid in full else 0.0
        # Most records keep their number, and one person can appear in many
        # records, so keep the same number unless another record is clearly
        # better.
        if same >= 0.75 * best:
            best, sid = same, wid
        quality = "good" if best >= 0.3 else ("fair" if best >= 0.2 else "uncertain")
        if wid in OVERRIDES:
            sid = OVERRIDES[wid]
            best = score(wp, wt, sid) if sid else 0.0
            quality = "checked by hand" if sid else "no equivalent"
        rows.append({"word_id": wid, "sheet_id": sid, "confidence": round(best, 3), "quality": quality,
                     "same_number": sid == wid, "similarity_to_same_number": round(same, 3)})
    with open(sys.argv[3], "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    moved = [r for r in rows if not r["same_number"]]
    print(f"{len(rows)} Word records; {len(rows) - len(moved)} keep their number; {len(moved)} map elsewhere")
    low = [r for r in rows if r["quality"] == "uncertain"]
    print(f"{len(low)} uncertain matches: {[r['word_id'] for r in low][:60]}")


if __name__ == "__main__":
    main()
