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

`python3 scripts/check_quotes.py FILE --work WORKDIR` checks that every quotation in an evidence file occurs in the cached source document. As of Oct 24, 2026: `key-statements.csv` 66 of 66, `money-flows.csv` 53 of 54 (row F014 is a computed total with no quotation), `vendor-owners.csv` 41 of 41, `vote-log.csv` 19 of 19, `salary-ordinances.csv` 18 of 18, `elec-vendor-contributions.csv` 86 of 86 (`--url-col record_link --quote-col record_text`; see below). `dual-roles.csv` holds several URLs and quotations in one row, which the script does not split; each of its 28 quotations was checked against the cached sources of its own row, and all are found.

Run order: `parse_actions.py`, `vendor_awards.py`, `award_process.py`, `award_notices.py`, `notice_check.py --merge`, `vendor_ledger.py`, then `procurement_summary.py`, `vendor_summary.py`, `vendor_mentions.py` (`--min 150000`), and `tactics_tests.py` for the change-order and amount tests. The ELEC tables are built separately, below. `state_property_records.py --work WORKDIR` pulls the State's sale and tax-list rows for the 777 parcels (about 1.2 GB of downloads, deleted after use).

## Family ties and resident facts (added Oct 24, 2026)

| File | What it holds |
|---|---|
| `family-ties.csv` | Every documented family tie that touches town government or town business, one claim per row with its grade, source URL and exact words (FT01 Scarpelli, FT02 and FT03 Tucci, FT04 Evans, FT05 Petracco, FT06 and FT07 context, CT01 the then-Mayor's 2022 answer). 28 rows; 26 quotations verified (the other two rows rest on the project's own tables and say so). |
| `resident-facts.csv` | The household numbers and rules the page uses, each with its URL and exact words: the 2026 average bill and its four parts, where the municipal tax goes, the Township's five-town comparison, the State bid limits (Local Finance Notice 2025-08), the Local Government Ethics Law's definition of immediate family, its "unwarranted privileges" clause and its disclosure and complaint provisions, the courts' conflict rule (*Wyzykowski v. Rizas*, 132 N.J. 509 (1993), RF58 to RF60), the Township's nepotism policy as quoted in a 2024 resolution, and the meeting, comment and records-request rules. 48 rows, 48 quotations verified. |

`python3 scripts/check_quotes.py research/family-ties.csv --work WORKDIR` and the same for `resident-facts.csv` run the quotation check; `relationships-review.csv` is checked with `--url-col evidence_url` (80 of 90 found; the ten that are not are Planning Board attachment pages whose scanned text does not match, unchanged by this update). `scripts/family_leads.py` prints the shared-surname counts the page quotes.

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
| `relationships-review.csv` | Re-check of the 88 mapped relationships. Applied to `data/` (25 fixed, 2 added). |

## New ties found by the research sweeps

`new-ties.csv` holds ties proposed by the research sweeps. Each was checked by a separate agent. On October 30, 2026 every tie not accepted as stated was removed unless another file cites it: 221 confirmed ties and 15 cited "modified" ones remain. For "modified" ties, the `fixes` column says what must change before the tie is accepted. Residential addresses are replaced with "[residential address]". A tie with a `privacy` note stays off the maps.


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


## Taxes, budgets and audits (added Oct 24, 2026)

Read from the Township's Budget page (adopted budgets 2008 to 2026, audits 2009 to 2025, user-friendly budgets) and described in `analysis/budget-and-tax-history.md`. Dollar figures are as printed; where a text layer is cut off or garbled, the figure was read from the page image and the `read_from` column says so.

| File | What it holds |
|---|---|
| `budget-history.csv` | One row per year, 2008 to 2026: the cap sheet line by line (prior-year amount, base, exclusions, new ratables, bank applied, printed maximum, levy on the sheet), the levy actually raised and the library tax, surplus anticipated, and the reserve for uncollected taxes with the rate used. No sheet is posted for 2011 or 2018. |
| `audit-history.csv` | Audit figures, 2009 to 2025: total levy and its split (school, county, municipal, library), cash collected, assessed valuation, and the Current Fund's January 1 balance, amount used in the budget, amount added and December 31 balance. |
| `tax-bill-history.csv` | Average-home figures from the user-friendly budgets (calendar 2014, 2015, 2016 and 2021 to 2025): assessment, municipal, library, school and county tax. |
| `reserve-history.csv` | The reserve for uncollected taxes in the user-friendly budgets: the amount to be raised before it, the rate used, the prior year's actual collection rate, and the reserve at that rate (grade C). |
| `pilot-history.csv` | Long-term tax-exemption agreements in the user-friendly budgets (2022 to 2025): PILOT billing, assessed value and taxes if billed in full. |
| `budget-facts.csv` | 42 quoted facts (BF01 to BF71): cap lines, the sewer move, the reserve, the surplus, State aid, PILOTs, and the places where the Township's documents disagree. Same columns as `resident-facts.csv`. |

### Amendments and the introduced budgets (added Oct 24, 2026)

From the "Resolution to Amend Introduced Budget" in each year's meeting files and the introduced budgets on the Township's Budget page; described in `analysis/budget-and-tax-history.md`, finding F11.

| File | What it holds |
|---|---|
| `budget-amendments.csv` | One row per changed line in ten amendment resolutions (2017 x2, 2019, 2021 x2, 2022, 2023, 2024, 2025, 2026): the line, the "from" and "to" amounts, the change, the source URL and how it was read. Page-image readings are marked. |
| `introduced-vs-adopted.csv` | One row per year, 2016 to 2026 except 2018: dates introduced and adopted (as the Township's Budget page lists them), the levy introduced and adopted, the change, the percentages against the prior year, and the amendments involved. |
| `introduced-cap-sheets.csv` | The cap sheet at introduction and at adoption, 2020 to 2025: maximum, levy, margin, bank applied and, for 2025, the base deduction. |
| `boe-facts.csv` | 44 quoted facts (BE01 to BE43, including the October 2026 forensic audit) from the school district's decks, the State's budget summaries and the district's audit reports, with the Township's own statements about the district. Same columns as `budget-facts.csv`. |
| `family-file-claims.csv` | The 18-family file's claims, one per row (91): the file's words, a verdict (confirmed, partly confirmed, contradicted, misread, unsupported, unverified, lead only, legal reading), a grade, what the record shows, the source URL, an exact quotation (85 checked against the cached document; the other six are absences or legal readings), the earlier audit claim it repeats, and the records request that would settle it. |
| `family-cluster-tests.csv` | Nine firms from the 18-family file and the staff-job contracts: how each is tied to a post-holder (document, or shared surname only), what the Township paid it, and who introduced and how it was awarded. Made by `scripts/family_cluster_tests.py`. |
| `public-comment-topics.csv`, `public-comment-by-year.csv` | What members of the public raised at Board meetings, by topic and year, from the 106 posted verbatim minutes (86 with public speakers). Our keyword classification (C); names and addresses not stored. Made by `scripts/public_comment.py`. |
| `case-on3-timeline.csv` | 30 facts (OC01 to OC30) on the former Roche campus (ON3): lawsuits, the 2021 condemnation resolution, advisers retained and paid, the county board's escrow ruling and the escrow payments, the 2025 zoning, redeveloper designation and agreement, and what the government-relations firm is. 27 quotations verified; OC25 is our sum of the bill lists. |
| `public-comment-subtopics.csv` | Sub-themes of the five broadest resident topics, with speakers and meetings (`scripts/public_comment.py`; grade C). `public-comment-topics.csv` now ranks topics by different speakers and gives the most active speaker's share. |
| `tie-replication.csv` | 11 facts (TR01 to TR11) from running the eight tie-finding methods on every entity (`analysis/tie-methods-review.md`): professionals on both sides (Dassa-Haines, Gaccione & Pomaco, Bowman), a docket-number inconsistency, the Franklin Avenue deal (request for proposals, fee waiver, $4.5 million land sale), and the employer and campaign-vendor sweeps. 8 quotations verified. |
| `oversight-facts.csv` | **New.** 20 facts (OV01 to OV20) from the review of outside checks (`analysis/state-oversight-review.md`): the Washington Avenue warehouse applicant (filing date from the Township's own stamp, the three disclosed owners, the State registry entry for Galaxy Invest Inc., ties checked and none found); the 2022 court order on police records and the two records-lawsuit settlements; the State records council's file on Nutley; the Township audits' recommendations, 2018 to 2025, including the 2025 findings on record keeping and public contracts law; the 2025 fee-waiver ordinance and the Franklin Avenue waiver; and the county appeals board's escrow ruling. 20 quotations verified. |
| `data-center-facts.csv` | **New.** 15 facts (DC01 to DC15) on Assemblyman Venezia and the State's data-center law (`analysis/venezia-data-center.md`): the bill and its sponsors, what it requires and keeps confidential, the State's August 25, 2026 guidance to towns, what the Mayor said on July 7, 2026, and the Assemblyman's ties to the Board. Rows graded B are kept apart as not confirmed. 13 quotations verified; two rows are counts from the State election agency. |
| `data-center-actions.csv` | **New.** 43 facts (DA01 to DA43) on the Kingsland Street data-center zoning (`analysis/data-center-review.md`): how the plan came about (the settlement, the June 17 to July 1, 2025 process, the Planning Board review), every rule the plan changed, what the old M-O zone allowed, the July 15 redeveloper designation, what officials said in December 2025 and July 2026, and the safeguards asked for and not adopted. 43 quotations verified. |
| `kingsland-property.csv` | **New.** 42 facts (KP01 to KP42) on the Kingsland Street land (`analysis/kingsland-property.md`): the four lots and their deed, assessments and taxes from the State's tax list, the 2015 study's account of Roche's wastewater plant, the 2021 to 2025 warehouse fight to its withdrawal with prejudice, what the plan omits on contamination and water, the River Road data center for comparison, and two other towns' adopted bans. 30 quotations verified; rows graded B are kept apart as not confirmed. |
| `owner-ties.csv` | **New.** 7 facts (OT01 to OT07) tying the owners of the 777 seller to another Township deal: Robert Grogan's 25% of 777 Nutley, LLC and 75% of Diamond Springs Real Estate Investment, LLC at the same Florham Park P.O. box, the Diamond Spring tax exemption and resale, the shared land-use lawyer Thomas DiBiasi, and the 'John Canolla' / John Canella inference (graded C). Four quotations verified; three rest on page images checked by eye (see each note). |
| `venezia-donors-summary.csv` | **New.** Itemized gifts to Assemblyman Venezia's committees, 2021 to 2026, by contributor (businesses, unions and committees by name; individuals counted, not named), from the State election agency's records pulled October 31, 2026. |
| `resident-concerns.csv` | 35 facts (RC01 to RC35) on residents' issues: the public-comment count; the Kingsland Street and ON3 sequence (settlement, data-center overlay zone, vacated street, tax exemption) with its votes and special counsel; the flood study promised in 2022, the purchase order that matches it and the flood work since; the Mayor's 2026 address, the 2026 budget and the Washington Avenue warehouse; the 2025 exchange on whether 777 was bid; traffic, parks and who raises spending (RC28 to RC31). 22 quotations verified. |
| `one-nutley-facts.csv` | 33 quoted facts (ON01 to ON33) on the Township and Board of Education partnership: formation, school-building ordinances, the 777 building and rent, the Township's funding claims, the district's side. Same columns as `boe-facts.csv`. 32 quotations checked. |
| `area-coverage.csv` | One row for each of the 125 parts of Nutley government in `data/government-web.json`: department, 2026 budget line, how well this project covers it (deep, partial, thin, none), what we hold, the biggest gap, the next step, whether the records are public now or need a request, and a priority (1 to 3). Used by `analysis/area-by-area-review.md`. |
| `area-review-facts.csv` | 37 facts (AR01 to AR37) found for the area-by-area review and used by the page's department cards and records scorecard: minutes, agendas, recordings and bill lists posted; continued sessions; the State's public disclosure search; the police department's oversight reports; off-duty detail contracts; the garbage contract; the health-services change; the revaluation; closed sessions; affordable housing; lead service lines; the Library's page; posted audits; and the monthly department reports. Same columns as `boe-facts.csv`. 22 quotations checked; the other twelve are counts or absences. |
| `minutes-benchmark.csv` | 294 governing-body meetings, 2021 to 2025: Nutley (from `minutes-posting.csv`), Belleville's Town Council and Lyndhurst's Board of Commissioners (from each town's own meeting listing, October 30, 2026), with whether minutes are posted. Every listed Belleville and Lyndhurst minutes file was opened (166 PDFs). Fact AR35. |
| `minutes-posting.csv` | 517 meetings and sessions of six bodies (Commissioners, Planning, Zoning, Historic Preservation, Rent Leveling, Shade Tree) with whether the agenda, minutes and a recording are posted on the Township's meeting portal, checked October 26, 2026. A meeting counts as held if an agenda or minutes are posted; cancelled meetings and continued sessions without their own agenda are listed but not counted. |
| `police-reports.csv` | The Police Department's internal-affairs summaries for 2022 to 2025 (the State's snapshot format): officers named in complaints pending, opened, closed, sustained, not sustained, open more than 180 days and pending at year end; complaint sources; discipline by type. Every value is checked against the cached text and the arithmetic (pending rolls forward; sustained plus not sustained equals closed). No names. |
| `case-777-timeline.csv` | 39 facts (TL01 to TL39) on how 777 Bloomfield Avenue and the corner lot came to the sellers and then to the Township: the 2021 redevelopment study introduced by Mayor Tucci; the December 18, 2023 deed sales, first read from NJParcels and now confirmed in the State's own sales file (TL16 to TL19); the seller (tax bills went to Genentech, Roche's U.S. headquarters) and the buyers (TL20 to TL24); the LLC's four 25% owners (from the Township's scanned application, read by OCR and checked by eye); the Commissioner's own account; the Township's tax-book values, 2023 to 2026 (TL25 to TL31); and what the records show after the purchase, including the October 2025 re-lotting and the title question (TL32 to TL36); the school board's December 11, 2023 vote to seek State preschool aid, one week before the deeds, and the Township's later statement that 777 gave the district the space (TL37, TL38); and, for balance, the owners' campaign gifts (TL39). 21 quotations verified; the State-file rows carry their field values in the note, and the C rows say what they rest on. Used by `analysis/case-777-bloomfield.md`, `analysis/our-view.md`, `analysis/tactics.md` and the page. |
| `state-property-records.csv` | **New.** The State's own sale (SR1A) and tax-list (MOD-IV) rows for 777 and 789 Bloomfield Avenue, 413 Kingsland Street and the two 800 Bloomfield units, the four Kingsland Street redevelopment lots (Block 2000, Lots 1, 4 and 5; Block 2101, Lot 1) and 492 River Road, 2023 to 2026: deed book and page, dates, price, transfer fee, the State's usability code, assessed values, exempt status, acreage, zone, the prior year's tax, and the owner's mailing city (private street addresses withheld). The public files carry no owner or party names. Made by `scripts/state_property_records.py`. |
| `tactics-facts.csv` | 25 rows (TX01 to TX26) behind the tactic cards: the published standards quoted on them (a guide for investigators of public contracts, the State Comptroller's 2013 Chesterfield report) and the results of the two contracting tests (TX01 to TX14); the 2025 open-records and open-meetings counsel contract, its growth to $182,800 and the December 2025 abstention (TX15 to TX19); change orders after the contract year and the payments to the Inglesino firm (TX20, TX21); and who introduced and seconded the actions behind the cards (TX22 to TX26). 17 quotations verified. |
| `change-order-growth.csv` | **New.** Every contract with a change order in the Clerk's posted notices (2021 to 2026): original award, change orders, total, growth, and whether it started at or under $17,500 and ended above it. One notice typo (346-2 for 346-21) is corrected in the script, with its reason. Made by `scripts/tactics_tests.py`. |
| `award-amount-bands.csv`, `no-bid-awards-near-limit.csv` | **New.** No-bid award amounts in $2,500 bands and at round figures, and every no-bid award from $12,500 to $20,000, to test whether awards cluster just under $17,500 (they do not). Same award items and grouping as the page's no-bid share. Made by `scripts/tactics_tests.py`. |

`python3 -I scripts/check_budget_history.py --work WORKDIR` checks that every figure in the first five tables occurs in the cached text of its source, that the cap arithmetic and the fund-balance roll-forward hold, and that each year's levy equals the next sheet's prior-year amount (0 failures; notes for figures read from page images or from noisy older text layers). It also checks the three amendment tables: each figure in the resolution's text (or noted as read from the image), each change as to minus from, revenue and appropriation totals equal, each amended levy equal to the adopted levy, and the dates against the Township's Budget page. `python3 -I scripts/check_quotes.py --work WORKDIR research/budget-facts.csv` checks the quotations (42 of 42); the same command on `research/boe-facts.csv` checks 39 of 39. `python3 -I scripts/budget_charts.py` redraws the four charts in `analysis/charts/`.

