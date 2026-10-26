# Family connections: what the records show and what they do not

> Update, Oct 25, 2026: `analysis/family-file-audit.md` checks the attached 18-family chart against the record (91 claims). It confirms the Tucci and Scarpelli ties documented here, adds no new documented relationship, and lists the claims that should not be repeated.

Prepared October 24, 2026. This is the second review of family ties. It was prompted by the point that in a small town people who share a last name are often related. That is a fair instinct, and this note treats it as a reason to look, not as evidence.

## Short answer

- **Documented ties (a record says so):** four of the five commissioners have a documented family connection to something in town government or town business. Each is set out below with its grade and the record behind it. Mayor Kelly has none that I found.
- **Same-name pairs (no record says so):** across the 233 people on the Township roster and the vendor-principal list, 14 last names are shared by two or more people. In 7 of those, two or more people hold roles the page may name. Three of the seven are ties a document records (Scarpelli, Tucci, and one probable spouse pair at grade C). Four are shared names and nothing more. They are listed in `research/family-leads.csv`, graded D, and are not stated as family anywhere.
- **What the public cannot see:** the State's yearly disclosure form counts only a spouse or dependent child who lives in the same household. A commissioner's adult son, brother or parent never appears on it. The Township's own nepotism policy lists many more relatives, but it sits in an Employee Handbook that is not among the files collected.

## Method

1. **Documented-kinship sweep.** For each commissioner I read the official biography for stated family, then searched the cached corpus (about 3,470 documents: Board agendas, resolutions, minutes, bill lists, Township pages, press and organization pages I fetched) for kinship words next to each surname (brother, sister, wife, husband, son, daughter, father, mother, "late husband", "married to", and in-law forms). Hits were read in context.
2. **Chain checks.** For each documented tie I looked for the relative's role in town business: employment and appointments (staff roster, `research/staff-roster.csv`), vendor ownership (`research/vendor-owners.csv`), bill-list payments (`research/vendor-ledger.csv`, `research/payments.csv`), campaign payments (`research/elec-expenses-nutley.csv`) and Board votes (`research/vote-log.csv`, `research/abstentions.csv`).
3. **Relatives' other names.** For the documented relatives I searched for the surnames they are known by (the Tucci siblings' married names Pucci and Soriano; the late Mrs. Evans's maiden name Perrotta) in the roster, vendor tables, payees, donor matches and Board documents. Nothing turned up as a role or a vendor. (Perrotta appears once, in the Deputy Mayor's October 21, 2025 remarks about the library.)
4. **Same-surname scan** (`python3 -I scripts/family_leads.py`). It lists surnames shared by different people among roles the naming policy allows to be named: elected officials, department heads, board members, appointed professionals, and vendors' named principals. Rank-and-file staff are counted, never named. It never labels a pair as related.
5. **Grades.** A is an official record; B is a company or press statement (an organization's own biography counts as B); C is my inference; D is a shared name only. A tie is graded by its weakest necessary link.

Every statement below that quotes a record is in `research/family-ties.csv` with its source URL and exact words, and each was checked against the cached copy of the document.

## Documented ties

### Commissioner Scarpelli (Public Works) and his son

| Fact | Grade | Record |
|---|---|---|
| The Commissioner's official bio lists three children, including Salvatore. | A | FT01a, Township bio page |
| The Nutley Music Boosters' biography of Salvatore Scarpelli says he "is the son of Commissioner Dr. Joseph Scarpelli and Suzanne Scarpelli." Together with FT01a the tie is B. | B | FT01b |
| Salvatore Scarpelli is the Township's Senior Computer Service Technician (Office of Information Technology). | A | FT01c |
| He is a Library trustee for 2025 to 2029. The Mayor appoints library trustees, so the appointing official is Mayor Kelly, not his father. | A | FT01g, FT01k |
| His own biography says he "serves as the Assistant Water Operator for the Township." The Department of Public Works, which his father directs, runs the water system. No Township document in the files collected names an Assistant Water Operator. | B | FT01d, FT01e, FT01f |
| Resolution 372-24 (December 17, 2024) lists him as Emergency Operations Center / Deputy Alert and Warning Coordinator for 2025 to 2027. The resolution shows his father as seconder. | A | FT01i |
| 14 reimbursement-sized payments ($42.40 to $963.49, $2,184.27 in all) went to a payee named Salvatore Scarpelli from April 2021 to July 2026, charged to Public Works, the Water Utility, Parks and Public Property and Public Safety. Same name only. | C | FT01j |
| The Commissioner's bio says his father was a Mayor with over 39 years on the Board and his grandfather a community activist. | A | FT01h |

**Not shown.** The Commissioner's only recorded abstention (May 17, 2022) was on his own election as Mayor. I found no abstention or recusal on anything that names his son. The minutes of December 17, 2024 are not among the files collected, so how the Commissioner voted on Resolution 372-24 is not shown. How the IT job and the water-operator role were filled is not in the files. **What would settle it:** the hiring and appointment records, any review under the Township nepotism policy, the Commissioner's Financial Disclosure Statement, and the December 17, 2024 roll call (records requests I.1 to I.5).

**Legal note, hedged.** The State Ethics Law bars an official from acting where "a member of his immediate family" has a direct or indirect financial or personal involvement that might impair objectivity, and defines immediate family as a spouse or dependent child living in the same household (RF32, RF33). Whether that reaches an adult son depends on facts I do not have (his household) and is a question for the Township Attorney or the ethics board. The Township's own policy covers a "child" without the household condition, for hiring, promotion and transfer (RF41, RF40). Two other rules are not limited to immediate family: the Ethics Law's bar on using an office "to secure unwarranted privileges or advantages for himself or others" (RF57), and the courts' conflict rule, which looks at "whether there is a potential for conflict" and covers a vote that financially benefits a "family member" (RF58, RF59).

### Commissioner Tucci (Parks and Public Property) and his brothers

| Fact | Grade | Record |
|---|---|---|
| September 16, 2025: "I have a brother who is part of an investment group who actually purchased that property" (777 Bloomfield Ave) and he "recused myself from every vote that had anything to do with any of that building." | A | FT02a, FT02b |
| Planning Board minutes (August 27, 2025) introduce Gerard Tucci as the owners' representative; he is one of four named owners of four of the six condominium units. The Township agreed to buy the property for $9.8 million and paid $9.03 million to 777 Nutley, LLC in 2025. | A | FT02c, O003; case file `case-777-bloomfield.md` |
| The minutes record the Commissioner seconding and voting Aye on three bill lists that carried $3.18 million of those payments (card P5). The Commissioner's recusal statement and the three recorded votes are both in the minutes; the reconciling possibilities are in the card. | A | V007, V009, V014 |
| Resolution 43-26 (March 2026), in the Commissioner's own agenda section, sold a surplus 2020 Can-Am vehicle to Gerard Tucci on a $200 bid. The notice does not say whether anyone else bid. | A | FT02d |
| A 2021 obituary for their father lists his children, including Tom, Mauro and Gerard. | B | O009 |
| Thomas Tucci Jr. chaired the Passaic Valley Sewerage Commission from 2015; its April 17, 2025 agenda still names him Chairman, and by April 16, 2026 the Chairman is someone else. The Observer (2015) calls him a brother of "Nutley Township Councilman Dr. Mauro Tucci" (it gives the wrong title). The Township paid the Commission $17.5 million in 26 payments from January 2021 to October 2026, more than any supplier on the page's list ($9.03 million to 777 Nutley, LLC); the Township's 2026 budget deck says the sewer rate is "not set by Nutley". | B | FT03a to FT03d |

**Why the Sewerage Commission is background, not a finding.** The Commission bills its member towns by formula. No Township vote chooses it as a supplier, and the tie is now historical. It is included because it is the largest payee on the list that is not a tax transfer, a benefits or pension fund, or debt.

**What would settle it.** The bid file for Resolution 43-26; the Clerk's tally sheets for the three bill lists; any ethics advice the Commissioner received; his Financial Disclosure Statement (records requests A.8, A.9, B and I.2, I.3).

### Deputy Mayor Evans (Revenue and Finance) and his late wife

The Commissioner's official bio says his late wife, Yolanda Perrotta Evans, was an attorney who served as counsel to the Zoning Board of Adjustment (A, FT04a). The bio gives no dates and does not say who appointed her. I found no relative of the Commissioner in a current Township role, vendor or deal. **What would settle it:** the Board of Adjustment attorney appointments for those years (request I.6).

### Commissioner Petracco (Public Safety) and the family business

The official bio says he is married with three sons and that he "consolidated both stores to what is now known as Petracco and Sons" (A, FT05a, FT05b). His campaign committee paid "PETRACCO & SONS DELI" $4,739 in four payments from 2024 to 2026 (A, ELEC filings; FT05c). The filings and the bio do not say who owns the business now. The Township's bill lists show no payment to a business with that name. **What would settle it:** his Financial Disclosure Statement (business interests over 10%) and the State business registry.

### Mayor Kelly (Public Affairs and Health)

No family tie to a Township role, vendor or deal was found. That is not proof there is none; the State form asks only about a spouse or dependent child. The Mayor appointed Commissioner Scarpelli's son to the Library Board (FT01k). The Mayor also holds the Library, Planning Board and other appointing powers recorded in `research/patterns.md`.

### Context: how the question has been answered in public

On April 5, 2022 a resident asked the then-Mayor whether appointing a Township vendor to the Zoning Board was nepotism. He answered that the man was a vendor through public bid, a lifelong resident, and "not related to anyone in my department"; asked whether he was related to anyone, he said "No, sir. Not to my knowledge." (A, CT01a, CT01b). The standard in that exchange is relation to people in the Mayor's department and what he knows. The Township's written policy is wider.

### Other ties in the files that are not family

Rank-and-file employees appear by title only. One Public Works employee carries the suffix "Jr." and received ten sick days from a Revenue and Finance employee carrying "Sr." (Resolution 245-25, September 16, 2025); no document states the relationship (C, FT07a). A Planning Board attorney's spouse (by an organization's bio, first name only) sits on the Shade Tree Advisory Committee (C, FT06a, FT06b); no Township decision is known to touch either.

## Same-surname leads (D)

`research/family-leads.csv` lists surnames shared by people in roles that may be named. After removing the documented families, four remain, all graded D:

| Surname | Roles, from the Township directories and board rosters |
|---|---|
| Cafone | Fire Chief / Fire Official; the Qualified Purchasing Agent, whose firm is also a Township contractor; a Zoning Board member |
| Berry | Construction and Zoning Official; Tax Collector (both in Revenue and Finance) |
| Tangorra | An honorary Library trustee; a Planning Board vice-chairperson |
| Tolve | Zoning Board of Adjustment: the Vice-Chairman and a member |

Nothing in the records collected says any of these pairs are related. Cafone is the largest cluster (three people in three different roles), and one of them is also a contractor, so it is the lead I would look at first; it is still only a lead. The Township's own policy and the Financial Disclosure Statements are the records that would settle each; so would asking.

Five more surnames pair one person in a named role with one or more rank-and-file employees. Those are counted and not listed here.

## What I could not check

- **Obituary and family-record sites.** The one funeral-home obituary I tried returned a transient DNS error twice; the search tools I have decline to look up private individuals' relatives, and returned thin results.
- **The State business registry** is behind a verification wall, so the owners of several local firms (Gabriele Roofing, Dynamic Municipal Consulting, Thomas Greco Publishing, Delgen Press) are not established.
- **The Employee Handbook** and its nepotism policy are not among the files collected; I know its contents only through a 2024 resolution that quotes it.
- **The December 17, 2024 minutes** are not among the files collected.
- **The Census QuickFacts page** blocks automated access; the household numbers on the page come from the Township's own budget presentation instead.

## How to repeat or extend this

```
python3 -I scripts/family_leads.py          # rewrites research/family-leads.csv; prints the counts the page quotes
python3 -I scripts/check_quotes.py --work <cache dir> research/family-ties.csv   # every quotation against the cached source
python3 -I scripts/build_graph.py           # fails if a statement cites a missing record or claims a stronger grade than its sources
```

New ties go in `research/family-ties.csv` first (claim, grade, URL, exact words), then into `data/family.json`, which the page reads.
