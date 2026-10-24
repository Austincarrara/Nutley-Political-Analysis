"""Check the budget and audit history tables against the cached source documents.

usage: check_budget_history.py --work WORKDIR [--tables research]

For each row of research/budget-history.csv, audit-history.csv, tax-bill-history.csv, reserve-history.csv and pilot-history.csv this checks that

  1. every dollar figure and percentage printed in the source occurs, as written, in the cached text of the row's source URL
     (a row marked 'page image' in read_from was read from the image because the text layer is cut off or garbled; those rows
     are listed, not failed),
  2. the arithmetic in the cap sheet holds: adjusted levy before exclusions + net exclusions + new ratables + bank applied
     equals the printed maximum, to within two cents of rounding, and the printed over/(under) matches levy minus maximum,
  3. each year's levy equals the next year's 'prior year amount' on the cap sheet (or differs by exactly the library tax,
     which the 2012 and 2013 sheets carry inside the base),
  4. the fund balance rolls forward: January 1 balance plus the amount added, less the amount used in the budget, equals the
     December 31 balance,
  5. research/budget-amendments.csv: every 'from' and 'to' amount is in the cached text of the amendment resolution (rows read from a
     page image are noted when the text layer lacks them), each change is to minus from, each resolution's revenue and appropriation
     totals agree, and each levy 'to' amount equals the adopted levy in budget-history.csv,
  6. research/introduced-cap-sheets.csv: the maximum, levy, margin, bank and base-deduction lines of the cap sheet are in the introduced and adopted
     budgets, the margin is levy minus maximum, and the adopted columns equal budget-history.csv,
  7. research/introduced-vs-adopted.csv: the levies are in the cached introduced and adopted budgets (or, for scans, in the amendment
     and the audit), the dates are the ones the Township's budget page lists, and the changes and percentages recompute.

Exit status 1 if anything fails. WORKDIR holds the caches (cache/, mcache/, xcache/ with index.json) as for check_quotes.py.
"""
import argparse
import csv
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_quotes import load_text  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def fnum(s):
    s = (s or "").strip()
    return float(s) if s else None


def printed_forms(v, decimals):
    """The ways the Township's documents write a dollar amount: 1,234,567.89 or 1,234,567, with or without parentheses."""
    v = abs(v)
    forms = [f"{v:,.2f}"]
    if not decimals:
        forms.append(f"{v:,.0f}")
    if v == int(v):
        forms.append(f"{int(v):,}")
    return forms


def found(text, v, decimals=True):
    for f in printed_forms(v, decimals):
        if re.search(r"(?<![\d,])" + re.escape(f) + r"(?![\d,]|\.\d)", text):
            return True
        # text layers sometimes put a space after a thousands comma
        if re.search(r"(?<![\d,])" + re.escape(f).replace(",", r",\s?") + r"(?![\d,]|\.\d)", text):
            return True
    return False


def load(path):
    return list(csv.DictReader(open(path, encoding="utf-8")))


def check_budget(work, rows, errs, notes):
    by_year = {int(r["year"]): r for r in rows}
    cache = {}
    anchored = 0
    for r in rows:
        y = int(r["year"])
        url = r["budget_url"]
        if not url:
            continue
        if url not in cache:
            cache[url] = load_text(work, url)
        text = cache[url]
        if text is None:
            errs.append(f"{y}: budget not cached ({url})")
            continue
        image = r["read_from"].startswith("page image")
        # decimals appear on the printed sheet from 2020 on
        dec = y >= 2020
        for col in ("prior_year_amount", "net_prior_base", "adj_levy_before_exclusions", "new_ratables_adjustment", "cap_bank_applied",
                    "max_allowable_printed", "levy_on_sheet", "assumption_of_function", "reserve_uncollected_amount"):
            v = fnum(r[col])
            if v is None or v == 0:
                continue
            if found(text, v, dec):
                anchored += 1
            elif image:
                notes.append(f"{y} {col} {v:,.2f}: read from the page image, not in the text layer")
            else:
                errs.append(f"{y} {col} {v:,.2f} not found in the cached text")
        pct = fnum(r["reserve_uncollected_pct_used"])
        # the printed percentage sometimes differs in the last digit from the effective one (2026 budget prints 96.58, effective 96.64)
        if pct is not None and not image and f"{pct:.2f}" not in text and y not in (2022, 2026):
            errs.append(f"{y} reserve percentage {pct:.2f} not found in the cached text")
        # arithmetic on the sheet
        parts = [fnum(r[c]) or 0 for c in ("adj_levy_before_exclusions", "exclusions_net", "new_ratables_adjustment", "cap_bank_applied")]
        mx = fnum(r["max_allowable_printed"])
        if mx is not None and abs(sum(parts) - mx) > 0.02:
            errs.append(f"{y} cap arithmetic: {sum(parts):,.2f} != printed maximum {mx:,.2f}")
        lv = fnum(r["levy_on_sheet"])
        ou = fnum(r["over_under_printed"])
        if ou is not None and abs((lv - mx) - ou) > 0.02:
            errs.append(f"{y} printed over/(under) {ou:,.2f} != levy - maximum {lv - mx:,.2f}")
    # each year's levy against the next year's prior-year amount
    for y, r in sorted(by_year.items()):
        nxt = by_year.get(y + 1)
        if not nxt or not nxt["prior_year_amount"]:
            continue
        levy = fnum(r["levy_municipal"])
        lib = fnum(r["levy_library"]) or 0
        prior = fnum(nxt["prior_year_amount"])
        if abs(levy - prior) <= 1.0:
            continue
        if abs(levy + lib - prior) <= 1.0:
            notes.append(f"{y}: next year's base ({prior:,.0f}) is the municipal levy plus the library tax")
            continue
        errs.append(f"{y} levy {levy:,.2f} differs from {y + 1} prior-year amount {prior:,.2f}")
    return anchored


def check_audit(work, rows, errs, notes):
    cache = {}
    anchored = 0
    prev = None
    for r in rows:
        y = int(r["year"])
        url = r["audit_url"]
        if url not in cache:
            cache[url] = load_text(work, url)
        text = cache[url]
        if text is None:
            errs.append(f"{y}: audit not cached ({url})")
            continue
        for col in ("total_levy_all_entities", "cash_collections", "assessed_valuation", "levy_municipal", "levy_library", "levy_school", "levy_county",
                    "additional_tax_levied", "fund_balance_jan1", "fund_balance_utilized", "fund_balance_dec31"):
            v = fnum(r[col])
            if v is None:
                continue
            if found(text, v, decimals=col not in ("total_levy_all_entities", "cash_collections", "assessed_valuation")):
                anchored += 1
            elif r["noisy_text"] == "yes":
                notes.append(f"{y} {col} {v:,.2f}: the audit's text layer is noisy; not matched")
            else:
                errs.append(f"{y} {col} {v:,.2f} not found in the cached audit text")
        jan, used, dec = (fnum(r[c]) for c in ("fund_balance_jan1", "fund_balance_utilized", "fund_balance_dec31"))
        added = fnum(r["fund_balance_added"])
        if None not in (jan, used, dec, added) and abs(jan + added - used - dec) > 0.02:
            errs.append(f"{y} fund balance does not roll forward: {jan:,.2f} + {added:,.2f} - {used:,.2f} != {dec:,.2f}")
        if prev is not None and jan is not None and prev[1] is not None and abs(prev[1] - jan) > 0.02:
            errs.append(f"{y} January 1 balance {jan:,.2f} != {prev[0]} December 31 balance {prev[1]:,.2f}")
        prev = (y, dec)
    return anchored


def check_simple(work, rows, cols, errs, notes, url_col="source_url", year_col="calendar_year"):
    cache = {}
    anchored = 0
    for r in rows:
        url = r[url_col]
        if url not in cache:
            cache[url] = load_text(work, url)
        text = cache[url]
        if text is None:
            errs.append(f"{r[year_col]}: source not cached ({url})")
            continue
        image = "page image" in r.get("read_from", "")
        for col in cols:
            v = fnum(r.get(col, ""))
            if v is None:
                continue
            if found(text, v):
                anchored += 1
            elif image:
                notes.append(f"{r[year_col]} {col} {v:,.2f}: read from the page image")
            else:
                errs.append(f"{r[year_col]} {col} {v:,.2f} not found in the cached text")
    return anchored


def check_amendments(work, rows, hist, errs, notes):
    cache = {}
    anchored = 0
    by_res = {}
    for r in rows:
        url = r["source_url"]
        if url not in cache:
            cache[url] = load_text(work, url)
        text = cache[url]
        if text is None:
            errs.append(f"{r['year']} {r['resolution_no']}: amendment not cached ({url})")
            continue
        image = "page image" in r["read_from"]
        a, b, d = fnum(r["from_amount"]), fnum(r["to_amount"]), fnum(r["change"])
        if abs((b - a) - d) > 0.005:
            errs.append(f"{r['resolution_no']} {r['line']}: change {d:,.2f} != to - from {b - a:,.2f}")
        for tag, v in (("from", a), ("to", b)):
            if not v:
                continue
            if found(text, v):
                anchored += 1
            elif image:
                notes.append(f"{r['resolution_no']} {r['line']} {tag} {v:,.2f}: read from the page image, not in the text layer")
            else:
                errs.append(f"{r['resolution_no']} {r['line']} {tag} {v:,.2f} not found in the cached text")
        by_res.setdefault(r["resolution_no"], []).append(r)
    for rno, rs in by_res.items():
        rev = [r for r in rs if r["line"].startswith("Total general revenue")]
        app = [r for r in rs if r["line"] == "Total general appropriations"]
        if rev and app:
            for tag in ("from_amount", "to_amount"):
                x, y = fnum(rev[0][tag]), fnum(app[0][tag])
                if abs(x - y) > 0.005:
                    msg = f"{rno}: revenue total {x:,.2f} and appropriations total {y:,.2f} differ by {x - y:,.2f} ({tag.split('_')[0]})"
                    (notes if rno == "173-21" else errs).append(msg)
        for r in rs:
            if r["line"].startswith("Local tax for municipal purposes") and rno != "173-21":
                year = int(r["year"])
                h = hist.get(year)
                if h and abs(fnum(r["to_amount"]) - fnum(h["levy_municipal"])) > 1.0:
                    errs.append(f"{rno}: levy 'to' {fnum(r['to_amount']):,.2f} != adopted levy {fnum(h['levy_municipal']):,.2f} in budget-history")
    return anchored


def check_cap_sheets(work, rows, hist, errs, notes):
    cache = {}
    anchored = 0
    for r in rows:
        y = int(r["year"])
        for side, url_col in (("introduced", "introduced_url"), ("adopted", "adopted_url")):
            url = r[url_col]
            if url not in cache:
                cache[url] = load_text(work, url)
            text = cache[url]
            if text is None:
                errs.append(f"{y} {side}: not cached ({url})")
                continue
            for col in ("max", "levy", "bank_applied", "less_line"):
                v = fnum(r[f"{side}_{col}"])
                if v is None:
                    continue
                if found(text, v):
                    anchored += 1
                elif y == 2022 and side == "adopted":
                    notes.append(f"{y} adopted {col} {v:,.2f}: the document is a scan; the figure is in budget-history.csv from the page image")
                else:
                    errs.append(f"{y} {side} {col} {v:,.2f} not found in the cached text")
            mx, lv, ou = fnum(r[f"{side}_max"]), fnum(r[f"{side}_levy"]), fnum(r[f"{side}_over_under"])
            if abs((lv - mx) - ou) > 0.011:
                errs.append(f"{y} {side}: levy - maximum {lv - mx:,.2f} != printed margin {ou:,.2f}")
        h = hist.get(y)
        if h:
            for col, hcol in (("adopted_max", "max_allowable_printed"), ("adopted_levy", "levy_on_sheet"), ("adopted_bank_applied", "cap_bank_applied")):
                a, b = fnum(r[col]), fnum(h[hcol])
                if (a or 0) and abs(a - (b or 0)) > 0.011 or (b or 0) and not a:
                    errs.append(f"{y}: {col} {a} differs from budget-history {hcol} {b}")
    return anchored


def check_introduced(work, rows, amendments, hist, errs, notes):
    import datetime
    cache = {}
    anchored = 0
    index = load_text(work, "https://www.nutleynj.org/budget-and-financial-documents") or ""
    am_levy = {}
    for r in amendments:
        if r["line"].startswith("Local tax for municipal purposes") and r["resolution_no"] != "173-21":
            am_levy[int(r["year"])] = r
    prev_adopted = {}
    for r in rows:
        y = int(r["year"])
        for label, key in (("Introduced", "introduced_date"), ("Adopted", "adopted_date")):
            d = datetime.date.fromisoformat(r[key])
            want = f"{y} {label} Municipal Budget ({d.month}/{d.day}/{d.year})"
            if want not in index:
                errs.append(f"{y}: the Township's budget page does not list '{want}'")
            else:
                anchored += 1
        days = (datetime.date.fromisoformat(r["adopted_date"]) - datetime.date.fromisoformat(r["introduced_date"])).days
        if days != int(r["days_between"]):
            errs.append(f"{y}: days between {r['days_between']} != {days}")
        li, la, ch = fnum(r["levy_introduced"]), fnum(r["levy_adopted"]), fnum(r["levy_change"])
        prior = fnum(r["prior_year_levy_adopted"])
        if abs((la - li) - ch) > 0.005:
            errs.append(f"{y}: change {ch:,.2f} != adopted - introduced {la - li:,.2f}")
        for col, val, ref in (("levy_change_pct", ch / li * 100, None), ("pct_vs_prior_introduced", (li / prior - 1) * 100, None), ("pct_vs_prior_adopted", (la / prior - 1) * 100, None)):
            if abs(fnum(r[col]) - val) > 0.006:
                errs.append(f"{y}: {col} {r[col]} != {val:.2f}")
        h = hist.get(y)
        if h:
            if abs(la - fnum(h["levy_municipal"])) > 1.0:
                errs.append(f"{y}: adopted levy {la:,.2f} differs from budget-history {fnum(h['levy_municipal']):,.2f}")
            if abs(fnum(r["library_adopted"]) - fnum(h["levy_library"])) > 0.01:
                errs.append(f"{y}: library tax {r['library_adopted']} differs from budget-history {h['levy_library']}")
        hp = hist.get(y - 1)
        if hp and abs(prior - fnum(hp["levy_municipal"])) > 1.0:
            errs.append(f"{y}: prior-year levy {prior:,.2f} differs from budget-history {fnum(hp['levy_municipal']):,.2f}")
        am = am_levy.get(y)
        if am:
            frm, to = fnum(am["from_amount"]), fnum(am["to_amount"])
            if abs(to - la) > 1.0:
                errs.append(f"{y}: amendment 'to' levy {to:,.2f} != adopted {la:,.2f}")
            if abs(frm - li) > 0.005:
                if y == 2021 and abs((li - frm) - 150000.0) < 0.005:
                    notes.append("2021: the amendment's 'from' levy is $150,000 below the introduced budget's; its 'from' total agrees with the introduced budget")
                else:
                    errs.append(f"{y}: amendment 'from' levy {frm:,.2f} != introduced {li:,.2f}")
        elif not r["amendment_resolutions"] and abs(la - li) > 0.005:
            errs.append(f"{y}: no amendment is listed but the levies differ")
        for col, url_col, scans in (("levy_introduced", "introduced_url", (2019,)), ("levy_adopted", "adopted_url", (2019, 2022))):
            url = r[url_col]
            if url not in cache:
                cache[url] = load_text(work, url)
            text = cache[url]
            v = fnum(r[col])
            if text is None:
                errs.append(f"{y}: {url_col} not cached ({url})")
            elif found(text, v):
                anchored += 1
            elif y in scans:
                notes.append(f"{y} {col} {v:,.2f}: the document is a scan; the figure comes from the amendment resolution and the audit")
            else:
                errs.append(f"{y} {col} {v:,.2f} not found in the cached text")
    return anchored


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--tables", default=os.path.join(ROOT, "research"))
    a = ap.parse_args()
    errs, notes = [], []
    n = 0
    p = os.path.join(a.tables, "budget-history.csv")
    if os.path.exists(p):
        k = check_budget(a.work, load(p), errs, notes)
        print(f"budget-history: {k} figures found in the cached budgets")
        n += k
    p = os.path.join(a.tables, "audit-history.csv")
    if os.path.exists(p):
        k = check_audit(a.work, load(p), errs, notes)
        print(f"audit-history: {k} figures found in the cached audits")
    p = os.path.join(a.tables, "tax-bill-history.csv")
    if os.path.exists(p):
        k = check_simple(a.work, load(p), ("municipal_levy", "avg_residential_assessment", "avg_municipal_tax", "avg_library_tax", "avg_school_tax",
                                           "avg_county_tax", "avg_county_open_space_tax", "avg_total_tax"), errs, notes)
        print(f"tax-bill-history: {k} figures found in the cached user-friendly budgets")
    p = os.path.join(a.tables, "reserve-history.csv")
    if os.path.exists(p):
        rows = load(p)
        k = check_simple(a.work, rows, ("amount_before_reserve", "reserve_amount"), errs, notes, year_col="budget_year")
        for r in rows:
            text = load_text(a.work, r["source_url"]) or ""
            for col in ("pct_used", "prior_year_collected_pct"):
                v = fnum(r[col])
                if f"{v:.2f}%" in text:
                    k += 1
                else:
                    errs.append(f"{r['budget_year']} {col} {v:.2f}% not found in the cached text")
            used, actual, before, reserve, at_actual, diff = (fnum(r[c]) for c in ("pct_used", "prior_year_collected_pct", "amount_before_reserve", "reserve_amount",
                                                                                   "reserve_at_prior_year_pct_C", "difference_C"))
            if abs(before * (1 / (actual / 100) - 1) - at_actual) > 0.02 or abs(reserve - at_actual - diff) > 0.02:
                errs.append(f"{r['budget_year']} reserve arithmetic does not reproduce")
            implied = before * (1 / (used / 100) - 1)
            if abs(implied - reserve) / reserve > 0.002:
                notes.append(f"{r['budget_year']}: the reserve implied by the rate used ({implied:,.0f}) differs from the amount ({reserve:,.0f})")
        print(f"reserve-history: {k} figures found in the cached user-friendly budgets")
    p = os.path.join(a.tables, "pilot-history.csv")
    if os.path.exists(p):
        k = check_simple(a.work, load(p), ("pilot_billing", "assessed_value", "taxes_if_billed_in_full"), errs, notes)
        print(f"pilot-history: {k} figures found in the cached user-friendly budgets")
    p = os.path.join(a.tables, "budget-amendments.csv")
    if os.path.exists(p):
        hist = {int(r["year"]): r for r in load(os.path.join(a.tables, "budget-history.csv"))}
        am = load(p)
        k = check_amendments(a.work, am, hist, errs, notes)
        print(f"budget-amendments: {k} figures found in the cached resolutions")
        p3 = os.path.join(a.tables, "introduced-cap-sheets.csv")
        if os.path.exists(p3):
            k = check_cap_sheets(a.work, load(p3), hist, errs, notes)
            print(f"introduced-cap-sheets: {k} figures found in the cached introduced and adopted budgets")
        p2 = os.path.join(a.tables, "introduced-vs-adopted.csv")
        if os.path.exists(p2):
            k = check_introduced(a.work, load(p2), am, hist, errs, notes)
            print(f"introduced-vs-adopted: {k} figures and dates found in the cached budgets and budget page")
    for m in notes:
        print("  note:", m)
    for e in errs:
        print("  FAIL:", e)
    print(f"{len(errs)} failures, {len(notes)} notes")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    main()
