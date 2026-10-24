# research/ — staging area

Everything here is **staged research for the planning stage**. It is not on the maps yet. Files fall into three groups:

- catalogs parsed from Township records by scripts
- review results from independent checking agents
- new ties waiting to be accepted into `data/`

## Catalogs parsed from Township meeting files (2019–2026)

| File | What it is | Made by |
|---|---|---|
| `actions.csv` | Every Board of Commissioners resolution and ordinance stage, 2021–2026: number, meeting date, sponsor and department, keyword category, amount, title and document link | `scripts/parse_actions.py` |
| `payments.csv` | Every bill-list line, 2021–2026: PO, vendor, bill-list section, amount, and whether that bill list's parsed totals matched its printed totals | same |
| `vendor_totals.csv` | Bill-list totals per payee (names normalized) by year and section. Includes pass-through money (school and county taxes, pensions, health benefits) | same |
| `abstentions.csv` | Every "abstain"/"recuse" remark in the Board's verbatim minutes, with the preceding transcript | same |
| `board_files.csv` | Planning, Zoning, Historic Preservation, Rent Leveling and Shade Tree files, with block/lot numbers, addresses, applicants and attorneys mentioned | same |

Category labels in `actions.csv` are keyword guesses. Titles and amounts are the Township's own words.


## People and roles (added Oct 23, 2026)

| File | What it is | Made by |
|---|---|---|
| `staff-roster.csv` | Names, titles, offices and terms that the Township, the Free Public Library and the School District publish for their own staff, boards and committees (242 role rows). No phone numbers, e-mail addresses or home addresses. Classroom teachers, nurses and counselors are left out. | `scripts/build_staff_roster.py` (parser in `scripts/staff_roster.py`) |
| `dual-roles.csv` | Same-name matches across governments, or between a staff job and a board seat, with what the Township's own documents show about each and a grade. A hit says "same name", not "same person", until the `same_person_status` column says it is documented. | `scripts/find_dual_roles.py`, then checked by hand against minutes and resolutions |

## Vendors, owners and money (added Oct 23, 2026)

| File | What it is |
|---|---|
| `vendor-ledger.csv` | Every payee in the bill lists (Jan 2021 to Oct 6, 2026), name variants merged and classified as pass-through, supplier or service provider, or individual. Individuals are not named unless the same name is on the staff roster. Built by `scripts/vendor_ledger.py`; the classification is a heuristic and the `class_basis` column says which rule applied. |
| `vendor-awards.csv` | Contract-type agenda items linked to the payees they name, with the process the resolution text describes (`scripts/vendor_awards.py`, `scripts/award_process.py`). `award_type_mine` is my own reading; `award_type` takes the Clerk's notice where my reading was silent (`award_type_source` says which). |
| `award-notices.csv`, `notice-check.csv` | The Clerk's published contract notices (2021 to Oct 20, 2026): 227 entries with resolution number, awardee name and business address, term, nature, amount and the process the Township states; and the comparison of each with my label (`scripts/award_notices.py`, `scripts/notice_check.py`). Street addresses of individuals are withheld. |
| `vendor-summary.csv`, `procurement-summary.csv` | Per-vendor roll-up (payments, award mix, sponsoring commissioner, owner status) and the by-year mix of award processes. |
| `vendor-owners.csv` | Owners, principals and named professionals, each with a source URL, an exact quotation and a grade. |
| `money-flows.csv`, `vote-log.csv`, `key-statements.csv` | Sourced figures, recorded votes and quoted statements behind the case file and the areas of concern. |
| `salary-ordinances.csv` | Adoption date against effective date for every salary ordinance in the posted files. |
| `owner-lookup-worklist.csv` | The 60 largest contracted suppliers, with the award items, the legal name and address in the Clerk's notices where one exists, and the records to request to learn their owners. |

`python3 scripts/check_quotes.py FILE --work WORKDIR` checks that every quotation in an evidence file occurs in the cached source document. As of Oct 24, 2026: `key-statements.csv` 66 of 66, `money-flows.csv` 53 of 54 (row F014 is a computed total with no quotation), `vendor-owners.csv` 41 of 41, `vote-log.csv` 19 of 19, `salary-ordinances.csv` 18 of 18, `elec-vendor-contributions.csv` 86 of 86 (`--url-col record_link --quote-col record_text`; see below). `dual-roles.csv` holds several URLs and quotations in one row, which the script does not split; each of its 28 quotations was checked against the cached sources of its own row, and all are found.

Run order: `parse_actions.py`, `vendor_awards.py`, `award_process.py`, `award_notices.py`, `notice_check.py --merge`, `vendor_ledger.py`, then `procurement_summary.py`, `vendor_summary.py`, `owner_worklist.py`, `vendor_mentions.py` (`--min 150000`). The ELEC tables are built separately, below.

## Campaign finance (added Oct 24, 2026)

Pulled from the Election Law Enforcement Commission's public e-file site (`scripts/elec_pull.py`), cross-matched to the Township's payees and awards (`scripts/elec_crossmatch.py`) and re-checked record by record (`scripts/elec_verify.py`). Analysis: `analysis/campaign-finance.md`; how the data was obtained: `analysis/campaign-finance-request.md`. An ELEC row is a filing (grade A). The step from a donor to a Township supplier is a name or employer match (grade C). Individuals' street addresses are not in the tables. Run order: `elec_pull.py recipients`, `received`, `expenses`, `search`; then `elec_crossmatch.py`; then `elec_verify.py`.

| File | What it is |
|---|---|
| `elec-recipients.csv` | The 129 committees located in Nutley (candidate, school-board, joint-candidate and party) with their ELEC entity IDs |
| `elec-contributions-nutley.csv` | Their 993 itemized contributions ($493,990, March 2013 to June 2026), with recipient group, donor class, employer class and the ELEC record link |
| `elec-record-check.csv` | Each of the 993 rows compared with ELEC's own per-record endpoint: 993 of 993 match |
| `elec-expenses-nutley.csv` | Their 1,130 expenditures ($689,417) with a spending category |
| `elec-donor-summary.csv`, `elec-top-donors.csv`, `elec-expense-summary.csv`, `elec-expense-payees.csv` | Roll-ups by recipient group and donor class, the largest donors, spending by category, and payees (with the Township's payments to the same name where one matches) |
| `elec-vendor-contributions.csv` | The 86 rows (85 gifts) from donors whose name, or stated employer, matches a name the Township pays or awards, with the matching rule and strength and the Township's payments around the gift. `record_text` is a one-line rendering of the ELEC record, checked against the snapshot the verifier stores |
| `elec-award-windows.csv` | For each of 201 no-bid, sole-source or professional-services awards: gifts from matched donors in the 12 months before, the 12 months after and inside the stated term |
| `elec-name-matches.csv` | Statewide search rows for those donor names (752), to show how large Nutley is in each donor's giving |

## Review results

| File | What it is |
|---|---|
| `corrections-review.csv` | Two independent re-checks of the 30 corrections in `data/conflicts.csv` (Oct 17, 2026). Applied to `data/`. |
| `relationships-review.csv` | Re-check of the 88 mapped relationships. Applied to `data/` (25 fixed, 2 added). |
| `record-verification.csv`, `record-triage.csv` | Claim-by-claim verification of the 550 spreadsheet records. Done (550 of 550). |

## New ties found by the research sweeps

`new-ties.csv` holds ties proposed by the research sweeps. Each was checked by a separate agent (`verdict`: confirmed, modified or rejected). For "modified" ties, the `fixes` column says what must change before the tie is accepted. Residential addresses are replaced with "[residential address]". A tie with a `privacy` note stays off the maps.

`patterns.md` summarizes patterns and coverage gaps reported by each sweep, with links to the documents.

Sweeps done so far, and where their verification stands:
- abstentions and recusals: verified
- professional appointments and contracts: verified
- vendor payments: verified
- Planning Board: verified
- redevelopment and PILOTs: verified
- board appointments: verified

Rows marked `not verified` must be verified before they are used.

Still to run:
- regional bodies
- Zoning Board
- documented kinship

The organization plan for the finished site is `analysis/site-plan.md`.
