# Layer 3: Property & redevelopment chains

Who owns each site, and what the Township did about it: purchase, PILOT, approval or litigation. Ownership comes from Planning Board disclosure forms and ordinances.

**Reading the diagram:** an arrow means authority or money flowing one way (appoints, pays, awards, owns); a plain line means membership, service or a family tie. A **solid** line is grade A or B; a **dashed** line is grade C. "(pending)" marks grade B. Grades: **A** = confirmed in an official document; **B** = official record exists but this specific point is not confirmed; **C** = press report, or strongly implied by official records. Record numbers are the spreadsheet's (Source of Truth, 550-record edition).

### 777-789 Bloomfield Ave & 413 Kingsland St

```mermaid
---
config:
  layout: elk
---
graph TD
  subgraph T1["Tier 1 · Board of Commissioners & departments"]
    subgraph BOARD["Board of Commissioners: five elected commissioners, each running one department"]
      RF["Revenue & Finance<br/>Deputy Mayor Thomas J. Evans"]
    end
  end
  subgraph T2["Tier 2 · Local boards, agencies & professionals"]
    BOE["Nutley Board of Education"]
    PB["Planning Board"]
  end
  subgraph T3B["Tier 3 · Commercial & property stakeholders"]
    L777["777 Nutley, LLC"]
    L413["413 Nutley, LLC"]
    GTUCCI["Gerard Tucci"]
    GROGAN["Robert Grogan"]
    CANELLA["John Canella"]
    GAMBINO["Charles Gambino"]
    P777["777-789 Bloomfield Ave & 413 Kingsland St"]
    DASSA["Dassa-Haines Architectural Group"]
  end
  BOE -->|"lease, 777 building: $220k"| RF
  BOARD -->|"$9.8M installment purchase (Ord. 3575)"| L777
  BOARD -->|"co-seller"| L413
  GTUCCI -->|"25%"| L777
  GROGAN -->|"25%"| L777
  CANELLA -->|"25%"| L777
  GAMBINO -->|"25%"| L777
  L777 -->|"owner/seller"| P777
  L413 -->|"owner/seller"| P777
  PB -->|"subdivision & variances (Aug 27, 2025)"| P777
  GTUCCI -->|"represented the owners"| PB
  DASSA -->|"applicant's planning consultant"| P777
  BOE ---|"BOE offices + Early Development Center (Sept 2025)"| P777
  T1 ~~~ T2
  T2 ~~~ T3B
```

### Diamond Spring site (shares two owners with 777 Nutley, LLC)

```mermaid
---
config:
  layout: elk
---
graph TD
  subgraph T1["Tier 1 · Board of Commissioners & departments"]
    subgraph BOARD["Board of Commissioners: five elected commissioners, each running one department"]
      RF["Revenue & Finance<br/>Deputy Mayor Thomas J. Evans"]
    end
  end
  subgraph T3B["Tier 3 · Commercial & property stakeholders"]
    DSREI["Diamond Springs Real Estate Investment (Urban Renewal)"]
    GROGAN["Robert Grogan"]
    L777["777 Nutley, LLC"]
    CANELLA["John Canella"]
    P35E["Diamond Spring site, 35 Evergreen Ave / 116 Harrison St"]
  end
  DSREI -->|"PILOT agreement (Ord. 3562), assigned to SoHo Park (Ord. 3576)"| RF
  GROGAN -->|"25%"| L777
  CANELLA -->|"25%"| L777
  GROGAN -->|"75%"| DSREI
  CANELLA -.->|"25%"| DSREI
  DSREI -->|"applicant/redeveloper"| P35E
  BOARD -->|"redevelopment area & plan"| P35E
  T1 ~~~ T3B
```

### ON3 campus (former Hoffmann-La Roche site)

```mermaid
---
config:
  layout: elk
---
graph TD
  subgraph T1["Tier 1 · Board of Commissioners & departments"]
    subgraph BOARD["Board of Commissioners: five elected commissioners, each running one department"]
      RF["Revenue & Finance<br/>Deputy Mayor Thomas J. Evans"]
      PAH["Public Affairs & Health<br/>Mayor John V. Kelly III"]
    end
  end
  subgraph T3B["Tier 3 · Commercial & property stakeholders"]
    ON3["ON3 campus (former Roche site)"]
    HMH["Hackensack Meridian Health / HMH School of Medicine"]
    PRISM["Prism Capital Partners"]
  end
  ON3 -->|"PILOTs 100 & 200 Metro: $2.52M billed (2025)"| RF
  HMH -->|"PILOT $391k (2025)"| RF
  PRISM -->|"owner/redeveloper"| ON3
  BOARD -->|"lawsuits, then global settlement (2025)"| PRISM
  HMH ---|"medical school"| ON3
  PAH -->|"Ord. 3617 Roche Townhome plan"| ON3
  RF ---|"HUMC Foundation Board; HMH cancer center advisory board"| HMH
  T1 ~~~ T3B
```

## Relationships in this layer

| ID | From | To | What | Grade | Evidence | Records |
|---|---|---|---|---|---|---|
| M01 | ON3 campus (former Roche site) | Dept. of Revenue & Finance | Official UFB-6 (prior-year PILOT billings, long-term exemptions): 100 Metro Blvd $1,246,447.72 (agreement 3/5/2019-3/5/2054); 200 Metro Blvd $1,277,414.28 (12/4/2018-12/4/2053). The HMH Medical School PILOT on the same sheet ($390,887.80) is mapped separately as M14. | A | [nutleynj.org · 2026-adopted-user-friendly-budget.pdf](https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-adopted-user-friendly-budget.pdf) | 151-154 |
| M04 | Board of Commissioners | 777 Nutley, LLC | Ord. 3575 (introduced by Comm. Evans Dec 17, 2024): installment purchase agreement with 777 Nutley, LLC and 413 Nutley, LLC; $9,800,000 for title plus the seller's renovation of the building to Township specifications; agreement authorized by Res. 01-25 (Jan 7, 2025). | A | [ecode360.com · 753129268.pdf](https://ecode360.com/NU0665/document/753129268.pdf) | 140, 326, 367 |
| M05 | Board of Commissioners | 413 Nutley, LLC | 413 Nutley, LLC is the other owner and collective seller under Ord. 3575. | A | [ecode360.com · 753129268.pdf](https://ecode360.com/NU0665/document/753129268.pdf) | 140, 326 |
| M13 | Diamond Springs Real Estate Investment (Urban Renewal) | Dept. of Revenue & Finance | Ord. 3562 (introduced by Comm. Evans Aug 6, 2024; adopted Sept 3, 2024) authorized a financial agreement (PILOT) with Diamond Spring Real Estate Investment Urban Renewal, Inc. Ord. 3576 (adopted Jan 7, 2025) assigned it to SoHo Park Realty Urban Renewal, LLC after the Township was notified Dec 5, 2024 that the entity had sold the redevelopment area. No Diamond Spring/SoHo PILOT billing appears on the 2025 UFB-6 list. | A | [evogov.s3.us-west-2.amazonaws.com · 359.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/ordinances/359.pdf) | 389, 156 |
| M14 | Hackensack Meridian Health / HMH School of Medicine | Dept. of Revenue & Finance | Hackensack Meridian Med School PILOT, 9/29/2016-9/29/2046; 2025 billing $390,887.80. | A | [nutleynj.org · 2026-adopted-user-friendly-budget.pdf](https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-adopted-user-friendly-budget.pdf) | 153 |
| P01 | Gerard Tucci | 777 Nutley, LLC | Planning Board application PB-25-00008 disclosure: 25% owner of 777 Nutley, LLC; the Aug 27, 2025 minutes list the same four owners. | A | [evogov.s3.us-west-2.amazonaws.com · 19003.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/attachments/19003.pdf) | 140, 143 |
| P02 | Robert Grogan | 777 Nutley, LLC | Planning Board application PB-25-00008 disclosure: 25% owner of 777 Nutley, LLC; the Aug 27, 2025 minutes list the same four owners. | A | [evogov.s3.us-west-2.amazonaws.com · 19003.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/attachments/19003.pdf) | 140 |
| P03 | John Canella | 777 Nutley, LLC | Planning Board application PB-25-00008 disclosure: 25% owner of 777 Nutley, LLC; the Aug 27, 2025 minutes list the same four owners. | A | [evogov.s3.us-west-2.amazonaws.com · 19003.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/attachments/19003.pdf) | 140 |
| P04 | Charles Gambino | 777 Nutley, LLC | Planning Board application PB-25-00008 disclosure: 25% owner of 777 Nutley, LLC; the Aug 27, 2025 minutes list the same four owners. | A | [evogov.s3.us-west-2.amazonaws.com · 19003.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/attachments/19003.pdf) | 140 |
| P05 | 777 Nutley, LLC | 777-789 Bloomfield Ave & 413 Kingsland St | Ord. 3575 names 777 Nutley, LLC and 413 Nutley, LLC as owners and collective seller of Block 2304, Lots 18 and 17. Lot 18 (777-789 Bloomfield Ave) was a six-unit condominium: 777 Nutley, LLC owned four units and the Oakley's owner two. The Planning Board (Aug 27, 2025) approved a subdivision putting the preschool on Lot 18.01 and the Oakley on 18.02. | A | [ecode360.com · 753129268.pdf](https://ecode360.com/NU0665/document/753129268.pdf) | 140, 326 |
| P06 | 413 Nutley, LLC | 777-789 Bloomfield Ave & 413 Kingsland St | Ord. 3575: owners and collective seller of Block 2304, Lots 17-18. | A | [ecode360.com · 753129268.pdf](https://ecode360.com/NU0665/document/753129268.pdf) | 140, 326 |
| P07 | Planning Board | 777-789 Bloomfield Ave & 413 Kingsland St | Special meeting Aug 27, 2025: approved subdivision/variances 'to ensure that timelines were met for the completion of the sale'; Comm. Scarpelli voted yes; Mayor Kelly and Ms. Rempusheski were excused. | A | [evogov.s3.us-west-2.amazonaws.com · 15857.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/minutes/15857.pdf) | 142, 373 |
| P08 | Gerard Tucci | Planning Board | Aug 27, 2025 minutes: counsel introduced Gerard Tucci as the representative for the owners. | A | [evogov.s3.us-west-2.amazonaws.com · 15857.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/minutes/15857.pdf) | 142 |
| P09 | Dassa-Haines Architectural Group | 777-789 Bloomfield Ave & 413 Kingsland St | PB-25-00008 lists Joseph Haines, AIA, PP (Dassa Haines Architectural Group LLC) as the applicant's planning consultant; he testified on the subdivision Aug 27, 2025. No document found shows the firm designed the renovation. | A | [evogov.s3.us-west-2.amazonaws.com · 15857.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/minutes/15857.pdf) | 142, 539 |
| P10 | Nutley Board of Education | 777-789 Bloomfield Ave & 413 Kingsland St | Township releases: the building at 777 Bloomfield Ave was gutted and rebuilt as BOE offices, 10 classrooms and the Early Development Center, which opened Sept 2025 (posts 22824 and 23287). | A | [nutleynj.org · 22824](https://www.nutleynj.org/news/post/22824/) | 368, 545 |
| P11 | Robert Grogan | Diamond Springs Real Estate Investment (Urban Renewal) | Planning Board application PB-23-00005 (filed Nov 16, 2023; applicant Diamond Springs Real Estate Investment, LLC): Robert Grogan 75%. The Township's redevelopment and PILOT agreements were with Diamond Spring Real Estate Investment Urban Renewal, Inc.; Ord. 3576 records that the entity sold the site to SoHo Park Realty Urban Renewal, LLC (notice Dec 5, 2024). | A | [evogov.s3.us-west-2.amazonaws.com · 16130.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/attachments/16130.pdf) | 541, 495 |
| P12 | John Canella | Diamond Springs Real Estate Investment (Urban Renewal) | PB-23-00005 (filed Nov 16, 2023): 'John Canolla' 25%, P.O. Box 295, Florham Park (the address used by 777 Nutley's application and by co-owner Robert Grogan). Identity with John Canella of 777 Nutley, LLC is implied by the name, address and co-owner, not stated. | C | [evogov.s3.us-west-2.amazonaws.com · 16130.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/attachments/16130.pdf) | 541, 495 |
| P13 | Diamond Springs Real Estate Investment (Urban Renewal) | Diamond Spring site, 35 Evergreen Ave / 116 Harrison St | PB-23-00005 for 35 Evergreen Ave (Block 7400, Lots 1 and 13; '116 Harrison Street' in Township ordinances). Designated redeveloper by Res. 149-23 (June 20, 2023); redevelopment agreement authorized by Res. 154-23 (July 6, 2023). Per Ord. 3576 the entity sold the site and its interests to SoHo Park Realty Urban Renewal, LLC (notice Dec 5, 2024). | A | [evogov.s3.us-west-2.amazonaws.com · 16130.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/attachments/16130.pdf) | 156, 495 |
| P14 | Board of Commissioners | Diamond Spring site, 35 Evergreen Ave / 116 Harrison St | Res. 50-22 (Feb 1, 2022) area in need of redevelopment; Ord. 3497 (Aug 16, 2022) redevelopment plan. | A | [evogov.s3.us-west-2.amazonaws.com · 359.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/ordinances/359.pdf) | 247, 293 |
| P15 | Prism Capital Partners | ON3 campus (former Roche site) | Township FAQ: Prism purchased the former Hoffmann-La Roche campus, marketed as ON3; designated redeveloper. | A | [nutleynj.org · 23273](https://www.nutleynj.org/news/post/23273/) | 147, 148 |
| P16 | Board of Commissioners | Prism Capital Partners | Res. 141-25 (June 3, 2025) authorized a global settlement agreement with Prism settling litigation over the ON3 campus; Res. 190-25 (July 15, 2025) re-authorized it with PB Nutclif Master, LLC after modifications. Township FAQ (Sept 25, 2026): several rulings went against Nutley; the settlement contemplates a data center or other uses on Kingsland Ave; no data center application has been filed. | A | [nutleynj.org · 23273](https://www.nutleynj.org/news/post/23273/) | 147, 148, 387, 400 |
| P17 | Hackensack Meridian Health / HMH School of Medicine | ON3 campus (former Roche site) | HMH Med School PILOT parcel (UFB-6, 9/29/2016-9/29/2046); the May 17, 2022 Board minutes list the School of Medicine among the tenants filling the former Roche buildings at ON3. | A | [evogov.s3.us-west-2.amazonaws.com · 11020.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/minutes/11020.pdf) | 153 |
| P18 | Mayor John V. Kelly III | ON3 campus (former Roche site) | Ord. 3617 (introduced by Mayor Kelly on behalf of the Board June 16, 2026; adopted 5-0 July 7, 2026) adopts the Roche Townhome Redevelopment Plan for Block 102, Lot 9 (300 Kingsland St), the former Roche campus day-care building (FAR Planning study, Feb 2026). The lot was excluded from the 2015 Roche condemnation redevelopment area; the ordinance does not name the owner. | A | [nutleynj.org · 3edde37be48c42fe9bbe054f68d8bfe1.pdf](https://www.nutleynj.org/meetingfiles/98486/agendas/3edde37be48c42fe9bbe054f68d8bfe1.pdf) | 149, 526 |
| M15 | Board of Commissioners | 777-789 Bloomfield Ave & 413 Kingsland St | Ord. 3574 (introduced Dec 3, 2024; adopted Jan 7, 2025, Comm. Tucci abstaining) appropriates $9,800,000 for the acquisition of 777-789 Bloomfield Ave and 413 Kingsland St and authorizes $8,000,000 in bonds or notes. | A | [evogov.s3.us-west-2.amazonaws.com · 364.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/ordinances/364.pdf) |  |
