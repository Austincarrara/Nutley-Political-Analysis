# Whole-project review: what we hold, what is thin, and the next area to read

Prepared October 24, 2026. This is the stock-take the project asked for after the family-ties review: look at everything as a whole, find where the evidence is thin against where the money and power are, and choose the next area. Counts are from the files in this repository; "cited" means a document's URL appears anywhere in the research tables, which is a loose test of whether it has been used.

> **October 26 update.** `area-by-area-review.md` repeats this stock-take for every one of the 125 parts of Nutley government, adds a check of which meetings have posted minutes (35 of 141 Commissioners' meetings since 2021 have none), and ranks the next research areas and the ways to make the material clear to residents. Where the two differ, the newer review is current.

## 1. What the project holds

| Layer | What is in the repository | Size |
|---|---|---|
| Board of Commissioners actions | Resolutions and ordinance stages, 2021 to 2026, with sponsor, department and amount (`actions.csv`) | 2,360 rows |
| Money paid | Bill-list lines, January 2021 to October 6, 2026, rolled up by payee (`payments.csv`, `vendor-ledger.csv`) | 27,836 lines, 2,204 payees, $722.5M |
| Who owns the suppliers | Owners and principals with source and grade (`vendor-owners.csv`), same-name leads (`dual-roles.csv`, `family-leads.csv`) | 41 owner rows |
| Campaign money | Every itemized gift and expense of the 129 Nutley committees on the ELEC site, cross-matched to payees and awards | 993 gifts, 1,130 expenses |
| People and roles | Names and titles the Township, the Library and the School District publish (`staff-roster.csv`) | 242 rows |
| Ties and checks | Graded relationships, new ties, family ties, record-by-record verification | 92 relationships, 384 new ties, 28 family-tie rows, 550 records checked |
| Land-use boards | Planning, Zoning, Historic Preservation, Rent Leveling and Shade Tree agendas and minutes (`board_files.csv`) | 851 files |
| **Taxes and budgets (new)** | 19 adopted budgets (2008 to 2026), the introduced budgets and 10 amendment resolutions compared, 17 audits (2009 to 2025), 8 user-friendly budgets, the reserve, PILOT and sewer facts | 8 tables, 42 quoted facts |
| **Board of Education (new)** | The district's budget decks, State budget summaries, audit management reports 2023 to 2025 and the 2024 audit, set beside the Township's budgets | `boe-facts.csv`, 39 quoted facts |
| The draft page | A resident-facing page with 19 evidence cards, a glossary, a family section and the tax-bill panel | `site/`, published as an Artifact |

## 2. Where the money is, and how much of it we have read

The 2025 property-tax levy was $134.5 million (Township audit). Who sets each part, and whether the project had read it before this round:

| Part of the bill | 2025 amount | Share | Who decides | Read before this round? |
|---|---:|---:|---|---|
| School levy | $68.8M | 51.1% | Board of Education (elected); the Township collects it | No: staff roster, one counsel contract, the 777 lease link |
| Municipal levy plus library | $45.7M | 34.0% | Board of Commissioners (library by State formula) | Only spending (bill lists) and deals, not how the levy is set |
| County | $19.7M | 14.7% | Essex County | Out of scope |

Of the $722.5M the Township paid out through its bill lists since January 2021, $641.6M is pass-through (school taxes $355.3M, county, pensions, benefits), $78.1M went to 1,493 suppliers and service providers, and $2.8M to individuals. So the supplier work covered about 11% of the dollars that pass through the Township, and none of the part the Commissioners control most directly: the levy itself.

Within the municipal budget, the 2026 user-friendly budget shows $50.6M of personnel cost (253 full-time and 63 part-time positions; police and fire $31.5M of it) and $12.0M of health benefits. Payroll is not in the bill lists and is not yet read.

## 3. Where the power is, and how much of the record we have read

| Body | What it decides | Files held | Cited in the research |
|---|---|---:|---:|
| Board of Commissioners | Budget and levy, contracts, appointments, redevelopment, sewer and water pricing | Agendas, minutes, resolutions, ordinances and bill lists 2019 to 2026, parsed into the actions catalog | Fully parsed; 550 records checked |
| Planning Board | Site plans, subdivisions, redevelopment plans | 347 | 74 (21%) |
| Zoning Board of Adjustment | Variances | 365 | 21 (6%) |
| Historic Preservation Committee | Reviews in historic areas | 89 | 5 (6%) |
| Rent Leveling Board | Rent increases | 45 | 3 (7%) |
| Board of Education | School budget, hiring, the lease at 777 Bloomfield | Budget decks, State summaries and audit reports read in round 2 (39 quoted facts); board minutes still thin | Partly read |
| Library trustees | Library budget (the levy follows a formula) | Roster only | Thin |

The land-use boards are the biggest pile of documents with the least read from it.

## 4. Candidate areas for the next round

Scored on four questions: how much money or how many households it touches, how directly the Commissioners control it, whether the documents are already in hand or public, and whether the finding can be checked from the documents alone.

| Rank | Area | Money or reach | Commissioners' control | Documents | Checkable now |
|---:|---|---|---|---|---|
| 1 (done) | **How the levy, the cap, the surplus and the sewer fee are set** | $45.7M levy; every household | Direct | Complete: 19 budgets, 17 audits, 8 user-friendly budgets | Yes |
| 2 (done) | **Board of Education budget, deficit and ties to the Township** | $68.8M levy, 51% of the bill; a reported deficit of about $7M (records 144 and 269 in `record-triage.csv`, partly verified); a state monitor (S024) | None; but the Township buys the Pre-K building the district rents (777 lease), pays crossing guards (S025) and shares counsel and a grant consultant (S023, S027) | Fetched and read in round 2; minutes, forensic report and monitor reports still unseen | Yes, all public |
| 3 | Land-use boards: applicants, attorneys and recusals against vendors and donors | Property values, redevelopment, PILOT deals ($2.96M a year billed) | Appointments | 851 files in hand | Yes, needs parsing |
| 4 | Payroll, overtime, retirement payouts | $50.6M personnel cost | Direct | Aggregates only (UFB-7); individual pay needs OPRA | Limited |
| 5 | Water and sewer pricing | $11.5M utility, $6.5M of it sewer | Direct | Rates and utility budget; the rate study is missing | Partly |
| Closed | Campaign money; family ties; same-name vendor leads (Scheidel, Gabriele) | | | Done | Done |

## 5. The decision

**First, the revenue side**, because it is where the five Commissioners decide the most for every household, the documents were all public, and it can be tested against the Township's own numbers. That work is done and is in `analysis/budget-and-tax-history.md`. **Next, the Board of Education**, for three reasons: it is more than half the bill and has risen the fastest (45% since 2009 against 33% for municipal plus library); the Township's largest transaction, the $9.8M Bloomfield Avenue building, is for the district; and the documents are public. That work is done and is in `analysis/board-of-education.md`; reading the budget amendments along the way added a second finding about the introduced and adopted levy (`budget-and-tax-history.md`, F11). **Then the land-use boards**, which hold the most unread documents and connect to the PILOT and redevelopment deals.

## 6. What the new work changes

- **It does not support "taxing to the limit every year."** The levy was under the cap's maximum in 14 of 17 years, and grew about 1.2% a year from 2010 to 2022 including the library tax. It was at the limit in 2010 ($1 under), 2024 and 2025.
- **It does support a narrower, checkable pattern**: banked room was left unused in 2019 to 2023 and spent in 2024 and 2025 as the sewer cost left the levy; the 2026 sheet allows 11.3% because the statute excludes health, pension, debt and capital increases; the levy plus the library tax was held flat to the dollar in 2020; the reserve for uncollected taxes is set about two points below the collection rate actually achieved; and about $5M of surplus is counted as revenue each year.
- **It adds a new kind of finding: the Township's own resident-facing documents disagree** with its budgets and audits in four places (the 2021 levy in the cap-bank tables, the 2023 levy and a "0.77% cut" in the 2024 user-friendly budget, the 2022 average-home figures, the carried-forward bank balance). That belongs next to area 12 in `areas-of-concern.md`.
- **It changes the framing for residents.** The Commissioners set about a third of the bill; the school levy is half of it and grew faster. A page that is fair to residents has to say both.

## 7. What to do next, in order

1. **Board of Education round (done)**: the district's budget decks, State summaries, audit reports and the 2024 audit were read and checked; the board minutes, forensic report and monitor material are not public in the files read and are in OPRA section L.
1a. **One Nutley and the 18-family file (done, Oct 25)**: `analysis/one-nutley.md` and `analysis/family-file-audit.md`. The first sets out the Township-district partnership and what it has spent; the second checks the 91 claims of the family chart and finds relationships documented for two clusters of eighteen.
2. **Land-use round**: parse the 851 files into applicants, attorneys and block/lot; match against vendors, donors and the 777 and PILOT deals; read recusals.
3. **Benchmark** (task #28): the Township's own 2026 table compares Nutley with Belleville, Bloomfield, West Orange and Montclair (chosen by the Township, RF24), and its 2025 deck groups nine Essex County towns as most comparable (Newark, Irvington, East Orange, Belleville, Bloomfield, Orange, West Orange, Montclair, Millburn). I need a list of towns you accept as fair comparisons before comparing no-bid shares, levies against caps and sewer fees.
4. **The page**: add Taxes and School sections only after the presentation plan (`analysis/presentation-plan.md`) is settled. The page's text assumes 19 cards in several places, so this is a short build, not a one-line change.
5. **Before anything is public**: ten business days for each named party to reply, and a lawyer's read, as already planned.

## 8. Open leads and what would settle them

| Lead | Status | What would settle it |
|---|---|---|
| Commissioner Tucci's recusal statement against three Aye votes on bill lists with 777 payments | Open (A for both records) | Clerk's tally sheets (OPRA B) |
| Same-name leads: Cafone, Berry, Tangorra, Tolve | Open, grade D | Financial disclosure statements, the nepotism policy, asking |
| Scheidel (Zoning Board) and Advanced Mechanical; Gabriele Roofing | Checked: nothing found in public sources | The company's state filings |
| The unlabeled $2,982,834 line in the 2025 cap sheet | Narrowed: it was $782,834 on the April 1 introduced sheet; $2,200,000 was added by June 17; the reason is not stated | CFO worksheet (OPRA K-10) |
| The $1,000,000 difference in the 2021 levy in the bank tables | Explained (C): the tables carry the levy of Resolution 173-21, rescinded on Aug 3, 2021 | Confirm with the CFO (OPRA K-3) |
| The 2024 user-friendly budget's 2023 levy ($43.16M against $42.04M) | New, open | CFO workpapers (OPRA K) |
| Why the 2026 surplus applied rose $250,000 between introduction and adoption | Shown by Resolution 134-26 (surplus +$250,000, new $500,000 payment to the utility); no reason stated | CFO explanation (OPRA K-6) |
| The Board of Education's reported $7M deficit | Verified in the district's own documents (BE01 to BE10); the forensic result is open | Forensic report (OPRA L-1) |
| Why the levy is cut after introduction in 7 of 10 years, and why the 2025 base deduction grew by $2,200,000 | New, open | CFO explanation and DLGS correspondence (OPRA K-6, K-10) |
| The district's side of the crossing guard payments, and the 2024 and 2026 gaps | New, open | Agreements and payment records (OPRA L-6) |
| The 2026-27 school levy (+9.2%, benefits +33%) and how it reaches the bill | New, open | Adopted budget and levy worksheet (OPRA L-4, L-5) |
| Owners of Thomas Greco Publishing and Gabriele Roofing | Blocked: the State business registry is behind a verification wall | Registry search by a person, or OPRA to the Township for disclosure statements (OPRA M-3) |
| Whether the Board of Education President and the Township's Assistant Director of Public Works are one person | Open (C) | School Ethics Act disclosure (OPRA L-9) |
| The Shared Service/Use Agreement behind One Nutley and the lease for the 777 building | Open | The agreement, committee records and lease (OPRA L-10, L-7) |
| Whether Ordinances 3606 and 3607 (water and sewer rates) were later adopted | Tabled Apr 7, 2026; no later action in the files | Minutes and tally (OPRA M-7) |
