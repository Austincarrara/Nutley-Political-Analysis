# Campaign-finance data: how it was obtained and what is still needed

**Status (October 24, 2026).** The ELEC data this note originally asked you to export by hand has been obtained. The search pages at `elec.nj.gov` are behind a bot filter, but the Commission's public e-file site, `njelecefilesearch.com`, answers the same questions through JSON endpoints that a browser calls one request at a time. I pulled them with `scripts/elec_pull.py` at a pause of under a second per request, using only what a visitor's browser would fetch, and did not try to get around the filter on `elec.nj.gov`.

What was pulled (`analysis/campaign-finance.md` has the analysis):
- 129 committees located in Nutley: candidate, school-board, joint-candidate and party committees (`research/elec-recipients.csv`).
- Their 993 itemized contributions, March 14, 2013 to June 2, 2026, $493,990 (`research/elec-contributions-nutley.csv`). Every row was re-fetched from the site's own per-record endpoint and matches on contributor, type, date, amount, recipient, city and employer (`research/elec-record-check.csv`, `scripts/elec_verify.py`).
- Their 1,130 expenditures, $689,417 (`research/elec-expenses-nutley.csv`).
- Statewide search rows for each donor name that matches a Township supplier (`research/elec-name-matches.csv`), to show how large Nutley is in each donor's giving.

To refresh: `python3 scripts/elec_pull.py recipients|received|expenses|search ...`, then `python3 scripts/elec_crossmatch.py` and `python3 scripts/elec_verify.py` (each script's docstring gives its arguments).

## Still to obtain

These are records the public e-file search does not show, or that the Township holds.

1. **Business Entity annual disclosures (ELEC Form BE)** for the firms in `analysis/campaign-finance.md` section 4: Antonelli, Kantor and Rivera; O'Toole Scrivo; Iacullo, Martino & Reinitz; Dassa-Haines Architectural Group; Bruno and Ferraro. They list a contractor's gifts and public contracts, and would show whether the firm itself reported the gifts. The page for them is on `elec.nj.gov`, which blocked automated access. A person using an ordinary browser can read them; save what you find to `data/elec/` or attach it.
2. **The Township's signed Business Entity Disclosure Certifications and determinations of value** for each award in cases A to D, with their dates (`analysis/opra-requests.md`, items G and H).
3. **Party-committee receipts, 2023 to 2026.** The four Nutley party committees are registered with ELEC but show no itemized contributions in the data pulled. Gifts to a party committee no longer bar a no-bid award after the 2023 amendments, so this is context only.
4. **Gifts to Essex County and legislative candidates** by the same firms. They do not bar a Nutley award, but the vendors' certifications are supposed to list them.
5. **ELEC complaints and decisions** naming a firm. The Commission's list cannot be searched by firm name; a Nutley candidate or committee has no entry.

## How the data is used

Each gift is a dated row with its ELEC record link. The step from a donor name to the Township's supplier is a name or employer match and is graded C wherever it appears. Timelines put a gift and an award side by side; nothing says that one caused the other.
