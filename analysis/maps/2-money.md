# Layer 2: Money flows

Payments into and out of the Township, with amounts from the 2026 budget, the state user-friendly budget form (UFB-6) and contract notices.

**Reading the diagram:** an arrow means authority or money flowing one way (appoints, pays, awards, owns); a plain line means membership, service or a family tie. A **solid** line is grade A or B; a **dashed** line is grade C. "(pending)" marks grade B. Grades: **A** = confirmed in an official document; **B** = official record exists but this specific point is not confirmed; **C** = press report, or strongly implied by official records. Record numbers are the spreadsheet's (Source of Truth, 550-record edition).

```mermaid
---
config:
  layout: elk
---
graph TD
  subgraph T1["Tier 1 · Board of Commissioners & departments"]
    subgraph BOARD["Board of Commissioners: five elected commissioners, each running one department"]
      RF["Revenue & Finance<br/>Deputy Mayor Thomas J. Evans"]
      PW["Public Works<br/>Comm. Joseph P. Scarpelli"]
      PPP["Parks & Public Property<br/>Comm. Mauro G. Tucci"]
    end
  end
  subgraph T2["Tier 2 · Local boards, agencies & professionals"]
    ONE["One Nutley Committee"]
    BOE["Nutley Board of Education"]
    INGLESINO["Inglesino Taylor, LLC"]
    PENNONI["Pennoni Associates"]
    LIB["Library Board of Trustees"]
  end
  subgraph T3A["Tier 3 · State, county & regional"]
    PVSC["Passaic Valley Sewerage Commission"]
    ESSEX["Essex County"]
  end
  subgraph T3B["Tier 3 · Commercial & property stakeholders"]
    ON3["ON3 campus (former Roche site)"]
    L777["777 Nutley, LLC"]
    L413["413 Nutley, LLC"]
    GABRIELE["Gabriele Roofing & Siding, Inc."]
    GARGIULO["Louis Gargiulo, Inc."]
    DASSA["Dassa-Haines Architectural Group"]
    MILLENNIUM["Millennium Strategies, LLC"]
    BRUNOFERRARO["The Law Firm of Bruno and Ferraro"]
    DSREI["Diamond Springs Real Estate Investment (Urban Renewal)"]
    HMH["Hackensack Meridian Health / HMH School of Medicine"]
    P777["777-789 Bloomfield Ave & 413 Kingsland St"]
  end
  RF -->|"led One Nutley initiative"| ONE
  ONE ---|"shared-services/use agreement (2023)"| BOE
  BOARD -->|"special development counsel ≤$95k (2026)"| INGLESINO
  BOARD -->|"engineering consultant ≤$165k (2026)"| PENNONI
  ON3 -->|"PILOTs 100 & 200 Metro: $2.52M billed (2025)"| RF
  BOE -->|"lease, 777 building: $220k"| RF
  PW -->|"sewer charge: $5.06M (2026)"| PVSC
  BOARD -->|"$9.8M installment purchase (Ord. 3575)"| L777
  BOARD -->|"co-seller"| L413
  PPP -->|"emergency roofs ≤$395k (Res. 58-26)"| GABRIELE
  BOARD -->|"Commission Chambers $802k (fair-and-open)"| GARGIULO
  PPP -->|"fire-station architecture $47.5k (2025-26)"| DASSA
  RF -->|"grant consulting $43.2k (2026)"| MILLENNIUM
  BOARD -->|"outside litigation ≤$15k"| BRUNOFERRARO
  ESSEX -->|"CDBG $295k (Franklin Ave sidewalk)"| PW
  RF -->|"minimum library tax $2.03M"| LIB
  DSREI -->|"PILOT agreement (Ord. 3562), assigned to SoHo Park (Ord. 3576)"| RF
  HMH -->|"PILOT $391k (2025)"| RF
  BOARD -->|"Ord. 3574: $9.8M appropriated, $8M bonds"| P777
  T1 ~~~ T2
  T2 ~~~ T3A
  T3A ~~~ T3B
```

## Relationships in this layer

| ID | From | To | What | Grade | Evidence | Records |
|---|---|---|---|---|---|---|
| G31 | Deputy Mayor Thomas J. Evans | One Nutley Committee | Township release: Comm. Evans used the One Nutley Committee to fund school capital projects without a referendum. | A | [nutleynj.org · 23287](https://www.nutleynj.org/news/post/23287/) | 368 |
| G32 | One Nutley Committee | Nutley Board of Education | Res. 138-23 (June 8, 2023) authorized the Township's ad-hoc subcommittee to work with the BOE subcommittee to 'establish and memorialize' a shared services/use agreement for school buildings, facilities and fields. The Sept. 2026 Township release dates the One Nutley Committee to 2022. | A | [evogov.s3.us-west-2.amazonaws.com · 543.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/resolution/543.pdf) | 453 |
| G33 | Board of Commissioners | Inglesino Taylor, LLC | Res. 361-25 (Dec 16, 2025): special development counsel, 2026, not to exceed $95,000 (services since Oct 1, 2013). 2026 also: Res. 300-25 affordable housing ≤$15,000; Res. 301-25 OPRA/OPMA/general ≤$75,000. 2025 contracts raised by change orders: special development counsel (Res. 376-24, ≤$95,000) +$125,476.95 (Res. 377-25) +$7,375.05 (Res. 53-26); compliance/general (Res. 291-24, ≤$75,000) +$25,000 (Res. 246-25) +$65,000 (Res. 378-25) +$17,799.58 (Res. 52-26). | A | [nutleynj.org · 2025 December 17th Contracts Awarded.pdf](https://www.nutleynj.org/media/Public%20Notices/2025/2025%20December%2017th%20Contracts%20Awarded.pdf) | 112-115 |
| G34 | Board of Commissioners | Pennoni Associates | Res. 95-26: amended non-fair-and-open contract, engineering consultant, 2026, not to exceed $165,000; its engineer is listed as Municipal Engineer. | A | [evogov.s3.us-west-2.amazonaws.com · d1bbbc08c47e4aad98576e1f196e4010.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/agendas/d1bbbc08c47e4aad98576e1f196e4010.pdf) | 127 |
| M01 | ON3 campus (former Roche site) | Dept. of Revenue & Finance | Official UFB-6 (prior-year PILOT billings, long-term exemptions): 100 Metro Blvd $1,246,447.72 (agreement 3/5/2019-3/5/2054); 200 Metro Blvd $1,277,414.28 (12/4/2018-12/4/2053). The HMH Medical School PILOT on the same sheet ($390,887.80) is mapped separately as M14. | A | [nutleynj.org · 2026-adopted-user-friendly-budget.pdf](https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-adopted-user-friendly-budget.pdf) | 151-154 |
| M02 | Nutley Board of Education | Dept. of Revenue & Finance | 2026 budget revenue line 'BOE Lease Payment - 777 Building' (FCOA 08-250): $220,000. | A | [nutleynj.org · 2026-Introduced-Municipal-Budget.pdf](https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-Introduced-Municipal-Budget.pdf) | 145 |
| M03 | Dept. of Public Works | Passaic Valley Sewerage Commission | Water & Sewer Utility appropriation 'Passaic Valley Sewer Commission' $5,064,992.90 in 2026 (2025: $4,723,463.54). | A | [nutleynj.org · 2026-Introduced-Municipal-Budget.pdf](https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-Introduced-Municipal-Budget.pdf) | 139, 252 |
| M04 | Board of Commissioners | 777 Nutley, LLC | Ord. 3575 (introduced by Comm. Evans Dec 17, 2024): installment purchase agreement with 777 Nutley, LLC and 413 Nutley, LLC; $9,800,000 for title plus the seller's renovation of the building to Township specifications; agreement authorized by Res. 01-25 (Jan 7, 2025). | A | [ecode360.com · 753129268.pdf](https://ecode360.com/NU0665/document/753129268.pdf) | 140, 326, 367 |
| M05 | Board of Commissioners | 413 Nutley, LLC | 413 Nutley, LLC is the other owner and collective seller under Ord. 3575. | A | [ecode360.com · 753129268.pdf](https://ecode360.com/NU0665/document/753129268.pdf) | 140, 326 |
| M06 | Dept. of Parks & Public Property | Gabriele Roofing & Siding, Inc. | Res. 58-26, on Comm. Tucci's agenda section: emergency contract for roof replacement at the DPW Garage and Town Hall, not to exceed $395,000, subject to Ord. 3609. | A | [evogov.s3.us-west-2.amazonaws.com · 37089.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/agendas/37089.pdf) | 46, 215 |
| M07 | Board of Commissioners | Louis Gargiulo, Inc. | Res. 389-25: fair-and-open contract for Town Hall Commission Chambers improvements: $299,520.32 from capital and $502,479.68 from the American Rescue Plan grant. | A | [nutleynj.org · 2025.12.31 Contract Awarded Gargiulo.pdf](https://www.nutleynj.org/media/Public%20Notices/2025/2025.12.31%20Contract%20Awarded%20Gargiulo.pdf) | 130, 214, 263 |
| M08 | Dept. of Parks & Public Property | Dassa-Haines Architectural Group | Non-fair-and-open architecture contracts on Comm. Tucci's agenda section: Res. 265-25 (Oct 7, 2025) $19,750, Fire HQ bunk area/new hallway; Res. 123-26 (May 19, 2026) $27,700, 119 Chestnut St (Station 2) bathrooms/dormitory, which replaced Res. 54-26 ($10,900, Mar 3, 2026; rescinded by Res. 122-26) and its $16,800 change order (Res. 107-26). Other Dassa-Haines awards: Res. 323-24 ($38,000, Municipal Chambers/Emergency Building; term extended by Res. 131-26), Res. 119-26 ($6,750, Health Dept), Res. 245-26 ($28,750, Owens field house). | A | [nutleynj.org · contracts-awarded-and-extended---5-19-26](https://www.nutleynj.org/media/Public%20Notices/2026/Contracts%20and%20Change%20Orders%20Awarded/contracts-awarded-and-extended---5-19-26.pdf) | 118-120, 282 |
| M09 | Dept. of Revenue & Finance | Millennium Strategies, LLC | Revenue & Finance non-fair-and-open contract, $3,600/month, not to exceed $43,200 for 2026. | A | [evogov.s3.us-west-2.amazonaws.com · 1443.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/resolution/1443.pdf) | 123, 276 |
| M10 | Board of Commissioners | The Law Firm of Bruno and Ferraro | Res. 283-25: outside litigation counsel Oct 15, 2025-Oct 14, 2026, not to exceed $15,000. | A | [nutleynj.org · 2025 Contracts Awarded Reso 277-25 279-2](https://www.nutleynj.org/media/Public%20Notices/2025/2025%20Contracts%20Awarded%20Reso%20277-25%20279-25%20280-25%20282-25%20283-25.pdf) | 107, 277 |
| M11 | Essex County | Dept. of Public Works | $295,000 federal Community Development Block Grant administered through Essex County for the Franklin Avenue sidewalk project. | A | [nutleynj.org · 22048](https://www.nutleynj.org/news/post/22048/) | 181, 318 |
| M12 | Dept. of Revenue & Finance | Library Board of Trustees | 2026 minimum library tax $2,033,161 (2025: $1,851,813.10). | A | [nutleynj.org · 2026-Introduced-Municipal-Budget.pdf](https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-Introduced-Municipal-Budget.pdf) | 253 |
| M13 | Diamond Springs Real Estate Investment (Urban Renewal) | Dept. of Revenue & Finance | Ord. 3562 (introduced by Comm. Evans Aug 6, 2024; adopted Sept 3, 2024) authorized a financial agreement (PILOT) with Diamond Spring Real Estate Investment Urban Renewal, Inc. Ord. 3576 (adopted Jan 7, 2025) assigned it to SoHo Park Realty Urban Renewal, LLC after the Township was notified Dec 5, 2024 that the entity had sold the redevelopment area. No Diamond Spring/SoHo PILOT billing appears on the 2025 UFB-6 list. | A | [evogov.s3.us-west-2.amazonaws.com · 359.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/ordinances/359.pdf) | 389, 156 |
| M14 | Hackensack Meridian Health / HMH School of Medicine | Dept. of Revenue & Finance | Hackensack Meridian Med School PILOT, 9/29/2016-9/29/2046; 2025 billing $390,887.80. | A | [nutleynj.org · 2026-adopted-user-friendly-budget.pdf](https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-adopted-user-friendly-budget.pdf) | 153 |
| M15 | Board of Commissioners | 777-789 Bloomfield Ave & 413 Kingsland St | Ord. 3574 (introduced Dec 3, 2024; adopted Jan 7, 2025, Comm. Tucci abstaining) appropriates $9,800,000 for the acquisition of 777-789 Bloomfield Ave and 413 Kingsland St and authorizes $8,000,000 in bonds or notes. | A | [evogov.s3.us-west-2.amazonaws.com · 364.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/ordinances/364.pdf) |  |
