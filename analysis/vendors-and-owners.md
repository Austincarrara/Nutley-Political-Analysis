# Where the Township's supplier money goes, who owns the businesses, and what is documented

Prepared October 23, 2026 from the Township's bill lists (January 2021 to October 6, 2026), agenda items and resolutions, the 2026 budget, the 2024 audit, company web pages and press. Tables: `research/vendor-ledger.csv`, `vendor-summary.csv`, `vendor-awards.csv`, `procurement-summary.csv`, `vendor-owners.csv`, `owner-lookup-worklist.csv`. Grades: **A** official record, **B** company or press statement, **C** inference, **D** weak.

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

From 213 unique new-award agenda items (not extensions or change orders), reading the process language in each resolution's own text (grade C, because it is my reading of the wording): [procurement-summary.csv]

| Process the resolution describes | Items | Stated amount |
|---|---:|---:|
| Competitive sealed bids | 33 (15%) | $7.7M |
| "Fair and open" RFP or bid | 20 (9%) | $12.6M |
| Cooperative or state contract | 17 (8%) | $3.3M |
| No-bid professional services or other (pay-to-play certification) | 92 (43%) | $3.9M |
| Sole source / proprietary | 7 (3%) | $0.2M |
| Emergency | 3 (1%) | $0.6M |
| Public utility exemption | 4 (2%) | $0.1M |
| Not stated in the item or its text, or a shared-service agreement | 37 (17%) | $0.9M |

By count, no-bid professional awards are the largest group. By stated dollars they are about 13% and the large construction and paving work went to bid. Emergency awards are 3 items, about 2% of stated dollars. The 2024 audit adds a caution: "the system of records did not provide for an accumulation of payments for categories ... the results of such an accumulation could not reasonably be ascertained," although the auditors reviewed disbursements and noted no clear-cut violations. The ledger here is such an accumulation, built from outside. [key-statements S017]

## Owners and principals the public record establishes

Established means named in a Township record or a company's own page. For small contractors the public sources I could reach name no one (see below).

| Business | Who is named | Source and grade |
|---|---|---|
| 777 Nutley, LLC and 413 Nutley, LLC (sellers; $9.03M paid) | Gerard Tucci (owners' representative); with Robert Grogan, John Canella and Charles Gambino named as owners of four of six condominium units; the Oakley restaurant owns the other two | Planning Board minutes, Aug 27, 2025 (A) [O001–O007] |
| Same sellers | Commissioner Mauro G. Tucci says "a brother ... is one of the investors" | Board minutes, Sept 16, 2025 (A); press lists Gerard as his brother (B) [O008–O009] |
| Nutley Town Center Redevelopers (Ciccolini site) | Subsidiary of JMF Properties; founder and principal Joseph M. Forgione | Township address (A); JMF page (B) [O013–O014] |
| PB Nutclif Master (ON3, former Roche campus) | Affiliate of Prism Capital Partners; "Eugene Diaz, owner of Nutcliff Masters" in 2021 minutes | Press (B); Planning Board minutes (A, name match C) [O015–O016] |
| Diamond Spring Real Estate Investment, Inc. (116 Harrison St) | Owner and original redeveloper; later assignment of the financial agreement to Soho Park Realty Urban Renewal, LLC; Soho Park Residences financed with Rock Solid Builders as borrower (President Vitali Feldman) | Board minutes and Ord. 3576 (A); JLL and Jersey Digs (B) [O017–O019] |
| ORO NJ, LLC and ORO Franklin, LLC (507 Franklin Ave) | Entities only; no individual named | Res. 203-26; Res. 348-25 (A) [O020–O021] |
| Pennoni Associates ($1.16M; Township engineering consultant) | 100% employee-owned (ESOP); Andrew Pennoni, PE, President and CEO; Dipti Raja, PE is the Township's Municipal Engineer | Company pages (B) [O012]; Township directory and board minutes (A) [O029] |
| Dassa Haines Architectural Group ($78K) | Founder and principal Joseph L. Haines, AIA, PP, Nutley | Company page (B) [O011] |
| Law and consulting firms | Attorney of record named in the agenda: John P. Inglesino (Inglesino, Webster, Wyciskala & Taylor, now Inglesino Taylor, $1.75M); Angelo Cifelli Jr. and Frank Zinna (Piro, Zinna, Cifelli, Paris & Genitempo); Joseph McGlone (O'Toole Scrivo); Ramon E. Rivera (Antonelli Kantor Rivera); Paul Ricci (Ricci Planning); Deyanira Bartlett | Agenda items (A); naming a responsible attorney is not an ownership statement [O022–O028] |

## Documented connections between vendors or owners and Township officials

1. **Seller group and a sitting commissioner's family** (A for the commissioner's statement, B for naming the brother): see the case file. This is the only documented family tie between a payee and an official that I found. Surname matches elsewhere (for example, Cifelli & Son General Construction and the attorney Angelo Cifelli Jr.; Gabriele Roofing & Siding and an individual payee with the same surname) are **not** treated as ties and no kinship is claimed.
2. **Contract professionals who also hold Township roles.** The Township's directory lists Dipti Raja, PE as Municipal Engineer, and the Zoning and Planning Board minutes show her appearing as Town Engineer and for Pennoni Associates, the firm paid $1.16 million; the same firm's report conditioned the Planning Board's approval of the 777–789 subdivision. [O029] ELEC lists Pennoni among the ten largest political contributors among New Jersey public contractors in 2023 ($254,625; recipients not stated, so no Nutley link is shown) [S026]. Barry Kozyra is Planning Board attorney. Jonathan Bruno is Township Attorney; Bruno and Ferraro appears in the bill lists for only $13,884, and salaries are not in the bill lists, so this says nothing about total compensation.
3. **The same professional under two firms, or the same firm under two public bodies.** Francis R. Reiner presented the Township's Diamond Spring redevelopment study in 2021 "from DMR Architects" and presents in 2026 for FAR Planning; the Township paid DMR $194,507 (2021–2025) and FAR Planning $72,201 (2025–2026) for redevelopment planning [O030]. Millennium Strategies, the Township's grant consultant since at least 2019 ($308,238), also holds a Board of Education grant-consulting contract [S027]. Inglesino Taylor is counsel to both the Township and the Board of Education [S023].
4. **Contractor becomes officer.** Deyanira Bartlett was hired for specialized accounting services in March 2025 at $100 an hour, not to exceed $20,000 (paid $11,438), then appointed Chief Financial Officer effective February 2, 2026. She is the fourth person in that post since 2022 (Ditinyak, McNamara, Santana, Bartlett). [agenda items R-52-22, R-6-24, R-88-24, R-273-24, R-69-25, R-21-26]
5. **Local vendors.** Vendors whose award titles give a Nutley business address received at least $3.7 million (about 5% of supplier dollars): Cifelli & Son General Construction $1.61M, D & L Paving $1.22M, Gabriele Roofing & Siding $0.76M, Piro Zinna $0.05M, C. Walter Searle Insurance $0.05M (Thomas Greco Publishing, $0.36M, is also at a Chestnut Street address). Local is not a finding; a campaign-contribution check would be most informative for these vendors.
6. **A same-name surplus bidder** ("Gerard Tucci," $200, 2020 Can-Am Defender, Res. 43-26) is a question for the bid tabulation, not a tie.

## What I could not establish, and why

- Owners of most contractors and suppliers (F. Basso Jr. Rubbish Removal, Advanced Mechanical, DLS Contracting, D & L Paving, Cifelli & Son, Athletic Fields of America, Ocean Computer Group, Montillo, Montana, Gabriele, Louis Gargiulo, Sanzari and others). The New Jersey Business Records Service and commercial business directories either block automated access, require payment, or return nothing for these companies, and web searches returned no ownership statements. I did not try to get around those restrictions.
- Campaign contributions by owners or their firms to the five commissioners or to the Essex County and municipal party committees. The Election Law Enforcement Commission site is blocked to this tool; `analysis/campaign-finance-request.md` lists the exports needed. No-bid resolutions recite that the business certified "that said corporation has not made any reportable contributions ... in the previous one year," but that is the vendor's certification, not a check.
- Profit. Nothing public shows a vendor's margin. For the 777 sellers the public figures are the appraisal-based $2.8 million for land and building, about $7 million for renovation, and the unknown purchase price the sellers paid.

## Fastest route to the owners

For contracts that required them, the Township should hold an ownership disclosure statement (N.J.S.A. 52:25-24.2, which requires corporations and partnerships bidding on public contracts to disclose owners of 10% or more; check whether it applies to each contract), a Business Entity Disclosure Certification, and a business registration certificate. They are not in the posted meeting files. `research/owner-lookup-worklist.csv` lists the top 60 contracted suppliers with the award items to cite, and `analysis/opra-requests.md` has ready-to-send request text. The New Jersey Business Records Service search (free) gives each entity's status and registered agent.
