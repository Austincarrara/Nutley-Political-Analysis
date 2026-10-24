# Where the Township's supplier money goes, who owns the businesses, and what is documented

Prepared October 23, 2026 and updated October 24, 2026 from the Township's bill lists (January 2021 to October 6, 2026), agenda items and resolutions, the Clerk's published contract notices (2021 to October 20, 2026), the 2026 budget, the 2024 audit, company web pages and press. Tables: `research/vendor-ledger.csv`, `vendor-summary.csv`, `vendor-awards.csv`, `procurement-summary.csv`, `award-notices.csv`, `notice-check.csv`, `vendor-owners.csv`, `owner-lookup-worklist.csv`. Grades: **A** official record, **B** company or press statement, **C** inference, **D** weak.

Bill lists show payments, not contracts, and say nothing about why a payee was paid. Payee names are the finance office's abbreviations. Everything below was built by script from those lists; the scripts are in `scripts/`.

## The size of the money

| Category (2021 to Oct 6, 2026) | Amount | Note |
|---|---:|---|
| Pass-through (school and county tax levies, pensions, health benefits, debt service, payroll accounts, utilities, tax-sale redemptions, other governments) | $641.6 million | Not payments to suppliers. Examples: school tax $355.3 million, county $106.0 million. |
| Suppliers and service providers | $78.1 million | 1,493 payees after merging name variants. This is the money the Board of Commissioners spends with businesses, including some payees whose purpose the lists do not state. |
| Individuals (reimbursements, stipends, refunds) | $2.8 million | 653 payees. Names are withheld in the ledger except where the same name is on the staff roster. |

Concentration among suppliers: 132 payees received $100,000 or more and account for 81% of the dollars. The ten largest are 37.9% of the total, led by **777 Nutley, LLC at $9.03 million (11.6%)**, which is the 2025 installment purchase described in `analysis/case-777-bloomfield.md`. Without that purchase, 2025 supplier spending was $14.1 million rather than $23.2 million. [vendor-ledger.csv]

## Which commissioner's department the money runs through

Each commissioner directs one department and signs for its purchases. Supplier dollars by department (grade A for the totals, C for the supplier/individual split):

| Department (commissioner) | Supplier dollars | Largest payees |
|---|---:|---|
| Parks & Public Property (Tucci) | $23.6 million | Advanced Mechanical $2.6M; Athletic Fields of America $1.2M; Ocean Computer Group $1.0M; Montillo Electric $0.9M; American Athletic Courts $0.8M; Keystone Sports Construction $0.8M |
| Revenue & Finance (Evans) | $18.7 million | 777 Nutley, LLC $9.0M; Inglesino $1.0M; Greymorr $0.7M; Effect Lake $0.6M; Nisivoccia $0.6M |
| Public Works (Scarpelli), plus Water Utility $1.7M | $15.4 million | F. Basso Jr. $1.6M; DLS Contracting $1.5M; D & L Paving $1.2M; Cifelli & Son $1.2M; Tilcon $0.9M; Pennoni $0.8M |
| Public Affairs & Health (Kelly) | $9.5 million | F. Basso Jr. $6.7M (garbage collection); Advanced Enterprises Recycling $0.7M; Nutley Family Service Bureau $0.3M |
| Public Safety (Petracco) | $9.3 million | Mobile Techtronics $0.5M; Philip M. Casciano (PMC) $0.4M; Koch 33 Ford $0.3M; NJ Emergency Vehicles $0.3M |

Greymorr, Effect Lake and about ten similar LLC and fund payees in Revenue & Finance have no matching award in any agenda item. Their pattern is consistent with property-tax refunds or tax-sale redemptions, but the bill lists do not say, so they are shown as "Revenue & Finance payee with no award; purpose not stated" in `vendor-summary.csv`.

## How new work was awarded

From 213 unique new-award agenda items (not extensions or change orders), reading the process language in each resolution's own text and, where the text is silent, the Clerk's published notice for that resolution (17 items; grade C, because it is my reading of the wording): [procurement-summary.csv]

| Process the resolution or notice describes | Items | Stated amount |
|---|---:|---:|
| Competitive sealed bids | 31 (15%) | $7.6M |
| "Fair and open" RFP or bid | 25 (12%) | $12.8M |
| Competitive quotations (N.J.S.A. 40A:11-6.1) | 1 | $0.05M |
| Cooperative or state contract | 16 (8%) | $3.3M |
| No-bid professional services or other (pay-to-play certification) | 95 (45%) | $3.9M |
| Sole source / proprietary | 8 (4%) | $0.2M |
| Emergency | 3 (1%) | $0.6M |
| Public utility exemption | 4 (2%) | $0.07M |
| Shared or interlocal service agreement | 2 (1%) | not stated |
| Not stated in the item, the text or the notice | 28 (13%) | $0.7M |

By count, no-bid professional awards are the largest group. By stated dollars they are about 13% of $29.2 million, competitive bids, fair-and-open awards and quotations together are about 70%, and emergency awards about 2%. The 2024 audit adds a caution: "the system of records did not provide for an accumulation of payments for categories ... the results of such an accumulation could not reasonably be ascertained," although the auditors reviewed disbursements and noted no clear-cut violations. The ledger here is such an accumulation, built from outside. [key-statements S017]

## Cross-check against the Clerk's published notices

The Township Clerk posts a "Notice of Contract Awarded" (and extension and change-order notices) on the year pages of nutleynj.org. I downloaded 139 of them (2021 to the October 20, 2026 meeting) and parsed 227 entries: 149 awards, 37 change orders, 18 extensions, 12 municipal or shared-services agreements and 11 others (`research/award-notices.csv`, `scripts/award_notices.py`). Each gives the resolution number, award date, the awardee's name and business address, term, nature, amount and, in the Township's words, how the contract was awarded.

I compared the 162 entries that state an award process with the label I had assigned from the agenda and resolution text (`research/notice-check.csv`, `scripts/notice_check.py`):

- **107 agree**, 4 differ only in wording (for example a shared-services agreement the notice files under professional services) and 35 are items where my label was silent or generic and the notice supplies the process. Where both state a process, 107 of 113 agree (95%).
- **My first pass was wrong on seven items** and I corrected the rules behind them: "emergency medical services" had been read as an emergency contract, the "State of New Jersey Uniform Shared Services" act as a state contract, and "exempt from public bidding" as bid language. The corrected rules also changed some labels outside the notice set (emergency items in `vendor-awards.csv` fell from 16 to 5, and cooperative or state from 56 to 40).
- **Two Clerk's notices contradict the resolutions they report**: for Resolution 111-21 (ambulance billing, Revenue Guard) the resolution says "a non-fair and open contract" on a proposal and the notice says "AWARD OF A FAIR AND OPEN CONTRACT ... Sealed Bids were duly received on April 7, 2021"; for Resolution 182-21 (disaster-recovery consultant, Millennium Strategies) the resolution says "non-fair and non-open" and the notice is headed "FAIR AND OPEN" [S033–S036]. A third notice misstates its own contract: the notice for Resolution 117-26 reports "Medical Director services" at $6,000 for Hawkins, Delafield & Wood, but the resolution awards that firm bond counsel at up to $17,500 [S041, S042]. These are errors in the public record, not evidence of anything else; the pay-to-play and bidding rules turn on which process was actually used, which the contract file would show.
- **13 notice entries are for resolutions outside my award table**: six from the October 20, 2026 meeting, which is after the last meeting files I hold (October 6), and seven older ones my agenda filter or payee matching did not capture. The October 20 notice records, among others, a one-year renewal of outside counsel to Bruno and Ferraro in a case against the Township (Res. 285-26, not to exceed $15,000, S037), a renewal of the Thomas Greco Publishing retainer (below), and awards for the Qualified Purchasing Agent and Township Forester functions (below). The same notices show four successive short towing extensions in 2026 for each of the two towing firms (to April 30, July 31, September 15 and December 31) before a new 2027 towing award (Res. 283-26).

The notices also give the awardee's legal name and street address, which is what the state business registry and the county deed records need: 30 of the 60 largest contracted suppliers now have a legal name and address from a notice (33 with an address from either a notice or an award title) in `research/owner-lookup-worklist.csv`. Individuals' street addresses are not reproduced.

## Owners and principals the public record establishes

Established means named in a Township record or a company's own page. For most small contractors the public sources I could reach name no one (see below).

| Business | Who is named | Source and grade |
|---|---|---|
| 777 Nutley, LLC and 413 Nutley, LLC (sellers; $9.03M paid) | Gerard Tucci (owners' representative); with Robert Grogan, John Canella and Charles Gambino named as owners of four of six condominium units; the Oakley restaurant owns the other two | Planning Board minutes, Aug 27, 2025 (A) [O001–O007] |
| Same sellers | Commissioner Mauro G. Tucci says "a brother ... is one of the investors" | Board minutes, Sept 16, 2025 (A); press lists Gerard as his brother (B) [O008–O009] |
| Diamond Spring Real Estate Investment (116 Harrison St, the former Diamond Springs pool club) | The Zazzali family, "the original owners of the pool club," and "another investor ... whose last name is Grogan (phonetic) who has bought into the LLC," per Commissioner Evans on Aug 16, 2022; Planning Board minutes of Feb 7, 2024 list "Robert Grogan, Applicant"; the filed site plan names "Diamond Spring Real Estate Investment, LLC., PO Box 295, Florham Park" as owner and applicant | Board and Planning Board minutes, site plan (A) [O031–O034, S030] |
| Same entity, buyer | Soho Park Realty Urban Renewal, LLC bought the redevelopment area "and all its interests therein" (the Township was notified Dec 5, 2024); Soho Park Residences is financed with Rock Solid Builders as borrower (President Vitali Feldman) | Ord. 3576 (A); JLL and Jersey Digs (B) [O018–O019, O035] |
| Nutley Town Center Redevelopers (Ciccolini site) | Subsidiary of JMF Properties; founder and principal Joseph M. Forgione | Township address (A); JMF page (B) [O013–O014] |
| PB Nutclif Master (ON3, former Roche campus) | Affiliate of Prism Capital Partners; "Eugene Diaz, owner of Nutcliff Masters" in 2021 minutes | Press (B); Planning Board minutes (A, name match C) [O015–O016] |
| ORO NJ, LLC and ORO Franklin, LLC (507 Franklin Ave) | Entities only; no individual named | Res. 203-26; Res. 348-25 (A) [O020–O021] |
| Pennoni Associates ($1.16M; Township engineering consultant) | 100% employee-owned (ESOP); Andrew Pennoni, PE, President and CEO; Dipti Raja, PE is the Township's Municipal Engineer | Company pages (B) [O012]; Township directory and board minutes (A) [O029] |
| Dassa Haines Architectural Group ($78K) | Founder and principal Joseph L. Haines, AIA, PP, Nutley (74 E. Passaic Avenue in the 2025 and 2026 notices) | Company page (B), notices (A) [O011] |
| Advanced Mechanical Corp ($2.70M; HVAC and plumbing) | A contractor directory lists David Scheidel, President, and Matt Scheidel, Dir of Estimating; "In business since 2005" | Third-party directory (D); not an ownership statement [O040] |
| Thomas Greco Publishing ($359K; 244 Chestnut Street, Nutley) | No individual named in the notices; the firm's name includes "Thomas Greco" | Clerk's notices (A) [O039] |
| Law and consulting firms | Attorney of record named in the agenda or notice: John P. Inglesino (Inglesino, Webster, Wyciskala & Taylor, now Inglesino Taylor, $1.75M); Angelo Cifelli Jr. and Frank Zinna (Piro, Zinna, Cifelli, Paris & Genitempo); Joseph McGlone (O'Toole Scrivo); Ramon E. Rivera (Antonelli Kantor Rivera); Paul Ricci (Ricci Planning); Deyanira Bartlett; Denise D. Cafone (Dynamic Municipal Consulting); John Linson (The Shade Tree Department) | Agenda items and notices (A); naming a responsible person is not an ownership statement [O022–O028, O037–O038] |

## Documented connections between vendors or owners and Township officials

1. **Seller group and a sitting commissioner's family** (A for the commissioner's statement, B for naming the brother): see the case file. This is the only documented family tie between a payee and an official that I found. Surname matches elsewhere (for example, Cifelli & Son General Construction and the attorney Angelo Cifelli Jr.; Gabriele Roofing & Siding and an individual payee with the same surname) are **not** treated as ties and no kinship is claimed.
2. **The same full name in two Township deals.** "Robert Grogan" is the applicant on the Diamond Spring redevelopment (Planning Board, Feb 7, 2024) and one of four named owners of condominiums at 777–789 Bloomfield Avenue (Planning Board, Aug 27, 2025). The Board granted the Diamond Spring entity a long-term tax exemption on Sept 3, 2024 (Ord. 3562, introduced by Commissioner Evans for the Board), and the Township paid the 777 sellers $9,030,000 in 2025. Same name only (grade C): no document says it is the same person. The Essex County deed records and the LLC filings would settle it [O036].
3. **Diamond Spring: exemption, then sale.** Ordinance 3562 recites that "the Entity has represented to the Township that the Project would not be feasible in its intended scope but for the provision of financial assistance" and that the exemption will "increase Township revenues over current levels"; Ordinance 3576 recites that on Dec 5, 2024 the Township "was notified that the Entity sold the Redevelopment Area and all its interests therein" to Soho Park Realty Urban Renewal, LLC, and approves assigning the exemption to the buyer [S031, S032]. The PILOT terms are not in the posted files and the sale price is in the county deed record, so what the owners received is not shown.
4. **Contract professionals who also hold Township roles.** The Township's directory lists Dipti Raja, PE as Municipal Engineer, and the Zoning and Planning Board minutes show her appearing as Town Engineer and for Pennoni Associates, the firm paid $1.16 million; the same firm's report conditioned the Planning Board's approval of the 777–789 subdivision [O029]. The directory also lists John Linson as Township Forester and Denise Cafone, QPA as Qualified Purchasing Agent; the Clerk's notices show both functions are bought from the person's firm (The Shade Tree Department LLC, $139K paid; Dynamic Municipal Consulting, LLC, $1,500 a month on a non-fair-and-open award) [DR08, DR09]. ELEC lists Pennoni among the ten largest political contributors among New Jersey public contractors in 2023 ($254,625; recipients not stated, so no Nutley link is shown) [S026]. Barry Kozyra is Planning Board attorney. Jonathan Bruno is Township Attorney; the salary ordinances set the Township Attorney's range ($55,000 to $125,000 for 2025), and his firm, Bruno and Ferraro, is the outside litigation counsel in a case against the Township ($15,000 a year; $13,884 in the bill lists), which the firm's own web page ties to him as a partner (C) [S037].
5. **The same professional under two firms, or the same firm under two public bodies.** Francis R. Reiner presented the Township's Diamond Spring redevelopment study in 2021 "from DMR Architects" and presents in 2026 for FAR Planning; the Township paid DMR $194,507 (2021–2025) and FAR Planning $72,201 (2025–2026) for redevelopment planning [O030]. Millennium Strategies, the Township's grant consultant since at least 2019 ($308,238), also holds a Board of Education grant-consulting contract [S027]. Inglesino Taylor is counsel to both the Township and the Board of Education [S023].
6. **A no-bid retainer funded by all five departments.** Since November 2021 the Township has retained Thomas Greco Publishing, a Nutley firm, for "government relations and support primarily related to the ongoing redevelopments of the Hoffman-LaRoche site," each year as a non-fair-and-open award, introduced "on behalf of the entire Board of Commissioners" in the minutes I read (2021, 2022, 2025). The monthly rate has risen from $5,000 to $7,000, each term is split equally across the five commissioners' departments ($16,800 each for 2025–26), the bill lists show $359,000 paid since 2022, and a 2026–27 renewal described as "Local public relations and proactive media support" is awarded at up to $87,000 [S038, S039, O039]. Each resolution I read recites a business entity disclosure certification of no reportable contributions. Nothing in the files says who owns the firm or what it delivers; the contract and its deliverables would.
7. **Contractor becomes officer.** Deyanira Bartlett was hired for specialized accounting services in March 2025 at $100 an hour, not to exceed $20,000 (paid $11,438), then appointed Chief Financial Officer effective February 2, 2026. She is the fourth person in that post since 2022 (Ditinyak, McNamara, Santana, Bartlett). [agenda items R-52-22, R-6-24, R-88-24, R-273-24, R-69-25, R-21-26]
8. **A same-name candidate, not established.** A "David Scheidel" sat on the Zoning Board of Adjustment from January 2021 to at least June 2024; a contractor directory lists a "David Scheidel" as President of Advanced Mechanical Corp, the Township's third-largest payee ($2.70M, every matched award sponsored by Commissioner Tucci). Nothing links the two people; the member's financial disclosure statement would settle it (grade D) [DR10, O040, O041].
9. **Local vendors.** Vendors whose award titles or Clerk's notices give a Nutley business address received at least $4.1 million (about 5% of supplier dollars): Cifelli & Son General Construction $1.61M, D & L Paving $1.22M, Gabriele Roofing & Siding $0.76M, Thomas Greco Publishing $0.36M, Dassa Haines $0.08M, Piro Zinna $0.05M, C. Walter Searle Insurance $0.05M. Local is not a finding; a campaign-contribution check would be most informative for these vendors.
10. **A same-name surplus bidder** ("Gerard Tucci," $200, 2020 Can-Am Defender, Res. 43-26) is a question for the bid tabulation, not a tie.

## What I could not establish, and why

- Owners of most contractors and suppliers (F. Basso Jr. Rubbish Removal, DLS Contracting, D & L Paving, Cifelli & Son, Athletic Fields of America, Ocean Computer Group, Montillo, Montana, Gabriele, Louis Gargiulo, Sanzari and others). The New Jersey Business Records Service and commercial business directories either block automated access, require payment, or return nothing for these companies, and web searches returned no ownership statements except the directory listing for Advanced Mechanical. I did not try to get around those restrictions.
- Campaign contributions by owners or their firms to the five commissioners or to the Essex County and municipal party committees. The Election Law Enforcement Commission site is blocked to this tool; `analysis/campaign-finance-request.md` lists the exports needed. No-bid resolutions recite that the business certified "that said corporation has not made any reportable contributions ... in the previous one year," but that is the vendor's certification, not a check.
- Profit. Nothing public shows a vendor's margin. For the 777 sellers the public figures are the appraisal-based $2.8 million for land and building, about $7 million for renovation, and the unknown purchase price the sellers paid; for Diamond Spring, the sale price to Soho Park Realty is not in the Township's files.
- The October 20, 2026 meeting's agenda, resolutions and bill list, which are not in the files I hold; only its Clerk's notice is.

## Fastest route to the owners

For contracts that required them, the Township should hold an ownership disclosure statement (N.J.S.A. 52:25-24.2, which requires corporations and partnerships bidding on public contracts to disclose owners of 10% or more; check whether it applies to each contract), a Business Entity Disclosure Certification, and a business registration certificate. They are not in the posted meeting files. `research/owner-lookup-worklist.csv` lists the top 60 contracted suppliers with the award items to cite and, for 33, an address from a Clerk's notice or award title, and `analysis/opra-requests.md` has ready-to-send request text. The New Jersey Business Records Service search (free) gives each entity's status and registered agent; the county Register of Deeds shows what each property sold for.
