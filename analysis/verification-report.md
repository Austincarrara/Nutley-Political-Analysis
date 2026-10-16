# Verification Report

How the claims in the source files were checked, and what did not hold up.

## 1. Source links

The spreadsheet's 1,100 citation cells point to **390 unique URLs**. Each was downloaded and its text extracted:

| Result | Count |
|---|---|
| ok | 282 |
| broken (HTTP 404) | 37 |
| scanned PDF (needs visual review) | 29 |
| broken (HTTP 403) | 23 |
| placeholder (no document content) | 7 |
| broken (HTTP 400) | 5 |
| broken (ConnectionError) | 3 |
| broken (HTTP 429) | 3 |
| broken (HTTP 401) | 1 |

35 of the dead links are on nutleynj.org. Several ELEC links return a 212-byte bot-protection page instead of a document.

## 2. Relationships kept in the dataset

**88 relationships** among **61 entities**, each tied to the document that supports it:

| Grade | Meaning | Count |
|---|---|---|
| A | confirmed in an official document | 79 |
| B | official record exists; specific point not confirmed | 2 |
| C | press report, or strongly implied by official records | 7 |

Claims that are contradicted or unsupported are **not** mapped. They are listed below.

## 3. Claims in the source files that did not hold up

| ID | Claim | Records | What the sources show | Status | Evidence |
|---|---|---|---|---|---|
| C01 | Thomas Tucci Jr. is Comm. Tucci's son | 309, 310, 316, 325, 358, 363, 381, 382, 414 | The Observer (2015) and Essex News Daily (2021) identify him as the commissioner's brother; spreadsheet #5 and #139 also say brother. | **contradicted** | [theobserver.com · nutleys-tucci-jr-to-chair-pvsc-board](https://www.theobserver.com/2015/11/24/nutleys-tucci-jr-to-chair-pvsc-board/) |
| C05 | Frank Tucci is Comm. Tucci's brother and ZBA Vice Chairman | 303, 345, 367, Word doc #6 | The official ZBA roster lists Daniel Tolve as Vice-Chairman and no Tucci; the 2021 article listing Thomas Tucci Sr.'s children does not include a Frank. | **contradicted** | [nutleynj.org · zoning-board-of-adjustment](https://www.nutleynj.org/zoning-board-of-adjustment) |
| C06 | The 777 Bloomfield sellers were 777 Partners LLC (Frank & Rossa Tucci) | 219, 303, 345, 367 | Ord. 3575 names 777 Nutley, LLC and 413 Nutley, LLC as owners and collective seller. | **contradicted** | [ecode360.com · 753129268.pdf](https://ecode360.com/NU0665/document/753129268.pdf) |
| C08 | Comm. Scarpelli employs his son in DPW water operations | 4, 26, Word doc #25 | The commissioner's official bio lists three children (Salvatore, Arielle and Gianna); the DPW employee the files name is not among them. | **contradicted** | [nutleynj.org · commissioner-dr-joseph-p-scarpelli](https://www.nutleynj.org/commissioner-dr-joseph-p-scarpelli) |
| C11 | ON3 PILOTs bring in $14.81M a year | 260, 269, 298, 310, 325, 339, 348, 356, 363, 365, 414, 533, 537, 550 | The official user-friendly budget (UFB-6) shows $2,962,017 in total 2025 PILOT billings ($2.91M from ON3-related projects); no cached source contains $14.8M and its citation is a dead link. | **contradicted** | [nutleynj.org · 2026-adopted-user-friendly-budget.pdf](https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-adopted-user-friendly-budget.pdf) |
| C12 | Nutley pays PVSC $2,681,500 a year | 252, 261, 310, 358, 384, 414, 532, 538 | 2026 budget: Passaic Valley Sewer Commission $5,064,992.90 (2025: $4,723,463.54). | **contradicted** | [nutleynj.org · 2026-Introduced-Municipal-Budget.pdf](https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-Introduced-Municipal-Budget.pdf) |
| C13 | Kathy Rempusheski and Mayor Kelly voted yes on the 777 approval | 31, 373, Word doc §13 | Minutes of the Aug 27, 2025 special meeting: both were excused; an alternate sat in for Ms. Rempusheski. | **contradicted** | [evogov.s3.us-west-2.amazonaws.com · 15857.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/minutes/15857.pdf) |
| C17 | 777-789 Bloomfield Ave is in Block 3100 | 326, 367, 533 | Ord. 3575 and PB-25-00008: Block 2304, Lots 17-18. | **contradicted** | [ecode360.com · 753129268.pdf](https://ecode360.com/NU0665/document/753129268.pdf) |
| C18 | The Diamond Spring site is Block 7100, Lot 1 | 541, Word doc §13.2 | PB-23-00005 and Ord. 3576: Block 7400, Lots 1 and 13. | **contradicted** | [evogov.s3.us-west-2.amazonaws.com · 16130.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/attachments/16130.pdf) |
| C19 | The $802k Gargiulo chambers contract was no-bid | 130, 214, 263, 361 | Contract notice: awarded fair-and-open under N.J.S.A. 19:44A-20.5. | **contradicted** | [nutleynj.org · 2025.12.31 Contract Awarded Gargiulo.pdf](https://www.nutleynj.org/media/Public%20Notices/2025/2025.12.31%20Contract%20Awarded%20Gargiulo.pdf) |
| C20 | George Librizzi is the current Tax Assessor | Word doc #21 | Tax Assessor directory lists Edmund B. Brown, CTA; spreadsheet #60 calls Librizzi the former assessor. | **contradicted** | [nutleynj.org · tax-assessors-office-contact-information](https://www.nutleynj.org/departments/revenueandfinance/tax-assessors-office-contact-information) |
| C21 | Thomas Tucci Jr. is Cedar Grove's Township Manager in 2026 ($236,267) | 363, 381, 382 | Cedar Grove council minutes of June 22, 2026 list 'Township Manager Zichelli'. He was manager in 2015 (Observer). | **contradicted** | [cedargrovenj.org · _06222026-140](https://cedargrovenj.org/AgendaCenter/ViewFile/Minutes/_06222026-140) |
| C07 | Res. 52-26 awarded Gerard Tucci a municipal contract | 327 | Res. 52-26 is Inglesino Taylor's Change Order No. 3; the only Gerard Tucci item is Res. 43-26 (surplus vehicle, $200). | **misread** | [nutleynj.org · Contracts Awarded and Extended - 3-3-26.](https://www.nutleynj.org/media/Public%20Notices/2026/Contracts%20and%20Change%20Orders%20Awarded/Contracts%20Awarded%20and%20Extended%20-%203-3-26.pdf) |
| C16 | The Township 'avoided a referendum' on the $9.8M purchase | 219, 348, 368 | The Township release refers to avoiding a proposed $70-80M middle-school referendum. | **misread** | [nutleynj.org · 23287](https://www.nutleynj.org/news/post/23287/) |
| C02 | Mayor Kelly is a PVSC Vice President ($155,000+) | 261, 316, 358 | No source supports it. His Township bio and Norris McLaughlin profile describe an attorney in private practice and Army National Guard officer. | **unsupported** | [nutleynj.org · Mayor-John-V-Kelly-III](https://www.nutleynj.org/Mayor-John-V-Kelly-III) |
| C03 | Mayor Kelly is an Alamo Insurance VP and abstains on its contract | Word doc #61 | Not in the spreadsheet; both cited resolution links return 404; official bio and law-firm profile describe other employment. | **unsupported** | [norrismclaughlin.com · john-v-kelly-iii](https://norrismclaughlin.com/Attorneys/john-v-kelly-iii/) |
| C04 | Comm. Tucci earned $159,076 as PVSC SVP (now $97,355 pension) | 261, 358 | No cited source contains these figures; his official bio lists other career posts and no PVSC role. | **unsupported** | [nutleynj.org · commissioner-mauro-g-tucci](https://www.nutleynj.org/commissioner-mauro-g-tucci) |
| C09 | Comm. Scarpelli holds a $75,551 Essex County DPW job | 318, 358 | The cited sources do not show it; his bio lists other county roles (former freeholder; mental health advisory board). | **unsupported** | [nutleynj.org · commissioner-dr-joseph-p-scarpelli](https://www.nutleynj.org/commissioner-dr-joseph-p-scarpelli) |
| C10 | Comm. Evans is Belleville BOE Business Administrator ($191,920) | 260, 358, 385, 532, 538 | His official bio: full-time commissioner, retired senior partner at PricewaterhouseCoopers. No source supports the Belleville post. | **unsupported** | [nutleynj.org · commissioner-thomas-j-evans](https://www.nutleynj.org/commissioner-thomas-j-evans) |
| C14 | A salaried Township purchasing agent holds a Class IV Planning Board seat 'unlawfully' | 31, 349 | The Planning Board roster confirms the Class IV alternate seat, but the Purchasing Department directory does not list her; her Township employment is unconfirmed, so no violation can be shown. | **unsupported** | [nutleynj.org · revenue-and-finance-contact-information](https://www.nutleynj.org/revenue-and-finance-contact-information) |
| C22 | The ON3 settlement is a data center + 266-room hotel + 1,074 apartments | Word doc §13,  387 | Township FAQ (Sept 25, 2026): settlement 'contemplates' a data center or other uses; no data center application has been filed. | **unsupported** | [nutleynj.org · 23273](https://www.nutleynj.org/news/post/23273/) |
| C23 | Fire Chief's son and DPW Superintendent's son work under them | 27, 28, 34, 35 | Neither son appears in any official directory; the only citation is the researcher's own Google Sheet. | **unsupported** | [nutleynj.org · fire-department-contact-information](https://www.nutleynj.org/departments/PublicSafety/fire-department-contact-information) |
| C24 | Family 'networks' that rest on shared surnames | 29, 30, 37, 40-51, 53-55, 442 | These records state no relationship; their sources are directories that show employment only. Not mapped. | **unsupported** |  |
| C25 | A Shade Tree Committee member is the Planning Board attorney's wife | 95, 473 | No cited source states the relationship. | **unsupported** | [nutleynj.org · shade-tree-committee](https://www.nutleynj.org/shade-tree-committee) |
| C15 | Comm. Tucci abstained on the $9.8M purchase | 140, 326, 345 | No vote record was located; Ord. 3575's text does not record votes. | **unverified** | [ecode360.com · 753129268.pdf](https://ecode360.com/NU0665/document/753129268.pdf) |
| C26 | Township Attorney Jonathan Bruno's own firm got the $15k litigation contract | 107, 277 | The contract to 'The Law Firm of Bruno and Ferraro' is confirmed; no source states that the Township Attorney is a member of that firm. | **unverified** | [nutleynj.org · 2025 Contracts Awarded Reso 277-25 279-2](https://www.nutleynj.org/media/Public%20Notices/2025/2025%20Contracts%20Awarded%20Reso%20277-25%20279-25%20280-25%20282-25%20283-25.pdf) |
| C27 | A Township building inspector with the same surname is tied to Gabriele Roofing | 46, 215, 347, 542 | The contract is confirmed; no source links the inspector to the company. | **unverified** | [nutleynj.org · code-enforcement-contact-information](https://www.nutleynj.org/code-enforcement-contact-information) |
| C28 | Ord. 3566 is a $9.8M bond ordinance | 345, 348, 367 | The cited Ord. 3566 link returns 404 and no cached source describes it; Ord. 3575 describes an installment purchase agreement. | **unverified** |  |
| C29 | Comm. Scarpelli registered Millennium Strategies as lobbyist (NJELEC Form L-2) | 313, Word doc §13.3 | The cited ELEC 'PDF' is a 212-byte placeholder; the file path suggests a 2009 scan. | **unverified** |  |
| C30 | The 777 approval was Aug 20, 2025 | 142, 373, 539 | The minutes are for the special meeting of Wednesday, Aug 27, 2025. | **corrected** | [evogov.s3.us-west-2.amazonaws.com · 15857.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/minutes/15857.pdf) |

## 4. Method

1. `scripts/fetch_sources.py` downloads every cited URL and extracts text (PDF and HTML).
2. `scripts/check_evidence.py` searches each relationship's cited documents for the terms that would confirm it and prints the passages, which were read before assigning a grade. A term match alone was never treated as proof.
3. Scanned PDFs (no text layer) were rendered and read visually where they mattered (the 777 Nutley LLC and Diamond Springs ownership disclosures).
4. Officials' own Township biographies were used for family ties and outside jobs, along with Planning Board rosters and minutes, contract notices, ordinances and budget forms.
5. Spreadsheet record numbers are used throughout; `data/id-crosswalk.csv` maps them to the Word document's numbers (#1-#25 and #51-#75 differ).
