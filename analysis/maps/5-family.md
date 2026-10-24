# Layer 5: Family ties where an official decision touched a relative

Only documented family relationships where an official decision (purchase, sale, hire, appointment, benefit) affected the relative. Ties resting only on shared surnames are excluded (see the verification report). Rank-and-file employees are shown by job title.

**Reading the diagram:** an arrow means authority or money flowing one way (appoints, pays, awards, owns); a plain line means membership, service or a family tie. A **solid** line is grade A or B; a **dashed** line is grade C. "(pending)" marks grade B. Grades: **A** = confirmed in an official document; **B** = official record exists but this specific point is not confirmed; **C** = press report, or strongly implied by official records. Record numbers are the spreadsheet's (Source of Truth, 550-record edition).

```mermaid
---
config:
  layout: elk
---
graph LR
  subgraph G0["Tucci family"]
    TUCCI["Comm. Mauro G. Tucci"]
    GTUCCI["Gerard Tucci"]
    TTUCCIJR["Thomas Tucci Jr."]
  end
  subgraph G1["Scarpelli family"]
    SCARPELLI["Comm. Joseph P. Scarpelli"]
    SSCARPELLI["Salvatore Scarpelli"]
  end
  subgraph G2["Evans family"]
    EVANS["Deputy Mayor Thomas J. Evans"]
    YEVANS["Yolanda Perrotta Evans (late)"]
  end
  subgraph G3["Berry (Sr. / Jr.)"]
    CONSTR["David B. Berry Sr., Construction & Zoning Official"]
    BERRYJR["DPW employee ('Jr.' of the Construction Official)"]
  end
  subgraph G4["Decision-makers"]
    BOC["Board of Commissioners"]
    CTO["Jason M. Kirk, Chief Technology Officer"]
    KELLY["Mayor John V. Kelly III"]
    ZBA["Zoning Board of Adjustment"]
  end
  TUCCI -.-|"brother"| TTUCCIJR
  TUCCI ---|"brother"| GTUCCI
  BOC -->|"$9.8M purchase from LLC he co-owns (25%)"| GTUCCI
  TUCCI -->|"Res. 43-26: surplus Can-Am sold on $200 bid"| GTUCCI
  SCARPELLI ---|"son (pending)"| SSCARPELLI
  CTO -->|"IT office employs (Sr. Computer Service Technician)"| SSCARPELLI
  KELLY -->|"Library trustee 2025-2029"| SSCARPELLI
  PW ---|"Assistant Water Operator (his own bio) (pending)"| SSCARPELLI
  BOC -->|"Res. 372-24: Emergency Management Council 2025-2027"| SSCARPELLI
  EVANS ---|"late wife"| YEVANS
  YEVANS ---|"counsel to ZBA (dates not stated)"| ZBA
  BOC -->|"Res. 245-25: 10 sick days transferred from Sr."| BERRYJR
  CONSTR -.-|"'Jr.' / 'Sr.' (implied)"| BERRYJR
  G0 ~~~ G1
  G1 ~~~ G2
  G2 ~~~ G3
  G3 ~~~ G4
```

## Relationships in this layer

| ID | From | To | What | Grade | Evidence | Records |
|---|---|---|---|---|---|---|
| R02 | Thomas Tucci Jr. | Comm. Mauro G. Tucci | The Observer (2015): 'brother of Nutley Township Councilman Dr. Mauro Tucci'. | C | [theobserver.com · nutleys-tucci-jr-to-chair-pvsc-board](https://www.theobserver.com/2015/11/24/nutleys-tucci-jr-to-chair-pvsc-board/) | 139 |
| F01 | Gerard Tucci | Comm. Mauro G. Tucci | Sept 16, 2025 Board minutes: Comm. Tucci states 'I have a brother who is part of an investment group who actually purchased that property' (777 Bloomfield Ave) and that he is 'one of the investors'. PB-25-00008 and the Aug 27, 2025 PB minutes list Gerard Tucci as the only Tucci among the four owners; Essex News Daily (Oct 2021) lists Mauro and Gerard Tucci among Thomas J. Tucci Sr.'s children. | A | [evogov.s3.us-west-2.amazonaws.com · 16058.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/minutes/16058.pdf) | 140, 143 |
| F02 | Board of Commissioners | Gerard Tucci | Ord. 3575 / Res. 01-25 (adopted Jan 7, 2025, 4 yes; Comm. Tucci abstained) buy the property from 777 Nutley, LLC (Gerard Tucci 25%) and 413 Nutley, LLC. Bill lists show $9,030,000 paid to 777 Nutley, LLC Jan 21-Sept 2, 2025, plus a $1,750 land-use fee refund (Res. 379-25, Dec 16, 2025). | A | [evogov.s3.us-west-2.amazonaws.com · 15461.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/minutes/15461.pdf) | 140, 326, 345 |
| F03 | Comm. Mauro G. Tucci | Gerard Tucci | Res. 43-26, listed in Comm. Tucci's own agenda section (Mar 3, 2026): award of surplus equipment bid, 2020 CAN-AM Defender, to Gerard Tucci; amount received $200.00. | A | [nutleynj.org · Contracts Awarded and Extended - 3-3-26.](https://www.nutleynj.org/media/Public%20Notices/2026/Contracts%20and%20Change%20Orders%20Awarded/Contracts%20Awarded%20and%20Extended%20-%203-3-26.pdf) | 143, 366 |
| F04 | Salvatore Scarpelli | Comm. Joseph P. Scarpelli | Comm. Scarpelli's official bio lists three children, one of them Salvatore (A). The Nutley Music Boosters' biography of Salvatore Scarpelli states he 'is the son of Commissioner Dr. Joseph Scarpelli and Suzanne Scarpelli' (B). *Two statements agree: the Commissioner's own bio names a son Salvatore, and an organization's biography of Salvatore says he is the Commissioner's son. No Township record states it.* | B | [nutleymusicboosters.org · executive-board](https://www.nutleymusicboosters.org/executive-board/executive-board) | 25 |
| F05 | Jason M. Kirk, Chief Technology Officer | Salvatore Scarpelli | IT directory: Salvatore Scarpelli, Senior Computer Service Technician, in the office headed by CTO Jason Kirk. | A | [nutleynj.org · office-of-information-technology-contact](https://www.nutleynj.org/departments/oit/office-of-information-technology-contact-information) | 25, 39 |
| F06 | Mayor John V. Kelly III | Salvatore Scarpelli | Library roster: Salvatore Scarpelli, Trustee 1/1/2025-12/31/2029 (library trustees are mayoral appointments). | A | [nutleynj.org · library-board-of-trustees](https://www.nutleynj.org/library-board-of-trustees) | 25, 272 |
| F11 | Salvatore Scarpelli | Dept. of Public Works | The Music Boosters biography says he 'serves as the Assistant Water Operator for the Township'. The water system is run by the Department of Public Works, which Comm. Scarpelli directs. No Township document in the files names an Assistant Water Operator. *A self-description; not confirmed by a Township record.* | B | [nutleymusicboosters.org · executive-board](https://www.nutleymusicboosters.org/executive-board/executive-board) |  |
| F12 | Board of Commissioners | Salvatore Scarpelli | Res. 372-24 (Dec 17, 2024; introduced by Comm. Petracco, seconded by Comm. Scarpelli) appoints the Emergency Management Council and lists Salvatore Scarpelli as Emergency Operations Center / Deputy Alert and Warning Coordinator. The minutes of that meeting are not among the files collected, so the vote is not shown. *The resolution is a list of about two dozen role holders.* | A | [evogov.s3.us-west-2.amazonaws.com · 858.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/resolution/858.pdf) |  |
| F07 | Yolanda Perrotta Evans (late) | Deputy Mayor Thomas J. Evans | Comm. Evans' official bio: his late wife Yolanda Perrotta Evans, an attorney, served as counsel to the Zoning Board of Adjustment. | A | [nutleynj.org · commissioner-thomas-j-evans](https://www.nutleynj.org/commissioner-thomas-j-evans) | 474 |
| F08 | Yolanda Perrotta Evans (late) | Zoning Board of Adjustment | Comm. Evans' official bio: his late wife served as counsel to the Zoning Board of Adjustment. Dates and appointing authority are not stated; Nutley's reorganization resolution (Res. 127-24) assigns the Board of Adjustment Attorney portfolio to the Mayor. | A | [nutleynj.org · commissioner-thomas-j-evans](https://www.nutleynj.org/commissioner-thomas-j-evans) | 474 |
| F09 | Board of Commissioners | DPW employee ("Jr." of the Construction Official) | Res. 245-25 (Comm. Evans' agenda section; adopted 5-0 Sept 16, 2025): transfer of ten sick days from 'David Berry, Sr., an employee of the Department of Revenue & Finance' to a Public Works employee listed as 'Jr.'. That the 'Sr.' is the Construction & Zoning Official (R&F Code Enforcement) is implied by name and department, not stated. A second transfer to the same employee from various DPW employees followed (Res. 256-25, Oct 7, 2025 agenda). | A | [evogov.s3.us-west-2.amazonaws.com · 35021.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/agendas/35021.pdf) | 38 |
| F10 | DPW employee ("Jr." of the Construction Official) | David B. Berry Sr., Construction & Zoning Official | Kinship is implied by the Sr./Jr. names in Res. 245-25; no document states it. | C | [evogov.s3.us-west-2.amazonaws.com · 35021.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/agendas/35021.pdf) | 36, 38 |
