# Taxes, the levy cap and the cushion: what 19 years of Nutley budgets show

Prepared October 24, 2026. This note reads the Township's adopted budgets (2008 to 2026), the yearly audits (2009 to 2025) and the user-friendly budgets the State requires, and asks one question: how does the Board of Commissioners set the municipal property-tax levy, and what do the documents show about how close it runs to its limits? Everything below is from the Township's own documents unless marked. Grades: **A** is a Township record; **C** is my arithmetic or reading of A records and is labeled as such. No finding here says anyone broke a rule. Where a legal question arises it is stated as a question.

The tables are in `research/` (`budget-history.csv`, `audit-history.csv`, `tax-bill-history.csv`, `reserve-history.csv`, `pilot-history.csv`, `budget-facts.csv`, and for the amendments `budget-amendments.csv`, `introduced-vs-adopted.csv`, `introduced-cap-sheets.csv`); `python3 -I scripts/check_budget_history.py` and `check_quotes.py` check every figure against the cached source (see the end of this note). The Board of Education, the largest part of the bill, is in `analysis/board-of-education.md`.

## Short answer

1. **The levy was below the cap's maximum in 14 of the 17 years that have a posted cap sheet.** It matched the maximum in 2010 ($1 under), 2024 and 2025. From 2010 to 2022 the municipal levy plus the library tax grew 15.6% in twelve years, about 1.2% a year. (A; the growth rate is C.) That does not fit a picture of a Board taxing to the limit every year.
2. **In 2024 and 2025 it did reach the limit, using banked room.** The sheets apply $1,779,357 (2024) and $31,979 (2025) of cap room carried over from earlier years; without it the levy would have been above the limit's base figure by those amounts. The room had been left unused in 2019 to 2023. (A; the subtraction is C.)
3. **The "2% cap" is not a 2% limit.** Exclusions for health insurance, pensions, debt service and capital items sit on top. The 2026 sheet allows a levy 11.3% above 2025's; the Board adopted +7.2% and left $1.82 million of the allowance unused. (A; the percentage is C.)
4. **The sewer move left the levy rising.** Between $3.9 million and $5.7 million of sewer cost came off the levy in 2024 and 2025, depending on how it is counted (the Township's 9.3% share, its cost-change slides, or the cap sheets' base reductions), yet the levy rose 1.9%, 2.4% and 7.2% in 2024, 2025 and 2026. On the same scope as 2023 the 2026 levy is about 23% to 29% higher. Households also now pay a quarterly sewer charge. (A figures; the like-for-like comparison is C.)
5. **The reserve for unpaid taxes is set with a collection rate about two points below the actual rate** (96.5% against 98.8%), which adds roughly $2.5 to $3.3 million a year to the levy (C). The money not needed comes back as surplus: about $4.9 million is added each year and about $4.7 million is spent in the budget; the balance grew from $5.1 million (2009) to $8.9 million (2025). Both a reserve and the use of surplus are built into the State's budget form; the size of each is the Township's choice.
6. **The Township's own documents disagree in places that matter.** A $1,000,000 difference in the 2021 levy between the budget and its own cap-bank tables (the tables carry the levy of a draft amendment that the Commissioners rescinded, C); a 2023 levy in the 2024 user-friendly budget that is $1.1 million above the audit's and shows a 0.77% cut in a year the levy rose; an average municipal tax for 2022 in the 2023 user-friendly budget ($6,200.72) that is about half again what households paid (about $4,066, C). (A against A.)
7. **The levy announced in the spring is usually higher than the levy adopted.** In 7 of the 10 years that can be compared, the Commissioners amended the introduced budget and cut the levy by $0.30 million to $2.23 million; in 2021 the introduction announced +5.0% and the adopted levy was 0.5% below 2020's. In 2026 it was not cut. The amendments are published and list each changed line, but they do not give reasons. (A; the differences are C, F11.)
8. **Context that cuts the other way:** the Township's levy is about a third of the bill. Since 2009 the total levy is up 36%, the school levy 45%, municipal plus library about 33%. (A.)

## 1. What the cap is, in plain words

State law limits how much a municipality may raise by property tax for its own purposes. The sheet in each budget starts from last year's levy, adds a percentage (4% through 2010, 2% since 2011), then adds **exclusions**, **new construction** and **banked room**:

- **Exclusions.** Increases in health-insurance cost, pension payments, debt service and capital improvements do not count against the percentage. They are added on top.
- **New ratables.** New construction adds to the limit (prior-year tax rate times the new assessed value).
- **Cap bank.** Room left unused in a year can be used in either of the next three years.
- **Assumption of service.** If a function moves out of the budget (as sewer did), the base is lowered by its cost.

The sheet ends with two lines side by side: the **maximum allowable amount to be raised by taxation**, and the **amount to be raised** (the levy). The sheet's own note says the levy "must be equal or under for Introduction." The Township's sheets are on its Budget page; the 2025 and 2026 sheets are the clearest.

## 2. The levy against the maximum, 2008 to 2026

![Levy and printed maximum, 2014 to 2026](charts/levy-vs-cap.svg)

The chart starts in 2014 because the sheets before then treat the library differently: through 2010 the library's cost was inside the municipal levy; from 2011 it is a separate "minimum library tax"; the 2013 sheet carries it inside both the base and the levy. The vertical axis starts at $36 million. The table covers every year and is the chart's data. "Municipal levy" is the municipal-purposes levy as the audit reports it (2008 and 2026 from the budget); "Together" adds the library tax so that years can be compared; the maximum, bank amount and exclusions are printed on each year's sheet.

| Year | Municipal levy | Library tax | Together | Change | Maximum on the sheet | Levy minus maximum | Bank room applied | Net exclusions |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2008 | $33,216,201 | in the levy | $33,216,201 |  | $33,399,002 | -$182,801 |  | $929,264 |
| 2009 | $34,347,175 | in the levy | $34,347,175 | +3.4% | $35,284,710 | -$937,535 |  | $723,436 |
| 2010 | $36,868,383 | in the levy | $36,868,383 | +7.3% | $36,868,384 | -$1 |  | $1,190,341 |
| 2011 | $36,698,348 | $1,372,159 | $38,070,507 | +3.3% | no sheet posted | | | |
| 2012 | $36,682,199 | $1,322,256 | $38,004,455 | -0.2% | $38,569,387 | -$1,887,188* |  | $1,102,973 |
| 2013 | $37,356,357 | $1,275,541 | $38,631,898 | +1.7% | $39,353,511 | -$721,613* |  | $1,357,771 |
| 2014 | $37,139,531 | $1,240,067 | $38,379,597 | -0.7% | $37,202,771 | -$63,240 |  | $1,020,566 |
| 2015 | $36,909,843 | $1,211,194 | $38,121,037 | -0.7% | $38,289,248 | -$1,379,405 |  | $444,734 |
| 2016 | $37,687,739 | $1,191,611 | $38,879,350 | +2.0% | $38,286,297 | -$598,558 |  | $779,068 |
| 2017 | $38,708,375 | $1,216,486 | $39,924,861 | +2.7% | $39,354,495 | -$646,120 |  | $500,878 |
| 2018 | $39,813,388 | $1,238,942 | $41,052,330 | +2.8% | no sheet posted | | | |
| 2019 | $40,597,139 | $1,275,613 | $41,872,752 | +2.0% | $41,357,139 | -$760,000 | $154,022 | $253,843 |
| 2020 | $40,538,388 | $1,334,364 | $41,872,752 | 0.0% | $41,843,072 | -$1,304,684 |  | $309,804 |
| 2021 | $40,344,648 | $1,400,063 | $41,744,711 | -0.3% | $42,774,791 | -$2,430,143 | $906,302 | $354,997 |
| 2022 | $41,174,191 | $1,453,784 | $42,627,975 | +2.1% | $41,948,853 | -$774,662 | $384,356 | $312,342 |
| 2023 | $42,043,801 | $1,563,261 | $43,607,062 | +2.3% | $43,678,239 | -$1,634,438 |  | $1,661,301 |
| 2024 | $42,828,417 | $1,709,868 | $44,538,285 | +2.1% | $42,828,417 | $0 | $1,779,357 | $871,053 |
| 2025 | $43,876,408 | $1,851,813 | $45,728,221 | +2.7% | $43,876,408 | $0 | $31,979 | $3,084,500 |
| 2026 | $47,024,397 | $2,033,161 | $49,057,558 | +7.3% | $48,847,853 | -$1,823,456 |  | $3,993,665 |

\* The 2012 and 2013 sheets treat the library tax differently (the 2013 sheet carries it inside both the base and the levy), so those two margins are not comparable with the others. No budget is posted for 2011 or 2018; those levies come from the next year's sheet and the audits. The 2015 and 2019 maximums were read from the page images because the text layer is cut off or garbled, and the 2022 sheet is a scan.

### F1. Mostly under the maximum, at it in three years (A, with C arithmetic)

The smallest margin is $63,240 (2014, 0.2%); the largest printed margin is $2,430,143 (2021, of which $906,302 is bank room applied). The levy matched the maximum to within $1 in 2010 and exactly in 2024 and 2025. From 2008 to 2025 the municipal levy plus the library tax rose 38%, about 1.9% a year; from 2010 to 2022, 15.6%, about 1.2% a year (C). In 2020 the municipal levy fell by $58,751.01 and the library tax rose by $58,751.01, so the two together were $41,872,752.00 in both 2019 and 2020 (audit schedule A-7); the library tax follows a State formula, so the municipal levy was set to hold the sum flat to the dollar (C). Bank amounts also appear in years when the levy was under the maximum without them (2019, 2021, 2022: the sheets list $154,022, $906,302 and $384,356 as "applied" although the levy was $605,978, $1,523,841 and $390,306 below the pre-bank maximum). That does not change the levy; it changes the bank balances the later tables carry.

### F2. 2024 and 2025: the bank is spent (A; C for the subtraction)

The 2024 sheet's maximum is $42,828,417.20 and the levy is $42,828,417.20 ("OVER OR (UNDER) 2% LEVY CAP (0.00)", BF03). It includes "Levy CAP Bank Applied 1,779,356.64." Without the bank amount the maximum would have been $41,049,060.56, which is $994,741 *below* the 2023 levy. The 2025 sheet does the same with $31,978.81 (BF01, BF02). In other words, in 2024 the cap's own arithmetic, with sewer cost removed from the base, would have required the levy to fall about 2.4%; banked room allowed it to rise 1.9% (my arithmetic, C). The State's form provides for banked room; the record shows its use was chosen, and that it was the first time in the 17 sheets that the levy exceeded the pre-bank maximum.

The bank figure is a free entry on the sheet, not a measured need: the 2024 sheet applied $2,080,300 at introduction and $1,779,356.64 at adoption, and the 2022 sheet's bank rose by $157,661.86 at adoption while the levy fell by $617,000 (F11).

### F3. The limit that binds is not 2% (A)

![What the 2026 cap formula allows and what was adopted](charts/cap-formula-2026.svg)

The 2026 sheet: 2% on the prior levy is $877,528; exclusions are $3,993,666 (health-insurance cost increase $3,224,489; pension $293,536; debt service and capital leases $475,641); new construction adds $100,252. The printed maximum is $48,847,853 (BF06, BF07), 11.3% above the 2025 levy. The Board adopted $47,024,397 (+7.2%). The 2025 sheet's exclusions were $3,088,530, of which $1,862,161 is an "allowable capital improvements increase" (BF08); the Township's 2025 presentation shows a $1,774,028 "Partial Payment for Pre-K School" matched by an equal one-time "Reserve Adjustment" counted as revenue (BF18). In plain terms: when costs the statute treats as excluded rise (health insurance rose 17% in the 2026 user-friendly budget: $10.28 million to $12.02 million, BF70), the allowed levy rises with them, and the Board chooses how much of that allowance to use.

### F4. The sewer move (A for figures; C for the comparison)

- The Township's June 2024 letter: "beginning July 1, 2024, the cost of the sewer system will be removed from the tax bill and each property owner will receive in their water bill a separate charge for sewage usage" (BF20). The old system, the letter says, charged "a fixed percentage (9.3%) of their property's assessed value" (BF21; read literally that cannot be a share of assessed value, so I read it as about 9.3% of the municipal tax; the 2023 budget's Passaic Valley Sewer Commission line, $3,994,883, is 9.5% of that year's levy, BF29).
- 2024 presentation: operating costs rose $1,384,212 "after transfers to establish a new combined Sewer/Water Utility of $2,673,760"; half of 2024 sewer cost moved, the rest in 2025 (BF22, BF23). 2025 presentation: "Sewer related costs are no longer included in the property tax" (BF24); a further $2,202,589 of Passaic Valley cost moved (BF25), and the utility's sewer side carries $6,540,485 of revenue (BF26).
- The cap sheets lower the base, as the State's form provides when a function moves out of the budget: "Assumption of Service/Function (2,679,858.40)" in 2024 (BF04) and an unlabeled "Less:" line of $2,982,834.00 in 2025 (BF05; the sheet does not say what it is).
- Result (A): the levy was $42.04 million (2023), $42.83 million (2024), $43.88 million (2025) and $47.02 million (2026).
- Like-for-like (C). The sewer cost inside the 2023 levy is not stated, so here are three ways to take it out. (a) The Township's own 9.3% of the municipal levy, about $3.91 million: the 2026 levy is 23% above the rest. (b) The transfers on the Township's cost-change slides, $2,673,760 and $185,914 (2024) plus $2,202,589 and $181,461 (2025), $5.24 million in all: 28% above. (c) The reductions the two cap sheets made to the base, $2,679,858 and $2,982,834, $5.66 million: 29% above. In every version the levy for the same services has grown several times faster than 2% a year (7% to 9% a year). The Township's own explanations for the growth are in its presentations (health insurance, public-safety pay, a school-building payment, trash carts, a lost State aid program); this note does not test them.

**What it means for a household (C).** The Township's average-home figures (its user-friendly budgets): municipal tax $4,161 (2023), $4,245 (2024), $4,351 (2025), $4,674 (2026, estimate). The sewer share that left the tax bill, at about 9.3% of $4,161, was about $387. The new charge depends on use. From the 2025 rate sheet (one- to four-family homes), per quarterly bill, plus the $5.76 improvement charge (the rate sheets do not say how often it is billed; I assume each quarterly bill):

| Water use per quarter | Charge per quarter | Per year | Against the old share (about $387) |
|---:|---:|---:|---:|
| 1,500 cu. ft. | $83.00 + $5.76 = $88.76 | $355 | about $32 less |
| 2,000 cu. ft. | $109.50 + $5.76 = $115.26 | $461 | about $74 more |
| 3,000 cu. ft. | $162.50 + $5.76 = $168.26 | $673 | about $286 more |

I have no source for a typical household's use; pick the row nearest your own bill. The point is not that the sewer charge is unfair (the Township's argument, in its letter, is that charging by use means "those who generate more wastewater pay a more proportionate share"); it is that a resident comparing the tax bill alone sees a rise of $512 from 2023 to 2026 while the old sewer share ($387) is gone and a new fee has been added, so the like-for-like rise is about $900 before the fee.

### F5. The reserve for unpaid taxes (A inputs; C for the difference)

Every budget sets aside a reserve for taxes that will not be collected and includes it in the levy. The form says the collection rate used "must not exceed the applicable percentage" (BF32); it sets no lower limit. The budgets use an estimated rate of 95.8% to 96.6% (2008 to 2026), while the user-friendly budgets report the prior year's actual rate at 98.4% to 99.0% (BF30, BF31). At the actual rate the reserve in each year would have been about $2.5 million to $3.3 million smaller:

| Budget year | Rate used | Prior-year actual | Reserve set | Reserve at the actual rate (C) | Difference (C) |
|---:|---:|---:|---:|---:|---:|
| 2022 | 96.38% | 98.88% | $4,641,000 | $1,399,665 | $3,241,335 |
| 2023 | 96.51% | 98.41% | $4,483,820 | $2,004,979 | $2,478,841 |
| 2024 | 96.58% | 98.75% | $4,573,496 | $1,635,798 | $2,937,698 |
| 2025 | 96.54% | 98.97% | $4,664,966 | $1,354,797 | $3,310,170 |
| 2026 | 96.64% | 98.77% | $4,764,966 | $1,708,521 | $3,056,445 |

(`research/reserve-history.csv` has 2016 and 2017 as well; in every year it covers, 2016 to 2026, the difference is between $2.5 million and $3.3 million.) This is not an overcharge in the usual sense: as I read the audit statements, reserve money that is not needed returns to surplus at year end and is used the next year. It does raise the levy that year, it is part of the base the cap grows from, and it is a choice, not a requirement.

### F6. The surplus cycle (A; C for averages)

![Surplus added, used and balance](charts/surplus-cycle.svg)

From the audits: the Current Fund added between $3.85 million and $5.95 million to surplus each year from 2009 to 2025 (average $4.94 million) and the budget counted between $3.8 million and $5.5 million of it as revenue (average $4.73 million). The year-end balance was $5.11 million (2009), $6.26 million (2020) and $8.91 million (2025) (BF33). The 2025 audit says $5,250,000 was in the introduced 2026 budget; the adopted 2026 budget anticipates $5,500,000 (BF34), a $250,000 change between introduction and adoption. The amending resolution (134-26, May 19, 2026) shows it: surplus anticipated $5,250,000 to $5,500,000, in the same resolution that adds a new $500,000 general-fund payment to the water and sewer utility ("Local Government Rents - Water & Sewer Use") and trims health insurance, Social Security and unemployment lines by $244,480 (F11). It does not give a reason. Seeing surplus used as revenue is normal; the point for residents is that the "levy" they see already has about $5 million of last year's cushion subtracted from it, and the cushion is refilled from their taxes each year (the reserve in F5 is part of how).

### F7. Documents that disagree (A against A)

| Item | Document A says | Document B says | Why it matters |
|---|---|---|---|
| 2021 levy | $40,344,648.08 (2021 budget, 2021 audit, 2022 sheet's prior-year line, 2022 user-friendly budget) | $41,344,648 in the cap-bank tables of the 2022 and 2023 budgets; 414,344,648 in 2024's (BF09, BF10) | Exactly $1,000,000 apart; it cuts 2021's banked room from $1,639,974 to $639,974 (C). The figure matches to the cent the levy in Resolution 173-21 (July 20, 2021, $41,344,648.08), which the Commissioners rescinded on August 3 and replaced with 186-21 at $40,344,648.08 (F11); the tables appear to carry the draft's number (C). |
| 2021 "from" levy | $42,575,827.08 in the introduced budget; its total with the library tax, $43,975,890.00, is what the introduction deck announced | $42,425,827.08 in the "from" column of both amendment resolutions (173-21, 186-21), whose own "from" total is still $43,975,890.00 | $150,000 apart inside one resolution: a typing slip in the "from" column (C). |
| 2023 levy | $42,043,801.46 (2023 audit, 2024 budget presentation, BF12, BF13) | $43,162,332.94 in the 2024 user-friendly budget, with a "-0.77%" change (BF11) | The user-friendly budget is the document written for residents. |
| 2022 "average" bill | 2022 bill on the old average assessment ($321,936): about $4,066 for municipal tax (C) | $6,200.72 municipal and $18,970.39 total in the 2023 user-friendly budget (BF14) | The old rate was applied to the new, revalued average assessment, so the table shows a drop that did not happen. |
| 2023 bank used | 2024 table: $687,770 of 2023's bank used in 2024, $946,668 left (BF15) | 2025 table: $1,634,438 of 2023's bank available again (BF16) | The balance carried forward changes between tables. |
| 2021 tax rate | 3.843 (2022 user-friendly budget) | 3.712 and a school rate of 1.835 in the 2021 audit's table | The audit's table is misprinted; the school rate does not equal levy / valuation. |

None of these changes the levy actually raised, which the audits settle. They show that the user-friendly budgets and the bank tables cannot be relied on alone, and the Chief Financial Officer's worksheets would settle each (`analysis/opra-requests.md`, section K).

### F8. Who gets the rest of the bill, and PILOTs (A)

Of the 2025 levy of $134.5 million, 34.0% is municipal plus library, 51.1% school and 14.7% county. In 2009 the shares were 34.7%, 47.8% and 17.2%. Since 2009 the total levy is up 36%, school up 45% ($47.3 million to $68.8 million), municipal plus library up about 33%. The Commissioners set the municipal part; the library part follows a State formula (the 2024 presentation says so); the school levy is the Board of Education's request and the county's is the county's.

Five long-term tax-exemption agreements bill the Township $2,962,017 in 2025 against $4,465,884 "if billed in full" at the total tax rate (BF60), a figure that includes school and county shares the Township does not keep; PILOT revenue in the municipal budget is $2,162,000 (BF63). Billing was $841,160 in 2022, $2,637,102 in 2023 and $2,914,750 in 2024, as 100 and 200 Metro Boulevard moved onto their schedules (`research/pilot-history.csv`). Exempt property is 318 parcels worth $491 million, 9.87% of the taxable base (BF62). The agreements are covered in `analysis/areas-of-concern.md`.

### F9. A second limit also sits a hair away (A)

The separate cap on appropriations (2.5%, or 3.5% with a cost-of-living increase) shows $44,698.77 remaining of $54,033,848.63 in the 2025 sheet, and $550,127.20 at 3.5% (BF17). It is a different limit from the levy cap.

### F10. State aid (A)

Energy Receipts Tax was $2,128,201 in 2008 and is $5,310,204 in 2026 (BF41, BF42; the 2023 budget folds the former Consolidated Municipal Property Tax Relief Aid into it). The $547,358 drop the 2025 presentation cites was a "Municipal Relief Aid" line that the State eliminated (BF40). The Energy Receipts line has been $5.28 to $5.31 million in each budget since 2023.

### F11. The levy announced in the spring is usually higher than the levy adopted (A; C for the arithmetic)

![Municipal levy cut between introduction and adoption](charts/introduced-vs-adopted.svg)

Each year the Township introduces its budget, holds a hearing, and some weeks or months later adopts it. In between it passes a "Resolution to Amend Introduced Budget" that changes named lines and is itself published and heard. Reading the introduced budget, each amendment and the adopted budget for 2016 to 2026 (the 2018 introduced budget is a poor scan and was not compared; `research/introduced-vs-adopted.csv`, `research/budget-amendments.csv`):

| Year | Introduced | Adopted | Days | Levy introduced | Levy adopted | Change | Increase over prior year: introduced, then adopted |
|---:|---|---|---:|---:|---:|---:|---|
| 2016 | 4/19 | 5/17 | 28 | $37,687,739 | $37,687,739 | none | +2.1%, then +2.1% |
| 2017 | 3/21 | 9/11 | 174 | $39,184,375 | $38,708,375 | −$476,000 | +4.0%, then +2.7% |
| 2019 | 4/2 | 9/17 | 168 | $41,357,138 | $40,597,138 | −$760,000 | +3.9%, then +2.0% |
| 2020 | 5/5 | 9/17 | 135 | $40,538,388 | $40,538,388 | none | −0.1%, then −0.1% |
| 2021 | 4/6 | 8/17 | 133 | $42,575,827 | $40,344,648 | −$2,231,179 | +5.0%, then −0.5% |
| 2022 | 4/5 | 6/7 | 63 | $41,791,191 | $41,174,191 | −$617,000 | +3.6%, then +2.1% |
| 2023 | 4/4 | 6/20 | 77 | $43,377,892 | $42,043,801 | −$1,334,091 | +5.3%, then +2.1% |
| 2024 | 5/21 | 6/26 | 36 | $43,129,360 | $42,828,417 | −$300,943 | +2.6%, then +1.9% |
| 2025 | 4/1 | 6/17 | 77 | $44,176,408 | $43,876,408 | −$300,000 | +3.1%, then +2.5% |
| 2026 | 4/7 | 6/4 | 58 | $47,024,397 | $47,024,397 | none | +7.2%, then +7.2% |

Dates are the ones the Township's Budget page lists. The percentages are the municipal levy alone against the prior year's adopted levy (the library tax is separate).

What the record shows:

- **The levy was cut in 7 of 10 compared years** (2017, 2019, 2021 to 2025), by $0.30 million to $2.23 million, and not changed in 2016, 2020 and 2026. In 2021 the introduction deck announced "Amount to be Paid By Taxpayers $43,975,890 $41,872,752 $2,103,138 5.02%"; the adopted total, $41,744,711, is 0.31% below 2020's (C).
- **Two cuts equal a new school revenue line to the dollar.** Resolution 181-17 (2017) added a $476,000 "Reimbursement for School Crossing Guards" and cut the levy by $476,000; Resolution 156-25 (2025) added a $300,000 "Board of Education Contribution for Crossing Guards" and cut the levy by $300,000. In 2022 and 2023 the same $300,000 line was added in resolutions that also cut the levy by $617,000 and $1,334,091 (BE35; `analysis/board-of-education.md`).
- **What else moves.** The listed lines are State aid (2017's replacement revenue fell $2,000,000 and was restored $1,000,000 six days later; 2021's Transitional Aid fell $800,000 as Consolidated Municipal Property Tax Relief Aid rose $800,000), interest income, insurance premiums (2024: group insurance $272,609 lower, liability $242,808 lower), salaries, the reserve for uncollected taxes (2023: $250,000 lower), the Township Attorney's budget (2023: $100,000 lower, 2024: $36,000 lower), and the contribution to the sewer utility (2024: $750,000 to $513,000, matched by sewer rents up $237,000). The resolutions do not state reasons.
- **The cap sheet moves too.** The levy at introduction was within $1 of the maximum in 2022 and 2024 (and in 2019, by the resolution's own figures), $0.2 to $0.3 million under in 2021 and 2023, and $1.3 to $1.9 million under in 2020 and 2025:

| Year | Maximum at introduction | Levy at introduction | Margin | Bank applied | Maximum at adoption | Levy at adoption | Margin | Bank applied |
|---:|---:|---:|---|---:|---:|---:|---|---:|
| 2020 | $41,843,071.56 | $40,538,387.74 | $1,304,684 under | none | $41,843,071.56 | $40,538,387.74 | $1,304,684 under | none |
| 2021 | $42,774,791.08 | $42,575,827.08 | $198,964 under | $906,302.22 | $42,774,791.08 | $40,344,648.08 | $2,430,143 under | $906,302.22 |
| 2022 | $41,791,190.78 | $41,791,190.78 | at the maximum | $226,694.14 | $41,948,852.64 | $41,174,190.78 | $774,662 under | $384,356.00 |
| 2023 | $43,678,239.21 | $43,377,892.46 | $300,347 under | none | $43,678,239.21 | $42,043,801.46 | $1,634,438 under | none |
| 2024 | $43,129,360.56 | $43,129,360.20 | at the maximum | $2,080,300.00 | $42,828,417.20 | $42,828,417.20 | at the maximum | $1,779,356.64 |
| 2025 | $46,088,429.32 | $44,176,408.12 | $1,912,021 under | none | $43,876,408.12 | $43,876,408.12 | at the maximum | $31,978.81 |

  The 2025 sheet shows why the "at the limit" reading needs care: at introduction (April 1, 2025) the sheet deducted $782,834 from the base and the levy was $1,912,021 under the maximum; the adopted sheet deducts $2,982,834 ($2,200,000 more), which lowers the maximum by $2,212,021 and puts the (now $300,000 lower) levy at it with $31,978.81 of bank. Why the deduction grew is not stated in the files (OPRA K-10).
- **2021's rescinded draft.** Resolution 173-21 (July 20, 2021) set the levy at $41,344,648.08, with revenue of $57,742,790.79 against appropriations of $56,742,790.79, exactly $1,000,000 apart. On August 3 the Deputy Mayor told the meeting "we have a need to re-advertise the amendment" and rescinded it; 186-21 set $40,344,648.08, and both totals are $56,742,790.79. The later cap-bank tables carry the rescinded draft's levy (F7).
- **2026's amendment kept the levy and moved other lines.** Resolution 134-26 raised surplus anticipated by $250,000, removed a $7,500 school fiber-optics revenue line, added the $500,000 general-fund payment to the utility ("Local Government Rents - Water & Sewer Use"; the utility side shows the same $500,000 as revenue), and cut group insurance by $94,480, Social Security by $25,000 and unemployment by $125,000. In the utility budget, operating surplus anticipated went from $31,730.67 to $350,000, water rents from $4,415,000 to $4,283,877.06, and the two "special items" for rate increases ($397,146.39 and $305,836.14) were folded into regular lines (C: the new line is consistent with municipal buildings now being billed as customers under the usage-based sewer system; the resolution does not say).

What this means for residents: the figure announced at introduction has usually been a ceiling that came down, so comparing years on introduced numbers overstates the final bill in most years and comparing adopted numbers does not. It also means the introduction hearing happens on figures that are likely to change. What it does not show is why: the files do not say whether the introduced numbers are set cautiously, whether State aid and insurance quotes arrive late, or whether the Division of Local Government Services asks for changes. Nothing here is a breach: each resolution cites N.J.S.A. 40A:4-9, publishes the amendment and sets a hearing, which is the amendment process the Township says it is following.

## 3. Are these loopholes?

Each step has a basis in the statute or on the State's form: exclusions, the bank, the assumption-of-service adjustment, the reserve percentage ("must not exceed"), surplus as revenue. "Loophole" is a judgment. What the record supports is narrower and checkable:

- **Chosen, not required:** how much bank to use (2024, 2025), what collection rate to assume (about 96.5%), how much surplus to count as revenue ($5.0 to $5.5 million), how much of the allowed increase to adopt (2026: 7.2% of an 11.3% allowance), and how high to introduce the levy before amending it (7 of 10 years it came down).
- **Provided for by the formula:** the 2% base, the exclusions, the lowering of the base when sewer moved.
- **Pattern, not breach:** restraint from 2010 to 2022 (levy plus library about 1.2% a year, room banked), then the banked room spent in 2024 and 2025 as the sewer cost left, then a 7.2% rise in 2026 that the exclusions allow.
- **Not measured:** whether other New Jersey towns of Nutley's size do the same (benchmark task #28 needs a list of comparison towns). Running a levy to the limit is common practice; this note does not claim it is unusual.

## 4. Questions a resident can ask at the budget hearing

1. What is the line labeled "Less:" for $2,982,834.00 in the 2025 cap calculation, and which sewer costs does it remove?
2. How much cap bank does the Township believe it has now? The cap-bank tables still carry $41,344,648 for 2021, the levy of a draft amendment rescinded in 2021; the adopted levy was $40,344,648.
3. Why is the reserve for uncollected taxes calculated at 96.5% when 98.8% was collected? What would the levy be at the actual rate?
4. What is the policy for the size of the surplus, and why did the 2026 amendment raise the surplus applied by $250,000 while adding a $500,000 payment from the general fund to the water and sewer utility?
5. How was the sewer charge set (the rate study, the share of cost recovered from residential, commercial and exempt users), and what is the utility's projected surplus after 2025's $202,522?
6. Why does the 2024 user-friendly budget show the 2024 levy falling 0.77% when the budget and audit show it rising?
7. In seven of the last ten years the adopted levy was lower than the introduced one. What changed each time, and why was it not in the introduced budget? (For 2025, why did the deduction in the cap sheet's base grow by $2,200,000 between April 1 and June 17?)

Records requests that would settle the open points are in `analysis/opra-requests.md`, section K; the school district's questions are in section L.

## 5. What this note does not show

- It does not show that any figure is wrong in the adopted budgets or the audits; the checks below pass. It shows where the Township's resident-facing documents differ from them.
- It does not test the Township's explanations for the cost increases (health insurance, the school-building payment, trash carts), or the Board of Education's budget, which is the largest part of the bill (see `analysis/board-of-education.md`).
- It uses the Township's average-home figures; I have no source for typical water use or for the sewer share of the old tax (9.3% is the Township's own number, read as a share of the municipal tax).
- The amendment resolutions list changed lines but not reasons, so F11 describes what changed, not why. The 2018 introduced budget and the introduced budgets before 2016 were not compared.
- Maximums for 2011 and 2018 are not available; 2015 and 2019 were read from images; the 2022 budget is a scan read by OCR and checked against the page image.
- Legal conclusions belong to the Township Attorney and the Division of Local Government Services; a lawyer should read this before it is public.

## Method and how to repeat

- Cap-sheet values were read from the adopted budgets on the Township's Budget page; scanned pages (2015, 2019, 2022) were read from images and the figures checked against the printed components (adjusted levy + exclusions + new ratables + bank = maximum, to the cent). The levy raised is the audit's schedule A-7 ("Local Tax for Municipal Purposes Levied"); the fund balance is the audit's Current Fund statement (A-1). Per-home figures are from the user-friendly budgets.
- `python3 -I scripts/check_budget_history.py --work WORKDIR` confirms that each printed figure in the five history tables occurs in the cached text of its source, that the cap arithmetic and the fund-balance roll-forward hold, and that each year's levy equals the next sheet's prior-year amount. `python3 -I scripts/check_quotes.py --work WORKDIR research/budget-facts.csv` checks the quotations in the facts file.
- `python3 -I scripts/budget_charts.py` redraws the three charts from the tables. The checker also confirms that each amendment figure is in the resolution's cached text (page-image readings are listed as notes), that revenue and appropriation totals agree, that each amended levy equals the adopted levy, and that the dates are the ones on the Township's Budget page.
- Scanned documents were read with the OCR step in `scripts/ocr_scanned.py` (cache copies) and, for the user-friendly budgets, page-by-page with a layout-preserving read.

## Files

| File | What it holds |
|---|---|
| `research/budget-history.csv` | One row per year: cap-sheet lines, levy, surplus anticipated, reserve rate |
| `research/audit-history.csv` | Audit schedules: total levy by entity, collection rate, valuation, fund balance |
| `research/tax-bill-history.csv` | Average-home figures from the user-friendly budgets |
| `research/reserve-history.csv` | Reserve for uncollected taxes against the actual collection rate |
| `research/pilot-history.csv` | Long-term exemption agreements: billing against billed-in-full |
| `research/budget-facts.csv` | 42 quoted facts (BF01 to BF71) with sources |
| `research/budget-amendments.csv` | 92 changed lines in 10 amendment resolutions, 2017 to 2026, from and to |
| `research/introduced-vs-adopted.csv` | Introduced against adopted levy and dates, 2016 to 2026 |
| `research/introduced-cap-sheets.csv` | The cap sheet at introduction and at adoption, 2020 to 2025 |
| `analysis/charts/` | The three charts |
| `scripts/check_budget_history.py`, `scripts/budget_charts.py` | Checks and charts |
