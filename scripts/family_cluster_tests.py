"""Compare firms that a document ties to a Township post-holder with firms linked to a post only by a shared surname.

For each firm in the 18-family file's clusters (and the three contractor-in-staff-job firms), this reads the bill-list
ledger (money paid) and the Board's award items (who introduced, how awarded), matching the ledger payee only, never the
award title, so a law firm and a contractor that share a name are not mixed. The tie basis is stated, not inferred.
Output: research/family-cluster-tests.csv.

usage: python3 -I scripts/family_cluster_tests.py
"""
import collections
import csv
import os

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "research")
FIRMS = [  # (ledger payee text, label, tie basis, tie grade, source row)
    ("DYNAMIC MUNICIPAL", "Dynamic Municipal Consulting, LLC", "The Qualified Purchasing Agent's own firm, named in the Clerk's notice", "A", "DR09"),
    ("SHADE TREE", "The Shade Tree Department LLC", "The Township Forester's own firm, named in the Clerk's notice", "A", "DR08"),
    ("PENNONI", "Pennoni Associates", "The Municipal Engineer appears for the firm in Planning Board minutes", "A", "O029"),
    ("BRUNO AND FERRARO", "Bruno and Ferraro, Esqs.", "The firm's own page lists the Township Attorney as a partner", "C", "G35"),
    ("777NUTLEY", "777 Nutley, LLC", "A quarter owned by the Commissioner's brother (Commissioner's own statement; Planning Board disclosure)", "A", "TL10, TL11"),
    ("GABRIELE ROOFING", "Gabriele Roofing & Siding, Inc.", "Shared surname with a Township building inspector; no document links them", "D", "F09a"),
    ("CIFELLI & SON", "Cifelli & Son General Contracting", "Shared surname with a land-use attorney; no document links them", "D", "F18d"),
    ("GACCIONE", "Gaccione and Pomaco, P.C.", "Shared surname with a Township data-processing technician; no document links them", "D", "F17a"),
    ("PIRO ZINNA", "Law Firm of Piro Zinna", "Named in the file's Bruno/Ferraro/Piro Zinna cluster; no document ties it to a post-holder", "D", "F18c"),
]


def rows(name):
    return list(csv.DictReader(open(os.path.join(R, name), encoding="utf-8")))


def main():
    ledger, awards = rows("vendor-ledger.csv"), rows("vendor-awards.csv")
    out = []
    for key, label, basis, grade, src in FIRMS:
        paid = sum(float(r["total"]) for r in ledger if key in r["payee"])
        aw = [a for a in awards if key in a["ledger_payees"].upper() and a["is_award"] == "yes" and a["action_kind"] in ("award", "contract", "agreement")]
        sp = collections.Counter(a["sponsor"] for a in aw)
        pr = collections.Counter(a["award_type"] for a in aw)
        nobid = sum(n for t, n in pr.items() if "non-fair" in t or "no-bid" in t or "sole" in t)
        out.append(dict(firm=label, tie_basis=basis, tie_grade=grade, tie_source=src, paid_2021_to_oct_2026=f"{paid:.2f}", award_items=len(aw), no_bid_items=nobid,
                        introduced_by="; ".join(f"{k} {v}" for k, v in sp.most_common()), process="; ".join(f"{k} {v}" for k, v in pr.most_common())))
    with open(os.path.join(R, "family-cluster-tests.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
        w.writeheader(); w.writerows(out)
    for r in out:
        print(f"{r['firm'][:36]:36} tie {r['tie_grade']}  paid ${float(r['paid_2021_to_oct_2026']):>12,.0f}  awards {r['award_items']:>2} (no-bid {r['no_bid_items']:>2})  {r['introduced_by']}")


if __name__ == "__main__":
    main()
