# The record as a whole, after the 18 families: what stands, what residents raise, and what to improve

Prepared October 30, 2026; flooding and the Kingsland Street votes added the same day. The "18 families" file did not hold up as a family network: two documented family ties to commissioners, not eighteen (`family-file-audit.md`). This review steps back. It asks:
- what the record supports without the file;
- what residents themselves raise;
- what was verified again this round;
- what to improve, and which graphs to make next.

Grades: A official record, B a party's own statement or the press, C our reading or arithmetic.

## 1. What stands without the 18 families

The case never depended on the file. Its strongest parts come from the Township's own records:

| Area | Status | Why it holds |
|---|---|---|
| 777 Bloomfield Avenue | Strongest | The State's sale records ($1.8 million, December 2023), the ordinances ($9.8 million), the bill lists ($9.03 million paid before any deed), and Commissioner Tucci's own statement about a brother. |
| Recusal against the votes | Strong | The posted minutes show Aye votes on three bill lists that paid the sellers, against his statement that he recused himself from every vote on the building. |
| No-bid work that grows | Strong on pattern | The Clerk's posted change-order notices: 37 change orders, $1.13 million; one firm with almost half. |
| Role-linked contracting | Strong | Three directory posts bought from the post-holder's own firm; documented-tie firms received $10.4 million (`family-cluster-tests.csv`). |
| The thin public record | Strong on pattern | Minutes missing for 35 of 141 meetings, 16 of 25 in 2024. |
| Gifts near contracts | Moderate | The ELEC records are official; the link from a donor's name to a firm is our reading (C). |
| **Kingsland Street and ON3 (new this round)** | Documented sequence | The Township's own ordinances and minutes (section 3): a settlement given to the Board a day before its 5-0 vote, then a data-center zone, a vacated street and a tax exemption for the same developer, each 5-0. Not a finding of wrongdoing; a resident issue the record lets anyone follow. |
| **The flood study (new this round)** | Documented promise, missing result | The award and the minutes (section 3a): an $85,000 no-bid study promised "within a month" in September 2022, with no final report in the posted files (C). |

What fell away with the file: the claim that commissioners place each other's relatives, the pay figures, the "52+ posts", and 14 of the 18 clusters. None of it is on the page.

## 2. What residents raise

**From the record.** `scripts/public_comment.py` reads the speakers' words in the posted verbatim minutes. It covers 106 Board meetings since 2021; members of the public spoke at 86. Each turn is tagged by topic. Names and addresses are not stored. The topics, by the number of meetings at which residents raised them (`research/public-comment-topics.csv`, grade C):

**Corrected October 30** (`resident-concerns.md` section 1): the first count read "park" as a verb and "Public Safety" bill-list items as safety talk, and ranked by meetings only. Ranked now by how many different people raised each topic:

| Topic | Speakers | Meetings | Topic | Speakers | Meetings |
|---|---|---|---|---|---|
| Development and redevelopment | 39 | 30 | Taxes and the budget | 23 | 23 |
| Traffic, parking and speeding | 34 | 30 | Flooding and stormwater | 20 | 21 |
| Schools and the Board of Education | 31 | 23 | Garbage and recycling | 17 | 12 |
| Police, fire and safety | 30 | 30 | Contracts, bills and lawyers' fees | 14 | 33 |
| Parks, fields and trees | 28 | 26 | Records, minutes and transparency | 12 | 25 |

Two observations, both from the counts:
- **777 Bloomfield Avenue came up from the public at only one posted meeting.** The meetings that introduced the purchase, and two that paid for it, have no posted minutes, so residents' words at those meetings cannot be counted.
- **2024 has posted minutes for 9 meetings, against 21 to 24 in each other full year,** so every topic dips that year. The dip is in the record, not necessarily in residents' interest.

How the count was checked:
- Samples from every topic were read by hand.
- Three false matches were found and fixed: "five minutes" (the speaking-time rule), street names in speakers' addresses, and "relative to".
- Speakers who are not residents are excluded by name: the Township's lawyers, a revaluation firm, the ON3 developer.

The count is approximate and is labeled so on the page.

**From the press and the Township** (`research/resident-concerns.csv`, RC01 to RC24; 18 quotations verified against the cached sources):
- **Taxes.** The proposed 2026 municipal budget added about $340 to the average bill: $322 municipal and $18 library (Patch, May 2026). The page's $324 and $20 come from the Township's budget presentation; the difference is the budget's stage.
- **Warehouses.** In 2025 residents petitioned against a truck terminal and warehouse on Kingsland Street. In August 2026 they opposed a 27,000-square-foot warehouse on Washington Avenue before the Zoning Board (News 12).
- **Data centers.** See section 3.
- **The 2026 State of the Township address** does not mention flooding, stormwater, traffic, public records or transparency. It mentions parking once. Residents raised flooding at 21 posted meetings and records at 25.

## 3. A resident issue followed through the record: Kingsland Street

All A unless marked.

1. **June 3, 2025.** The Board authorized a settlement with Prism, owner of the former Roche campus (ON3), ending their litigation (Res. 141-25; re-authorized July 15, Res. 190-25). The settlement document is not posted. The resolution says the agreement was "provided to the Board of Commissioners on or about June 2nd, 2025", the evening before. The Mayor moved it with "I assume no one has any questions"; none was asked, and it passed 5-0 (RC22).
   - The Township's special counsel for ON3, who presented the settlement, is from O'Toole Scrivo (RC24). That firm's 2025 ON3 contract (Res. 9-25) went from $50,000 to $148,516 in four change orders, the first two in August and September 2025. In June 2024 two of its named partners each gave $1,000 to Commissioner Tucci's committee (TX12, C).
2. **The warehouse is withdrawn.** As part of the settlement, the redeveloper withdrew its application for a truck terminal and warehouse on Kingsland Street (the Mayor's 2026 address).
3. **July 1, 2025.** Ordinance 3589, introduced by Mayor Kelly, created an overlay zone "SO THAT THE PROPERTY CAN BE REDEVELOPED INTO A DATA CENTER OR OTHER USES." Adopted 5-0. At the hearing, counsel for Nutley Lumber objected to the "overlooking of stormwater issues and flooding issues" (RC21).
4. **Prism's account (B).** Prism then said the 11-acre site "can accommodate a major data center."
5. **July 15, 2025.** Ordinance 3591 released part of Windsor Place, a paper street, at a Prism entity's request, after the settlement. Adopted 5-0. The posted ordinance states no payment (C).
6. **October 7, 2025.** Ordinance 3600, introduced by Deputy Mayor Evans, granted a long-term tax exemption to a Prism entity. It rests on "Proposed PILOT Terms" kept in a separate document. Its "would not be feasible … but for" recital is standard under the State's long-term tax exemption law. No member of the public spoke at the hearing ("Seeing no one, move to close public hearing"), and it was adopted 5-0 (RC23).
7. **June 11, 2026.** The Mayor told residents that no data-center application had been filed and any would be carefully reviewed.

**What it shows.** Residents' warehouse opposition was resolved by a settlement whose text is not public, adopted a day after the commissioners received it, without a question. The Board then zoned the site for a data center, and gave a public street and a tax exemption to the same developer on terms not posted, every vote 5-0. The objection on the record about stormwater and flooding came from a business's lawyer; no resident spoke at the tax-exemption hearing. Residents did speak about data centers at the meetings where the plans were introduced.

**What it does not show.** No gift from Prism or its people appears in the commissioners' campaign filings. No record shows the terms were improper.

**What would settle it.** The settlement agreement, the PILOT terms, the value of the vacated street, and any traffic and stormwater studies for the site: records request P.

**Followed further (October 30):** the full ON3 record from 2021 is in `case-on3.md`. It adds the 2021 condemnation resolution, the county board's 2022 ruling on Prism's escrow charges, the $177,996.71 paid to close the escrow two weeks after the settlement, and $553,055 paid to four ON3-only advisers, $359,000 of it to a government-relations retainer funded by all five departments.

## 3a. Flooding: a study promised, not posted

Residents raised flooding at 21 posted Board meetings, more than garbage, water and sewer, or spills. The record of the Township's answer:

| Date | What the record shows | Grade | Row |
|---|---|---|---|
| January 18, 2022 | The Board awards Pennoni Associates, the firm of the Township's current Municipal Engineer, $85,000 without bidding for a township-wide hydraulic and hydrologic study of the drainage system (Res. 28-22, introduced by Commissioner Scarpelli). Term to January 31, 2023. | A | RC14, O029 |
| April 5, 2022 | Asked by a resident about flooding after Ida, Commissioner Scarpelli says the engineers are "going to be doing a whole study of the entire system." | A | RC15 |
| September 20, 2022 | Asked again, Mayor Scarpelli: a first draft within a week or so, and "hopefully within the - a month, we'll have the final report." | A | RC16 |
| September 20, 2022 to July 15, 2025 | One Pennoni purchase order for Public Works opened in 2022 (22-00266) is paid exactly $85,000.00 in 11 payments, the study's limit; $59,500 of it by July 18, 2023. The bill lists do not describe the work, so the match is ours. | C | RC27 |
| September 5, 2023 | Asked again, seven months after the contract term ended: "We have a report that's still in the draft." | A | RC17 |
| November 21, 2024 | The Board awards Joseph M. Sanzari, Inc. up to $580,000, through a Bergen County cooperative, for flood mitigation of a Memorial Park pond damaged by Ida (Res. 339-24, Commissioner Tucci). The bill lists show $560,000 paid in 2025 (our sum). | A | RC20 |
| October 30, 2026 | No final report is in any of the 3,625 posted Township files collected. Absence from the files does not prove the report does not exist. | C | RC18 |

One resident asked for progress four times, from April 2022 to September 2023 (RC19; not named). The Mayor's 2026 address does not mention flooding (RC09).

**What it shows.** A no-bid study awarded in 2022, promised within a month and, on our match, paid in full, has not reached the public four years later, while residents kept asking. The firm that holds the contract is the firm of the Township's current Municipal Engineer.

**What it does not show.** That the study was never finished, or that its findings were withheld on purpose. The Township may hold a final report it has not posted.

**What would settle it.** Request P: the study, draft or final; Pennoni's invoices; the stormwater management plan; drainage spending by year; any stormwater review for Kingsland Street and ON3.

## 4. Verified again this round

The quotation check (`scripts/check_quotes.py`) was rerun over every research table that carries quotations. **Correction (October 30):** the first run of this section reported 617 and did not include `new-ties.csv`, the research sweeps' working table. The full count:
- **The evidence tables** (every table but `new-ties.csv`): 648 quotations matched their cached sources word for word. The only exceptions are 10 rows in `relationships-review.csv`. Each quotes a scanned disclosure form or an assignment resolution that a machine cannot read reliably, and each was checked by eye when added. None of the 22 links added on October 28 is among them.
- **`new-ties.csv`:** 325 quotations matched word for word. Another 42 match once transcript line numbers, elisions (…), spacing and the "[residential address]" redactions are allowed for.
- **Removed:** 16 proposed ties marked "modified" whose quotations are not in the linked file. None was used on the page, the map or in any document. They remain in the repository's history.
- The build's checks pass: grades, references, wording, totals. The new sections (the Kingsland Street sequence, the public-comment chart and the area outline) are checked the same way.

Two corrections were caught in this round:
- **The chart's "not in the address" marking.** It first included traffic; the address mentions parking once, so only flooding and records are marked.
- **Two statements graded A.** They rested on our reading, so they are now graded C.

## 5. Areas to improve

1. **Put residents first.** The page answers the questions the project asked. The chart in section 2 shows what residents ask: parks, safety, development, traffic, records, taxes, schools, flooding. Each could link to the department card and the records that bear on it.
2. **Flooding needs its own look.** *Started October 30:* section 3a and the page's flood timeline. Next records, all in request P:
   - the study itself;
   - the Township's flood maps and stormwater management plan;
   - capital spending on drainage since 2021;
   - any stormwater review for the ON3 and Kingsland plans.
3. **The ON3 file.** The 2025 settlement, the PILOT terms and the vacated street belong in a case file like `case-777-bloomfield.md`. The records request is drafted (request P); the case file waits for its answer.
4. **Group the 19 findings** under the outline's areas. (*Done October 30:* the Kingsland sequence and the flood study are now areas in the outline.)
5. **Phone length** is still about 50,000 pixels. The glossary and the 19 findings are the next candidates for drop-downs.
6. **Before release (unchanged):**
   - a New Jersey lawyer's read;
   - ten business days of reply for each person named;
   - the right-of-reply letters;
   - the deed images;
   - an accessibility check.

## 6. New graphs

| Graph | Status | Data |
|---|---|---|
| What residents raise at Board meetings, with the two topics missing from the 2026 address in orange | **Built** (section "What residents raise") | `research/public-comment-topics.csv` |
| Resident topics by year (small multiples, one line per topic) | Next | `research/public-comment-by-year.csv`. It must show the 2024 minutes gap, or it will read as falling interest. |
| The flood study in time: award, promises, contract end, no final report | **Built** ("Flooding: a study promised, not posted") | Section 3a rows |
| Kingsland Street and ON3 timeline: settlement, zoning, street, tax exemption, the Mayor's address | Next | Section 3 rows; the same format as the flood timeline |
| Inglesino Taylor payments by year (2025 peak) | Next | Tactics fact TX21 |
| Minutes posted per year: Board against Planning Board | Next | `research/minutes-posting.csv` |
| Who introduced what, by commissioner | Next | `research/actions.csv`, `vendor-awards.csv` |
| Flooding: drainage spending by year against resident flooding comments | After the records in item 2 of section 5 | Capital budgets; this review's counts |
