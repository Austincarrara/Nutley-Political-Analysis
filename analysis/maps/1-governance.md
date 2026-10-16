# Layer 1: Governance, reporting lines & appointments

Who runs which department, who reports to whom, and who appoints the local boards. Department heads are listed inside their department's box.

**Reading the diagram:** an arrow means authority or money flowing one way (appoints, pays, awards, owns); a plain line means membership, service or a family tie. A **solid** line is grade A or B; a **dashed** line is grade C. "(pending)" marks grade B. Grades: **A** = confirmed in an official document; **B** = official record exists but this specific point is not confirmed; **C** = press report, or strongly implied by official records. Record numbers are the spreadsheet's (Source of Truth, 550-record edition).

```mermaid
---
config:
  layout: elk
---
graph TD
  subgraph T1["Tier 1 · Board of Commissioners & departments"]
    PAH["Public Affairs & Health<br/>Mayor John V. Kelly III<br/><small>Michele O'Reilly, Health Officer</small>"]
    BOC["Board of Commissioners<br/><small>Eleni Pettas, Municipal Clerk<br/>Jonathan J. Bruno, Township Attorney</small>"]
    RF["Revenue & Finance<br/>Deputy Mayor Thomas J. Evans<br/><small>David B. Berry Sr., Construction & Zoning Official<br/>Denise Cafone, Qualified Purchasing Agent<br/>Deyanira Bartlett, Chief Financial Officer<br/>Edmund B. Brown, Tax Assessor<br/>Rosemarie Berry, Tax Collector</small>"]
    PS["Public Safety<br/>Comm. Alphonse Petracco<br/><small>Paul Cafone, Fire Chief<br/>Thomas J. Strumolo Jr., Chief of Police</small>"]
    PW["Public Works<br/>Comm. Joseph P. Scarpelli<br/><small>Michael Luzzi, Superintendent of Public Works<br/>Salvatore Ferraro, Asst. Director of Public Works</small>"]
    PPP["Parks & Public Property<br/>Comm. Mauro G. Tucci<br/><small>Jason M. Kirk, Chief Technology Officer (pending)</small>"]
  end
  subgraph T2["Tier 2 · Local boards, agencies & professionals"]
    PB["Planning Board"]
    ZBA["Zoning Board of Adjustment"]
    LIB["Library Board of Trustees"]
    RLB["Rent Leveling Board"]
    STC["Shade Tree Advisory Committee"]
    ONE["One Nutley Committee"]
    BOE["Nutley Board of Education"]
    INGLESINO["Inglesino Taylor, LLC"]
    PENNONI["Pennoni Associates"]
  end
  BOC ---|"1 of 5 votes"| PAH
  BOC ---|"1 of 5 votes"| RF
  BOC ---|"1 of 5 votes"| PS
  BOC ---|"1 of 5 votes"| PW
  BOC ---|"1 of 5 votes"| PPP
  PAH -->|"appoints Class I designee, Class II & IV"| PB
  PAH ---|"sits (Class III)"| PB
  PW ---|"sits (Class III)"| PB
  BOC -->|"appoints"| ZBA
  PAH -->|"appoints trustees; ex officio"| LIB
  PAH -->|"appoints (per records) (pending)"| RLB
  PPP -->|"sole appointer (Ord. 3547)"| STC
  RF -->|"led One Nutley initiative"| ONE
  ONE ---|"shared-services agreement (2022)"| BOE
  BOC -->|"special development counsel ≤$95k (2026)"| INGLESINO
  BOC -->|"engineering consultant ≤$165k (2026)"| PENNONI
  T1 ~~~ T2
```

## Relationships in this layer

| ID | From | To | What | Grade | Evidence | Records |
|---|---|---|---|---|---|---|
| G01 | Mayor John V. Kelly III | Dept. of Public Affairs & Health | Mayor Kelly is Director of Public Affairs & Health. | A | [nutleynj.org · Mayor-John-V-Kelly-III](https://www.nutleynj.org/Mayor-John-V-Kelly-III) | 1 |
| G02 | Deputy Mayor Thomas J. Evans | Dept. of Revenue & Finance | Comm. Evans is Director of Revenue & Finance. | A | [nutleynj.org · commissioner-thomas-j-evans](https://www.nutleynj.org/commissioner-thomas-j-evans) | 2 |
| G03 | Comm. Alphonse Petracco | Dept. of Public Safety | Comm. Petracco is Director of Public Safety. | A | [nutleynj.org · commissioner-alphonse-petracco](https://www.nutleynj.org/commissioner-alphonse-petracco) | 3 |
| G04 | Comm. Joseph P. Scarpelli | Dept. of Public Works | Comm. Scarpelli is Director of Public Works. | A | [nutleynj.org · commissioner-dr-joseph-p-scarpelli](https://www.nutleynj.org/commissioner-dr-joseph-p-scarpelli) | 4 |
| G05 | Comm. Mauro G. Tucci | Dept. of Parks & Public Property | Comm. Tucci is Director of Parks & Public Property. | A | [nutleynj.org · commissioner-mauro-g-tucci](https://www.nutleynj.org/commissioner-mauro-g-tucci) | 5 |
| G06 | Mayor John V. Kelly III | Board of Commissioners | Elected member of the Board of Commissioners. | A | [nutleynj.org · Mayor-John-V-Kelly-III](https://www.nutleynj.org/Mayor-John-V-Kelly-III) | 1 |
| G07 | Deputy Mayor Thomas J. Evans | Board of Commissioners | Elected member of the Board of Commissioners. | A | [nutleynj.org · commissioner-thomas-j-evans](https://www.nutleynj.org/commissioner-thomas-j-evans) | 2 |
| G08 | Comm. Alphonse Petracco | Board of Commissioners | Elected member of the Board of Commissioners. | A | [nutleynj.org · commissioner-alphonse-petracco](https://www.nutleynj.org/commissioner-alphonse-petracco) | 3 |
| G09 | Comm. Joseph P. Scarpelli | Board of Commissioners | Elected member of the Board of Commissioners. | A | [nutleynj.org · commissioner-dr-joseph-p-scarpelli](https://www.nutleynj.org/commissioner-dr-joseph-p-scarpelli) | 4 |
| G10 | Comm. Mauro G. Tucci | Board of Commissioners | Elected member of the Board of Commissioners. | A | [nutleynj.org · commissioner-mauro-g-tucci](https://www.nutleynj.org/commissioner-mauro-g-tucci) | 5 |
| G11 | Eleni Pettas, Municipal Clerk | Board of Commissioners | Clerk to the Board; signs contract and ordinance notices. | A | [nutleynj.org · Contracts Awarded and Extended - 3-3-26.](https://www.nutleynj.org/media/Public%20Notices/2026/Contracts%20and%20Change%20Orders%20Awarded/Contracts%20Awarded%20and%20Extended%20-%203-3-26.pdf) | 58 |
| G12 | Jonathan J. Bruno, Township Attorney | Board of Commissioners | Listed as Township Attorney in the Legal Department. | A | [nutleynj.org · legal-department](https://www.nutleynj.org/legal-department) | 106 |
| G13 | Deyanira Bartlett, Chief Financial Officer | Dept. of Revenue & Finance | Chief Financial Officer (2026 budget, Sheet A). | A | [nutleynj.org · 2026-Introduced-Municipal-Budget.pdf](https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-Introduced-Municipal-Budget.pdf) | 56 |
| G14 | Edmund B. Brown, Tax Assessor | Dept. of Revenue & Finance | Tax Assessor's Office, Revenue & Finance. | A | [nutleynj.org · tax-assessors-office-contact-information](https://www.nutleynj.org/departments/revenueandfinance/tax-assessors-office-contact-information) | 60 |
| G15 | Rosemarie Berry, Tax Collector | Dept. of Revenue & Finance | Tax Collector (2026 budget, Sheet A). | A | [nutleynj.org · 2026-Introduced-Municipal-Budget.pdf](https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-Introduced-Municipal-Budget.pdf) | 37 |
| G16 | David B. Berry Sr., Construction & Zoning Official | Dept. of Revenue & Finance | Res. 245-25 calls him an employee of Revenue & Finance. | A | [evogov.s3.us-west-2.amazonaws.com · 35021.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/agendas/35021.pdf) | 36 |
| G17 | Denise Cafone, Qualified Purchasing Agent | Dept. of Revenue & Finance | Qualified Purchasing Agent, Purchasing Department (Res. 247-25). | A | [nutleynj.org · revenue-and-finance-contact-information](https://www.nutleynj.org/revenue-and-finance-contact-information) | 29 |
| G18 | Thomas J. Strumolo Jr., Chief of Police | Dept. of Public Safety | Police Chief's Office. | A | [nutleynj.org · police-department-directory](https://www.nutleynj.org/police-department-directory) | 70 |
| G19 | Paul Cafone, Fire Chief | Dept. of Public Safety | Fire Department administrative offices. | A | [nutleynj.org · fire-department-contact-information](https://www.nutleynj.org/departments/PublicSafety/fire-department-contact-information) | 27 |
| G20 | Michael Luzzi, Superintendent of Public Works | Dept. of Public Works | Road, Sewer and Water Department. | A | [nutleynj.org · public-works-contact-information](https://www.nutleynj.org/public-works-contact-information) | 34 |
| G21 | Salvatore Ferraro, Asst. Director of Public Works | Dept. of Public Works | Assistant Director of Public Works; named Public Works Manager by Res. 173-26 (July 7, 2026). | A | [nutleynj.org · 3edde37be48c42fe9bbe054f68d8bfe1.pdf](https://www.nutleynj.org/meetingfiles/98486/agendas/3edde37be48c42fe9bbe054f68d8bfe1.pdf) | 14, 417 |
| G22 | Jason M. Kirk, Chief Technology Officer | Dept. of Parks & Public Property | Heads the Office of Information Technology. The spreadsheet places IT under Parks & Public Property; the Township site lists it as a separate office. | B | [nutleynj.org · office-of-information-technology-contact](https://www.nutleynj.org/departments/oit/office-of-information-technology-contact-information) | 39 |
| G23 | Michele O'Reilly, Health Officer | Dept. of Public Affairs & Health | Health Department, Public Affairs & Health. | A | [nutleynj.org · public-affairs-contact-information](https://www.nutleynj.org/public-affairs-contact-information) | 68 |
| G24 | Mayor John V. Kelly III | Planning Board | Roster: Class I seat held by the Mayor's designee; Class II and Class IV members. N.J.S.A. 40:55D-23 gives the mayor these appointments. *Appointing authority from statute; roster confirms the seats.* | A | [nutleynj.org · planning-board](https://www.nutleynj.org/planning-board) | 76, 77, 78, 80, 81, 82 |
| G25 | Mayor John V. Kelly III | Planning Board | Roster lists Mayor Kelly as a Class III member. | A | [nutleynj.org · planning-board](https://www.nutleynj.org/planning-board) | 1 |
| G26 | Comm. Joseph P. Scarpelli | Planning Board | Roster lists Comm. Scarpelli as a Class III member (5/21/2024-5/16/2028). | A | [nutleynj.org · planning-board](https://www.nutleynj.org/planning-board) | 4 |
| G27 | Board of Commissioners | Zoning Board of Adjustment | Seven regular and three alternate members 'appointed by the governing body'. | A | [nutleynj.org · zoning-board-of-adjustment](https://www.nutleynj.org/zoning-board-of-adjustment) | 83-88 |
| G28 | Mayor John V. Kelly III | Library Board of Trustees | Roster lists the Mayor as ex officio with a delegate; library trustees are mayoral appointments under N.J.S.A. 40:54-9. *Appointing authority from statute.* | A | [nutleynj.org · library-board-of-trustees](https://www.nutleynj.org/library-board-of-trustees) | 89-92 |
| G29 | Mayor John V. Kelly III | Rent Leveling Board | Spreadsheet records say rent board members were appointed by the Mayor; the roster does not state who appoints. | B | [nutleynj.org · rent-leveling-board](https://www.nutleynj.org/rent-leveling-board) | 93, 94 |
| G30 | Comm. Mauro G. Tucci | Shade Tree Advisory Committee | Ord. 3547 (introduced by Comm. Tucci, adopted May 7, 2024): all five members appointed by the Director of Parks & Public Property. | A | [evogov.s3.us-west-2.amazonaws.com · 267.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/ordinances/267.pdf) | 95, 96, 171 |
| G31 | Deputy Mayor Thomas J. Evans | One Nutley Committee | Township release: Comm. Evans used the One Nutley Committee to fund school capital projects without a referendum. | A | [nutleynj.org · 23287](https://www.nutleynj.org/news/post/23287/) | 368 |
| G32 | One Nutley Committee | Nutley Board of Education | One Nutley Committee established in 2022 through a Township-BOE shared-services agreement. | A | [nutleynj.org · 23287](https://www.nutleynj.org/news/post/23287/) | 453 |
| G33 | Board of Commissioners | Inglesino Taylor, LLC | Res. 361-25: special development counsel, 2026, not to exceed $95,000. Also Res. 300-25 (affordable housing, ≤$15,000) and change orders (Res. 246-25 $25,000; Res. 52-26 $17,799.58). | A | [nutleynj.org · 2025 December 17th Contracts Awarded.pdf](https://www.nutleynj.org/media/Public%20Notices/2025/2025%20December%2017th%20Contracts%20Awarded.pdf) | 112-115 |
| G34 | Board of Commissioners | Pennoni Associates | Res. 95-26: amended non-fair-and-open contract, engineering consultant, 2026, not to exceed $165,000; its engineer is listed as Municipal Engineer. | A | [evogov.s3.us-west-2.amazonaws.com · d1bbbc08c47e4aad98576e1f196e4010.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/agendas/d1bbbc08c47e4aad98576e1f196e4010.pdf) | 127 |
