# Campaign money: who gives to the five commissioners, where it goes, and how it lines up with no-bid awards

**What this adds.** The NJ Election Law Enforcement Commission (ELEC) publishes every committee's itemized receipts and spending on its e-file site, njelecefilesearch.com. The public search pages at elec.nj.gov sit behind a bot filter, but they are front ends over JSON endpoints that can be queried one request at a time, and I pulled them on October 24, 2026: 129 committees located in Nutley (candidate, school-board, joint-candidate and party committees, 2016 to 2028 cycles), their **993 itemized contributions** (March 14, 2013 to June 2, 2026, $493,990) and their **1,130 expenditures** ($689,417). Every one of the 993 contribution rows was re-fetched from the site's own per-record endpoint and matches on contributor, type, date, amount, recipient, city and employer (`research/elec-record-check.csv`).

**How to read it.** An ELEC record is a filing (grade A). The step from "a donor with this name" to "the Township's vendor" is a name or employer match (grade C), and I say so in each table. Nothing here says anyone broke a rule: the pay-to-play law turns on facts the public record does not hold (below), and the sections that line gifts up against awards are timelines, not findings. Individuals' street addresses are not in the tables.

## 1. The rule being tested

- Since P.L. 2023, c. 30 (pay-to-play provisions retroactive to January 1, 2023), a municipality "shall not enter into a contract having an anticipated value in excess of $17,500 ... with a business entity, except a contract that is awarded pursuant to a fair and open process, if, during the preceding one-year period, that business entity has made a contribution that is reportable by the recipient ... to any candidate committee of any person serving in an elective public office of that municipality when the contract is awarded." The entity also may not give such a gift during the contract's term, and the committee may not accept it [S043, S044].
- "Reportable" means over $200 for gifts after the June 2023 primary (over $300 before) [S046, S047].
- A gift by "any person or other business entity having an interest therein" (more than 10%) is the entity's gift, and so, for the disclosure duties, is a gift by its "principals, partners, officers, or directors" [S045, S066].
- The look-back runs from the award date, not from the day the vendor signs the certification [S065].
- Since the 2023 amendments a gift to a *party* committee no longer bars a no-bid award; a gift to a commissioner's *candidate* committee still does [S047]. So this analysis tests gifts to the five commissioners' committees. (Nutley's four party organizations are registered with ELEC but show no itemized contributions in the data.)
- Nutley's stricter local rule, Ord. 3403, was introduced by Commissioner Evans on November 7, 2018 and repealed by Ord. 3539, introduced by Commissioner Evans on December 19, 2023 and adopted January 16, 2024, because State law ended local authority to keep one [S048 to S050].

What the public record cannot show: whether an award was in fact fair and open; the value the Township certified in advance; the vendor's owners and their shares; whether a gift was refunded; and the certifications themselves, which the Township holds. ELEC's published complaints and decisions list has no entry for any Nutley candidate or committee (a search by location, and by the commissioners' last names), but the page cannot be searched by firm name, so a firm's record there is not checked.

## 2. Who gives

Itemized receipts of the five sitting commissioners' committees, all cycles (`research/elec-donor-summary.csv`, `elec-contributions-nutley.csv`):

| Committee | Itemized | Individuals | Business entities | PACs, unions, party and other candidates' funds | Type not stated | The candidate's own money | Lump sums of small gifts (no names) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Petracco (Public Safety) | $137,680 (380 gifts) | $68,730 (258 donors) | $28,250 (38 donors) | $36,600, of which ATU $32,800 | $4,100 | none | none |
| Tucci (Parks and Public Property) | $136,930 (242 gifts) | $87,610 (124 donors) | $23,400 (21 donors) | $9,050, of which Caputo funds $7,500 | $525 | none | $16,345 |
| Evans (Revenue and Finance) | $82,500 (52 gifts) | $15,825 (19 donors) | $10,975 (12 donors) | $1,400 | none | $21,000 (loans) | $33,300 |
| Kelly (Public Affairs and Health, Mayor) | $53,303 (126 gifts) | $24,715 (55 donors) | $9,175 (16 donors) | $2,464 | $750 | $15,212 (in-kind) | $987 |
| Scarpelli (Public Works) | $30,090 (94 gifts) | $29,290 (73 donors) | none | $800 | none | none | none |
| **Five committees** | **$440,503 (894 gifts)** | | | | | | |

Setting aside the candidates' own money and the lump sums ($353,659), individuals gave 64%, business entities 20% ($71,800 from 88 donors), PACs 10% (nearly all of it one donor), other candidates' funds 2%, unions 1%, party committees 0.4%.

- **One donor stands out.** The ATU Special Holding Account (Silver Spring, Maryland, a trade-association PAC) gave Petracco's committee $1,000 on Oct 19, 2023, $15,400 on April 4, 2024 and $16,400 on June 2, 2026: $32,800, about a quarter of that committee's itemized money and 7% of the five committees' total [F046 to F048]. A fund with the same union's name, ATU COPE, gave a 2020 challenger, Daniel Carnicella, $8,200. I found no Township contract or other tie to it.
- **Who the individuals are.** Median gift $200; 51 of 714 were $1,000 or more; 451 came from Nutley addresses ($115,365 of $226,170). Cash (currency) gifts: 208 rows, $22,505.
- **Township employees are among the donors.** 71 gifts ($16,280, 54 donors) list the Township of Nutley as the donor's employer: Tucci 30 ($7,150), Petracco 27 ($4,455), Scarpelli 11 ($4,225), Evans 2, Kelly 1. Five more list the schools and 20 another public employer. These are the donors' own statements; I have not tied them to individuals on the roster or to the departments they work in. Giving is lawful, and the filings do not say whether anyone was asked.
- **Unions and the labor lawyer share a recipient.** Nutley FMBA 44 ($1,600, Oct 19, 2023) and Nutley PBA Local 33 ($1,875, 2018 and 2019) gave to Petracco, who directs the police and fire departments, as did the firm that is the Township's labor counsel (section 4).
- **Fundraising dates.** The gifts bunch on a few days: Petracco Oct 19, 2023 (38 gifts, $14,220) and April 4, 2024 (51 gifts, $28,390); Tucci March 21, 2024 (38 gifts, $32,020). Of the 85 matched vendor gifts in section 3, 45 (26 of 37 since 2023) fall on days when the same committee received ten or more gifts. The filings do not say what the days were (my reading: fundraisers, grade C).
- **Lump sums hide donors.** 40% of Evans's itemized money ($33,300) arrives as six lump rows ("contributors giving less than $300", "check less than $200"), and 12% of Tucci's. Those donors cannot be identified from the filings.
- **Money from other politicians' funds.** Ralph Caputo's Assembly campaign funds gave Tucci $7,500 in eight gifts, 2013 to 2024; the Essex County Democratic Committee gave Evans $1,000 (2016); the Hudson County Republican Party gave Kelly $425.

## 3. Donors that are also Township suppliers

By name, 30 gifts ($23,875) came from 20 donor names that match 15 names the Township pays or awards (about three in ten business dollars); the Township paid those 15 about $2.06 million in the bill lists. Another 45 gifts ($21,150) came from 26 people who give one of 16 such firms as their employer (an employee is not necessarily an owner). Every row, with the matching rule and the Township's payments, is in `research/elec-vendor-contributions.csv`. The largest and clearest:

| Donor as filed | Gifts to the five (dates) | Township name matched | Township paid (bill lists) | Notes |
|---|---|---|---|---|
| Nutley Park ShopRite (five spellings) | $12,300 in 12 gifts, 2013 to 2025 (Petracco 5, Tucci 4, Kelly 2, Evans 1); $2,500 each to Tucci Feb 24, 2023 and Mar 21, 2024 | Nutley Park Shop-Rite Inc | $107,617, 283 small purchases | Retail purchases, not awards [F050, F051] |
| Antonelli Kantor Rivera | $300 Oct 19, 2023; $1,000 Apr 4, 2024 (Petracco) | Antonelli, Kantor and Rivera | $276,805 | Section 4A [F032, F033] |
| O'Toole Scrivo (its two named partners) | $1,000 each, June 4, 2024 (Tucci); earlier $2,000 (2016), $1,000 each (2020) | O'Toole Scrivo | $261,804 | Section 4B [F035, F036] |
| Iacullo, Martino & Reinitz (firm and two lawyers) | $200 Apr 4, 2024 (Petracco); $1,000 each June 5, 2024 (Tucci) | Iacullo, Martino & Reinitz | $47,302 | Section 4C [F037 to F039] |
| Dassa Haines Architectural Group and its principal | $250 each, Mar 21, 2024 (Tucci) | Dassa-Haines Architectural Group | $78,090 | Section 4D [F040, F041] |
| Thomas Greco (Thomas Greco Publishing as employer) | $500 each: Tucci Feb 2019 and Feb 2020, Petracco Nov 2019, Scarpelli Mar 2020 | Thomas Greco Publishing | $359,000 | All before the first retainer award, Res. 323-21, Nov 30, 2021 (630 to 977 days) [F042 to F045] |
| N. American Eagle Construction, LLC | $2,600 Feb 20, 2024 (Evans) | N. American Eagle Construction | $694 (once) | Largest single business gift from a Township payee [F052] |
| Viola Brothers Inc | $2,500 Mar 15, 2016 (Petracco) | Viola Brothers | $204,442 | No Board document names it [F053] |
| Gabriele Roofing & Siding Inc | $500 Feb 12, 2016 (Tucci) | Gabriele Roofing & Siding | $755,800 | Res. 58-26 emergency roof contract [F054] |
| Turn Out Uniforms, Inc | $200 Oct 2, 2025 (Petracco) | Turnout Uniforms; Turn Out Fire & Safety | $331,994; $317,575 | At, not over, the $200 threshold |
| C. Walter Searle Insurance Agency and three people who give it as employer | agency $900 (2016 to 2018); the three $4,450 (2013 to 2024) | C. Walter Searle Ins. Agency | $50,200 | The Township's risk-manager fees (Searle) are in `research/payments.csv` |
| Nutley Jr. Raider Booster Club | $750 each, Feb 24, 2023 and Mar 21, 2024 (Tucci) | Nutley Jr Raider Booster Club | $173,348, all Parks and Public Property | Purpose of the Township's payments not established |
| Reliance Graphics | $200 Apr 26, 2016 (Kelly) | Reliance Graphics | $28,250 (once, Aug 2024) | |
| Neglia Engineering Associates | $225 Feb 27, 2019 (Tucci) | Neglia Engineering Associates | $43,980 | |

**Not found.** No gift from Inglesino Taylor, Pennoni, Nisivoccia, Millennium Strategies, DMR Architects or FAR Planning, Ricci Planning, Viridian, the Banker Group, Scarinci Hollenbeck, Hawkins, Delafield & Wood or Phoenix Advisors, or from a person who gives one of them as employer, appears in any Nutley committee's itemized receipts. I searched names and employers; a spelling variant could be missed, and a firm's partners could give under another employer. Pennoni, Inglesino and Millennium do give elsewhere in New Jersey (`research/elec-name-matches.csv`).

Name-only matches (grade C, identity unverified): **Denise Cafone** gave Petracco $1,000 on March 28, 2024; the Clerk's notices name "Denise D. Cafone of Dynamic Municipal Consulting, LLC" (Fairfield) as the Township's Qualified Purchasing Agent contractor from September 16, 2025, and the donor's town is Fairfield, but the donor gives a different company as employer [F049]. **Thomas DiBiasi** (four gifts, $500 to Tucci and Petracco) is the attorney who appeared for the 777 Bloomfield applicants. **Gerard Tucci** (employer Newark Pools) gave Mauro Tucci's committee $535 in five small gifts (2013 to 2016); the Planning Board minutes name a Gerard Tucci as the 777 Bloomfield owners' representative, and Commissioner Tucci has said a brother is an investor in the property (vendor-owners O002, O008). Same-name match only.

## 4. Gifts and no-bid awards: the closest fits

**The base rate.** Since 2021 the award table has 201 non-fair-and-open, sole-source or professional-services actions (not counting change orders); 102 are over $17,500. I looked in the 12 months before each for a gift from a name-matched donor to any sitting commissioner's committee (`research/elec-award-windows.csv`). **Six awards over $17,500 have one** (and one smaller award); eleven of the 201 have a matched gift in the year before, the year after or inside the stated term. All eleven are in the five cases below. The other 190 awards have none in the data.

### A. Antonelli, Kantor and Rivera (labor counsel, Public Safety; every resolution introduced by Petracco)

| Resolution | Term | Not to exceed | Gifts (Petracco's committee) |
|---|---|---:|---|
| 350-22 (Dec 6, 2022) | Dec 1, 2022 to Dec 31, 2023 | $75,000 | none in the prior year; **$300 on Oct 19, 2023 falls inside the term** |
| 305-23 (Dec 5, 2023) | Dec 1, 2023 to Dec 31, 2024 | $75,000 | **$300 on Oct 19, 2023, 47 days before**; $1,000 on Apr 4, 2024 inside the term |
| 294-24 (Oct 15, 2024) | Jan 1 to Dec 31, 2025 | $75,000 | **both gifts inside the prior year** (362 and 194 days before) |
| 322-25 (Nov 17, 2025) | Jan 1 to Dec 31, 2026 | $75,000 | none in the data |

Each resolution recites that the firm's certification "certifies that the firm has not made any reportable contributions to a political or candidate's committee in the Township of Nutley in the previous one year, and that the contract will prohibit the firm ... from making any reportable contributions through the term of the contract" [S051 to S054]; Commissioner Petracco read the 294-24 recital aloud [S055]. ELEC lists two gifts under the name "Antonelli Kantor Rivera", a business contributor in Livingston, to the committee of Commissioner Petracco, who sponsored the awards. The firm's whole record in the data is 177 gifts and $274,320 since 2019, of which Nutley is $1,300 (0.5%): it gives widely.

*What could reconcile the two records.* A different legal entity or a personal gift booked under the firm's name; a refund (none shows in ELEC); a certification signed before the gift (unlikely for 305-23, whose proposal is dated December 1, 2023, six weeks after the first gift, and no help for 294-24, because the look-back runs from the award date [S065]; 294-24 recites a proposal "dated December 1, 2024," after the vote, which looks like the 2023 date carried forward); or a certification that does not match the filing. *What would settle it:* the signed certification for each award with its date, the Township's determination of value, and ELEC's annual Business Entity report (Form BE) for the firm.

### B. O'Toole Scrivo (outside counsel; Evans sponsors each resolution)

| Resolution | Work | Term | Not to exceed | Relation to the June 4, 2024 gifts |
|---|---|---|---:|---|
| 296-23 (Nov 21, 2023) | employment-practices counsel | Nov 20, 2023 to Nov 19, 2024 | $25,000 | **inside the term** |
| 361-24 (Dec 3, 2024) | same, next year | Nov 20, 2024 to Nov 19, 2025 | $25,000 | 182 days before |
| 8-25 (Jan 7, 2025) | municipal tax counsel (Joseph McGlone) | 2025 | $42,000 | 217 days before |
| 9-25 (Jan 7, 2025) | counsel for the ON3 redevelopment area | Jan 7 to Dec 31, 2025 | $50,000 | 217 days before |

Kevin J. O'Toole and Thomas P. Scrivo each gave Tucci's committee $1,000 on June 4, 2024, three weeks after the May 14 election, recorded under Tucci's 2028 committee [F035, F036]. O'Toole also gave Tucci $2,000 in May 2016 (through the predecessor firm) and $1,000 in March 2020, as did Scrivo in 2020. Tucci's committee received nine gifts on June 4 and 5, 2024, seven of them from attorneys, including the Iacullo, Martino & Reinitz lawyers in case C. The firm's own 2017 announcement says Scrivo joined "the law firm headed by Republican state Sen. Kevin O'Toole" to form O'Toole Scrivo, LLC [S064, grade B]; their ownership shares, which decide whether their gifts count as the firm's, are not in the Township's records. The recitals say no "reportable disqualifying contributions" [S056 to S059]; two of them (361-24, 9-25) still cite "the Township's Local Unit Pay-To-Play Ordinance", one "adopted by referendum", eleven to twelve months after Ord. 3539 repealed it. Change orders followed: $25,000 more on the 296-23 work on August 20, 2024 (which doubled its ceiling), then $45,000 and up to $35,000 more on the ON3 work in August and September 2025, and two smaller ones in 2026; in November 2025 the Board made 2026 awards for tax, employment and ON3 counsel. The Township has paid the firm $261,804 since February 2024 [R-214-24 and R-193-25 are the two change orders to 296-23 and 9-25].

### C. Iacullo, Martino & Reinitz (municipal tax-appeals counsel for 2024)

Res. 323-23 (Dec 19, 2023, Evans) awards Steven J. Martino's firm up to $42,000 for 2024; the Tax Assessor certified that the value "will exceed $17,500" [S060]. The firm gave Petracco $200 on April 4, 2024 (ELEC spells it "Reintz"), and two lawyers who give the firm as employer, Anthony Iaccullo and Steven Martino, gave Tucci $1,000 each on **June 5, 2024, inside the term** [F037 to F039]. The same two had given Tucci $1,000 each in 2016 and $500 each in 2020. Tax counsel for 2025 went to O'Toole Scrivo (8-25), whose partners gave the day before. The Township paid the firm $47,302 (June 2022 to September 2024).

### D. Dassa-Haines Architectural Group (architect, Parks and Public Property; Tucci sponsors)

Res. 323-24 (Nov 7, 2024) awards the firm up to $38,000 for renovations to the municipal chambers and emergency building. The firm and its principal, Joseph Haines, each gave Tucci $250 on March 21, 2024, **231 days earlier** [F040, F041]. The recital is the standard one with a template slip: the contract "will prohibit Viridian Environmental Consultants" (another vendor) from contributing [S061]. Later awards to the firm (265-25, 54-26, 119-26, 245-26) are more than a year after the gifts. The Township has paid the firm $78,090 since September 2021.

### E. Bruno and Ferraro (outside litigation counsel; below the threshold)

The firm gave Petracco $300 on October 19, 2023, two days after Res. 259-23 (not to exceed $15,000) and 362 days before its renewal, Res. 300-24 (not to exceed $15,000) [F034, S062, S063]. Both are below the statute's $17,500 trigger, so the bar would not apply by its terms. Jonathan Bruno of this firm is the Township Attorney.

*Not in the tables because the gifts came first:* Thomas Greco's four $500 gifts precede the Greco retainer by 20 to 32 months, and no later gift from him appears in the data.

### Reading these together

Nothing here shows a gift bought an award: the dollars are small, the firms give widely, and the awards would plausibly be made anyway. What the records do show is narrower and checkable. In each of cases A to D the gift came from a firm, or from people who name it as their employer, to the committee of a sitting commissioner, within the year before or during the term of a no-bid award of more than $17,500 whose resolution says there was no such gift. If the Township's certifications and ELEC's filings are both accurate, the entities are not the same; if they are the same, the certifications and the filings disagree. The Township holds the documents that decide which.

## 5. Where the campaign money goes

The five committees reported **1,002 expenditures totalling $642,950** (Tucci $340,444; Petracco $114,650; Evans $74,842; Kelly $58,721; Scarpelli $54,293), including transfers between a candidate's own committees. By category (`research/elec-expense-summary.csv`):

| Committee | Printing, mail, postage | Media and ads | Fundraising events | Charitable gifts, sponsorships, tickets | Transfers, loan repayments, reimbursements to the candidate | Other (consulting, office, bank, no description) |
|---|---:|---:|---:|---:|---:|---:|
| Tucci ($340,444) | $105,166 | $66,681 | $63,484 | $26,135 | $60,255 | $18,723 |
| Petracco ($114,650) | $30,970 | $31,718 | $16,219 | $28,642 | none | $7,103 |
| Evans ($74,842) | $16,623 | $9,021 | $7,395 | $1,137 | $40,595 | $70 |
| Kelly ($58,721) | $16,549 | $11,828 | $3,156 | none | $15,192 | $11,996 |
| Scarpelli ($54,293) | $27,754 | $5,508 | $14,375 | $4,006 | none | $2,651 |

- **One printer serves nearly every campaign and the Township.** Delgen Press was paid $69,578 by the five committees (Petracco $25,967, Kelly $15,582, Evans $14,030, Scarpelli $13,817, Tucci $181), $62,997 of it in 2024, and $103,452 by the Township (180 lines, 2021 to August 2026, $12,557 to $23,478 a year, mostly Water Utility, Revenue and Finance, and Public Works). No agenda, resolution, ordinance or minutes in the 981 Board documents I can search name it, and neither do the Clerk's notices; it appears only in bill lists. Its owner is not established (the State business registry is the next step). The same printer for every campaign and the Township is common in a small town; it is also exactly the kind of overlap a quotes file would show.
- **Vendors paid by a campaign and then by the Township.** Sign Explosion: Petracco's committee paid $10,045 between April 7 and May 9, 2024; the Township's first payment to it was April 2, 2024 and it has since received $18,022 (Parks and Public Property $10,744, Public Safety $7,215). The New Fun Services: Tucci's committee paid $3,950 on May 15, 2024 (fundraising entertainment); the Township's first payment was September 17, 2024 and it has received $33,065 since (Parks and Public Property $22,855, Public Safety $10,210). Cara Graphics, Tap Into, Hodges Party Rental, Ralph's Pizzeria and North Jersey Media are paid by both (`research/elec-expense-payees.csv`). These are facts about timing, not claims about cause.
- **Giving back to local groups.** 313 payments ($59,920) went to 129 payees, mostly Nutley civic groups, churches, school PTOs and parades; Petracco's committee made 116 of them ($28,642), Tucci's 165 ($26,135). The Nutley Family Service Bureau, which the Township paid $277,557, is among them ($2,135).
- **A payee with Commissioner Petracco's surname.** Petracco's committee paid Petracco & Sons Deli $4,739 in four payments (fundraising food, a senior luncheon, two catering donations). Commissioner Petracco's official biography says the Commissioner built the store "now known as Petracco and Sons" and that he has three sons (research/family-ties.csv FT05a, FT05b), so the business is tied to him by his own account; the filings do not say who owns it now. No rule is claimed to be involved.
- **Payments to the candidate.** Kelly's committee paid Kelly $15,192 in 14 payments, and the same filings list 14 in-kind gifts from him totalling $15,192 (a net zero); Evans's committee repaid a $7,500 loan; Tucci's moved $60,255 between his own committees.
- **A filing error.** One Petracco expenditure carries a check date of April 30, 2029, probably a typing error.

## 6. What I could not establish

- Owners and ownership shares of every firm above, and of Delgen Press; the Township's certifications and determinations of value; whether any gift was refunded.
- Whether donor names that match a vendor are the same legal entity (grade C throughout), and whether an employee's gift counts (only principals' and 10% holders' gifts are attributed to the firm).
- Who the lump-sum donors are; whether Township employees were asked to give.
- ELEC's annual Business Entity reports (Form BE), which list a contractor's gifts and public contracts; ELEC's main site is behind a bot filter and was not reachable.
- Gifts to party committees (not itemized in the data) and gifts to Essex County and legislative candidates, which the vendors' Business Entity Disclosure Certification should list but which do not bar a Nutley award. For the matched donors, the statewide search rows are in `research/elec-name-matches.csv` (for context: Antonelli $274,320 in 177 gifts, Neglia $490,630 in 242, Reliance Graphics $294,300 in 207; Nutley is a very small part of each).

## 7. What to ask for

The requests are in [opra-requests.md](opra-requests.md), items G and H: the Business Entity Disclosure Certifications, determinations of value and contract files for Res. 350-22, 305-23, 294-24, 322-25, 296-23, 361-24, 8-25, 9-25, 323-23 and 323-24, and any correspondence about political contributions with those firms; ELEC's Form BE filings for the same firms (2023 to 2025); the quotes or purchase records for Delgen Press, Sign Explosion and The New Fun Services; and the agreement behind the Township's payments to the Nutley Jr. Raider Booster Club.

## 8. What the money does (added November 12, 2026)

Read together, sections 2 to 5 support a narrower claim than "donors buy contracts", and a sharper one.

- **The gifts are small; the awards are not.** The four firms whose people gave around their no-bid awards gave $200 to $1,000 at a time; their contracts run $25,000 to $75,000 a year and most renew every December (section 4; F032 to F041). By name, 15 Township-paid names gave $23,875 in 30 gifts across thirteen years, while the Township paid them about $2.06 million (section 3; AR44). Nobody in these filings bought a contract with a check. What a check buys is a place in the circle: the firm stays known, the award stays non-fair-and-open, and the resolution carries a signed promise that the law's line was not crossed.
- **The Board chooses the route.** Every one of these awards could have been fair and open. The law allows the no-bid route; it does not require it. The choice is the Board's, each time, and on November 5, 2026 it made that choice at least five times in one evening (S086, S087, S084).
- **The campaigns and the Township shop at the same counter.** Delgen Press: $69,578 from the five committees, $103,452 from the Township, named in no Board document (AR45). Two spring-2024 campaign vendors were Township vendors by the fall (AR46).
- **The campaigns give back.** $59,920 to 129 local groups, churches, parent groups and parades (AR46). Township employees gave 71 gifts to the commissioners who run their departments, and the police and fire unions gave to the commissioner who directs them (AR47). This is lawful; it is also how a small town's loyalties are kept.
- **The big money is the Board's own.** $9.8 million to a group that includes a commissioner's brother (F001, FT02a); $2.56 million a year in tax-deal payments from the ON3 campus under agreements the Board signs (BF77, F019, F020); $359,000 to a publisher, without bidding, for "proactive media support" and the Township's podcast (OC29, OC34, OC36); and $370,104 of 777 debt cost in 2026 that the lease the Board promised would cover it does not (BF72 to BF76). None of these beneficiaries is a notable campaign donor in the filings. Money shapes Nutley's politics less through what comes into the campaigns than through what the Board sends out without competition, and through who is positioned to receive it.

The page carries this as the money chapter's "How the money moves" box and judgment line (Version 45).

## Files

| File | What it holds |
|---|---|
| `research/elec-recipients.csv`, `elec-contributions-nutley.csv`, `elec-expenses-nutley.csv` | The pull: 129 committees, 993 contributions, 1,130 expenditures, with a recipient group, donor class and record link for each |
| `research/elec-record-check.csv` | Re-fetch of each contribution from the site's per-record endpoint: 993 of 993 match |
| `research/elec-donor-summary.csv`, `elec-top-donors.csv`, `elec-expense-summary.csv`, `elec-expense-payees.csv` | Who gives and where it goes, summarized |
| `research/elec-vendor-contributions.csv` | 86 rows (85 gifts) whose donor name, employer or named person matches a Township payee, awardee or principal, each with the rule used and the Township's payments around it; `record_text` is checked against the ELEC record |
| `research/elec-award-windows.csv` | Each of the 201 no-bid-family awards with matched gifts in the year before, the year after and inside the term |
| `research/elec-name-matches.csv` | Statewide gifts by the matched donors (context) |
| `research/key-statements.csv` S043 to S066, `money-flows.csv` F032 to F054 | The statute, the State's guidance, the Township's recitals and the gift records, each with a checked quotation |
| `scripts/elec_pull.py`, `elec_crossmatch.py`, `elec_verify.py` | Pull, cross-match and verify; `elec_pull.py` caches every request and pauses between them |
