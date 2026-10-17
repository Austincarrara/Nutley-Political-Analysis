# Overview: core structure, money and property

The main lines from every layer on one page. Commissioners are drawn together with the department each one runs, as in Nutley's commission form of government.

**Reading the diagram:** an arrow means authority or money flowing one way (appoints, pays, awards, owns); a plain line means membership, service or a family tie. A **solid** line is grade A or B; a **dashed** line is grade C. "(pending)" marks grade B. Grades: **A** = confirmed in an official document; **B** = official record exists but this specific point is not confirmed; **C** = press report, or strongly implied by official records. Record numbers are the spreadsheet's (Source of Truth, 550-record edition).

```mermaid
---
config:
  layout: elk
---
graph TD
  subgraph T1["Tier 1 · Board of Commissioners & departments"]
    subgraph BOARD["Board of Commissioners: five elected commissioners, each running one department"]
      PAH["Public Affairs & Health<br/>Mayor John V. Kelly III"]
      PPP["Parks & Public Property<br/>Comm. Mauro G. Tucci"]
      RF["Revenue & Finance<br/>Deputy Mayor Thomas J. Evans"]
      PW["Public Works<br/>Comm. Joseph P. Scarpelli"]
    end
  end
  subgraph T2["Tier 2 · Local boards, agencies & professionals"]
    PB["Planning Board"]
    ZBA["Zoning Board of Adjustment"]
    STC["Shade Tree Advisory Committee"]
    ONE["One Nutley Committee"]
    BOE["Nutley Board of Education"]
  end
  subgraph T3A["Tier 3 · State, county & regional"]
    PVSC["Passaic Valley Sewerage Commission"]
    TTUCCIJR["Thomas Tucci Jr."]
    DOE["NJ Department of Education"]
    ELEC["NJ pay-to-play law (P.L. 2023, c.30) / NJ ELEC"]
  end
  subgraph T3B["Tier 3 · Commercial & property stakeholders"]
    ON3["ON3 campus (former Roche site)"]
    L777["777 Nutley, LLC"]
    GTUCCI["Gerard Tucci"]
    P777["777-789 Bloomfield Ave & 413 Kingsland St"]
  end
  PAH -->|"appoints Class I designee, Class II & IV"| PB
  BOARD -->|"appoints (roster); ZBA in Mayor's portfolio"| ZBA
  PPP -->|"sole appointer (Ord. 3547)"| STC
  RF -->|"led One Nutley initiative"| ONE
  ONE ---|"shared-services/use agreement (2023)"| BOE
  ON3 -->|"PILOTs 100 & 200 Metro: $2.52M billed (2025)"| RF
  BOE -->|"lease, 777 building: $220k"| RF
  PW -->|"sewer charge: $5.06M (2026)"| PVSC
  BOARD -->|"$9.8M installment purchase (Ord. 3575)"| L777
  GTUCCI -->|"25%"| L777
  L777 -->|"owner/seller"| P777
  BOE ---|"BOE offices + Early Development Center (Sept 2025)"| P777
  TTUCCIJR -->|"chairman 2015–May 2025 (former)"| PVSC
  PPP -.-|"brother"| TTUCCIJR
  DOE -->|"State Monitor (May 6, 2024)"| BOE
  ELEC -->|"Ord. 3539 repealed local pay-to-play"| BOARD
  PPP -->|"Res. 43-26: surplus Can-Am sold on $200 bid"| GTUCCI
  T1 ~~~ T2
  T2 ~~~ T3A
  T3A ~~~ T3B
```

## Relationships in this layer

| ID | From | To | What | Grade | Evidence | Records |
|---|---|---|---|---|---|---|
| G24 | Mayor John V. Kelly III | Planning Board | Roster: Class I seat held by the Mayor's designee; Class II and Class IV members. N.J.S.A. 40:55D-23 gives the mayor these appointments. *Appointing authority from statute; roster confirms the seats.* | A | [nutleynj.org · planning-board](https://www.nutleynj.org/planning-board) | 76, 77, 78, 80, 81, 82 |
| G27 | Board of Commissioners | Zoning Board of Adjustment | Roster: seven regular and three alternate members 'appointed by the governing body'. Res. 127-24 (May 21, 2024) assigns the Zoning Board of Adjustment and its attorney to the Mayor; in April 5, 2022 minutes Mayor Tucci said of a member, 'I appointed him to the Zoning Board'. | A | [nutleynj.org · zoning-board-of-adjustment](https://www.nutleynj.org/zoning-board-of-adjustment) | 83-88 |
| G30 | Comm. Mauro G. Tucci | Shade Tree Advisory Committee | Ord. 3547 (introduced by Comm. Tucci, adopted May 7, 2024): all five members appointed by the Director of Parks & Public Property. | A | [evogov.s3.us-west-2.amazonaws.com · 267.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/ordinances/267.pdf) | 95, 96, 171 |
| G31 | Deputy Mayor Thomas J. Evans | One Nutley Committee | Township release: Comm. Evans used the One Nutley Committee to fund school capital projects without a referendum. | A | [nutleynj.org · 23287](https://www.nutleynj.org/news/post/23287/) | 368 |
| G32 | One Nutley Committee | Nutley Board of Education | Res. 138-23 (June 8, 2023) authorized the Township's ad-hoc subcommittee to work with the BOE subcommittee to 'establish and memorialize' a shared services/use agreement for school buildings, facilities and fields. The Sept. 2026 Township release dates the One Nutley Committee to 2022. | A | [evogov.s3.us-west-2.amazonaws.com · 543.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/resolution/543.pdf) | 453 |
| M01 | ON3 campus (former Roche site) | Dept. of Revenue & Finance | Official UFB-6 (prior-year PILOT billings, long-term exemptions): 100 Metro Blvd $1,246,447.72 (agreement 3/5/2019-3/5/2054); 200 Metro Blvd $1,277,414.28 (12/4/2018-12/4/2053). The HMH Medical School PILOT on the same sheet ($390,887.80) is mapped separately as M14. | A | [nutleynj.org · 2026-adopted-user-friendly-budget.pdf](https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-adopted-user-friendly-budget.pdf) | 151-154 |
| M02 | Nutley Board of Education | Dept. of Revenue & Finance | 2026 budget revenue line 'BOE Lease Payment - 777 Building' (FCOA 08-250): $220,000. | A | [nutleynj.org · 2026-Introduced-Municipal-Budget.pdf](https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-Introduced-Municipal-Budget.pdf) | 145 |
| M03 | Dept. of Public Works | Passaic Valley Sewerage Commission | Water & Sewer Utility appropriation 'Passaic Valley Sewer Commission' $5,064,992.90 in 2026 (2025: $4,723,463.54). | A | [nutleynj.org · 2026-Introduced-Municipal-Budget.pdf](https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-Introduced-Municipal-Budget.pdf) | 139, 252 |
| M04 | Board of Commissioners | 777 Nutley, LLC | Ord. 3575 (introduced by Comm. Evans Dec 17, 2024): installment purchase agreement with 777 Nutley, LLC and 413 Nutley, LLC; $9,800,000 for title plus the seller's renovation of the building to Township specifications; agreement authorized by Res. 01-25 (Jan 7, 2025). | A | [ecode360.com · 753129268.pdf](https://ecode360.com/NU0665/document/753129268.pdf) | 140, 326, 367 |
| P01 | Gerard Tucci | 777 Nutley, LLC | Planning Board application PB-25-00008 disclosure: 25% owner of 777 Nutley, LLC; the Aug 27, 2025 minutes list the same four owners. | A | [evogov.s3.us-west-2.amazonaws.com · 19003.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/attachments/19003.pdf) | 140, 143 |
| P05 | 777 Nutley, LLC | 777-789 Bloomfield Ave & 413 Kingsland St | Ord. 3575 names 777 Nutley, LLC and 413 Nutley, LLC as owners and collective seller of Block 2304, Lots 18 and 17. Lot 18 (777-789 Bloomfield Ave) was a six-unit condominium: 777 Nutley, LLC owned four units and the Oakley's owner two. The Planning Board (Aug 27, 2025) approved a subdivision putting the preschool on Lot 18.01 and the Oakley on 18.02. | A | [ecode360.com · 753129268.pdf](https://ecode360.com/NU0665/document/753129268.pdf) | 140, 326 |
| P10 | Nutley Board of Education | 777-789 Bloomfield Ave & 413 Kingsland St | Township releases: the building at 777 Bloomfield Ave was gutted and rebuilt as BOE offices, 10 classrooms and the Early Development Center, which opened Sept 2025 (posts 22824 and 23287). | A | [nutleynj.org · 22824](https://www.nutleynj.org/news/post/22824/) | 368, 545 |
| R01 | Thomas Tucci Jr. | Passaic Valley Sewerage Commission | Elected PVSC chairman Nov 2015 (Observer); PVSC agenda of Apr 17, 2025 lists him as Chairman; from the May 6, 2025 reorganization Brendan Murphy is Chairman (May 15, 2025 agenda), and he is no longer listed as a commissioner by June 12, 2025. | A | [nj.gov · 20250515.pdf](https://www.nj.gov/pvsc/home/public/agenda/pdf/20250515.pdf) | 139, 384 |
| R02 | Thomas Tucci Jr. | Comm. Mauro G. Tucci | The Observer (2015): 'brother of Nutley Township Councilman Dr. Mauro Tucci'. | C | [theobserver.com · nutleys-tucci-jr-to-chair-pvsc-board](https://www.theobserver.com/2015/11/24/nutleys-tucci-jr-to-chair-pvsc-board/) | 139 |
| R09 | NJ Department of Education | Nutley Board of Education | District notice: NJDOE assigned a State Monitor effective May 6, 2024, assuming fiscal control. | A | [nutleyschools.org · district-update-may-7th](https://www.nutleyschools.org/news/2024-05-07/district-update-may-7th) | 144, 270 |
| R10 | NJ pay-to-play law (P.L. 2023, c.30) / NJ ELEC | Board of Commissioners | Ord. 3539 (introduced by Comm. Evans Dec 19, 2023; adopted 2024) repealed Ord. 3403's stricter local limits, citing P.L. 2023, c.30. | A | [evogov.s3.us-west-2.amazonaws.com · 238.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/ordinances/238.pdf) | 170, 262 |
| F03 | Comm. Mauro G. Tucci | Gerard Tucci | Res. 43-26, listed in Comm. Tucci's own agenda section (Mar 3, 2026): award of surplus equipment bid, 2020 CAN-AM Defender, to Gerard Tucci; amount received $200.00. | A | [nutleynj.org · Contracts Awarded and Extended - 3-3-26.](https://www.nutleynj.org/media/Public%20Notices/2026/Contracts%20and%20Change%20Orders%20Awarded/Contracts%20Awarded%20and%20Extended%20-%203-3-26.pdf) | 143, 366 |
