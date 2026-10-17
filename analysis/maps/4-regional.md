# Layer 4: Regional, county & state links

Officials' roles outside Township government, plus state oversight. Commissioners are drawn as individuals here, because these roles are personal.

**Reading the diagram:** an arrow means authority or money flowing one way (appoints, pays, awards, owns); a plain line means membership, service or a family tie. A **solid** line is grade A or B; a **dashed** line is grade C. "(pending)" marks grade B. Grades: **A** = confirmed in an official document; **B** = official record exists but this specific point is not confirmed; **C** = press report, or strongly implied by official records. Record numbers are the spreadsheet's (Source of Truth, 550-record edition).

```mermaid
---
config:
  layout: elk
---
graph TD
  subgraph T1["Tier 1 · Board of Commissioners & departments"]
    DPWASST["Salvatore Ferraro, Asst. Director of Public Works"]
    PW["Dept. of Public Works"]
    TUCCI["Comm. Mauro G. Tucci"]
    BOC["Board of Commissioners"]
    SCARPELLI["Comm. Joseph P. Scarpelli"]
    EVANS["Deputy Mayor Thomas J. Evans"]
    RF["Dept. of Revenue & Finance"]
    PETRACCO["Comm. Alphonse Petracco"]
  end
  subgraph T2["Tier 2 · Local boards, agencies & professionals"]
    BOE["Nutley Board of Education"]
  end
  subgraph T3A["Tier 3 · State, county & regional"]
    PVSC["Passaic Valley Sewerage Commission"]
    ESSEX["Essex County"]
    TTUCCIJR["Thomas Tucci Jr."]
    JIF["Suburban Metro Joint Insurance Fund"]
    DCA["NJ DCA, Division of Local Government Services"]
    DOE["NJ Department of Education"]
    ELEC["NJ pay-to-play law (P.L. 2023, c.30) / NJ ELEC"]
    GILL["Brendan Gill, Essex County Commissioner"]
  end
  subgraph T3B["Tier 3 · Commercial & property stakeholders"]
    HMH["Hackensack Meridian Health / HMH School of Medicine"]
  end
  DPWASST ---|"Asst. Director / PW Manager"| PW
  PW -->|"sewer charge: $5.06M (2026)"| PVSC
  ESSEX -->|"CDBG $295k (Franklin Ave sidewalk)"| PW
  TTUCCIJR -->|"chairman 2015–May 2025 (former)"| PVSC
  TUCCI -.-|"brother"| TTUCCIJR
  TUCCI -->|"chairman (21 yrs)"| JIF
  BOC ---|"Nutley insured through JIF"| JIF
  SCARPELLI ---|"Exec. Secretary, County Mental Health Advisory Board"| ESSEX
  EVANS ---|"HUMC Foundation Board; HMH cancer center advisory board"| HMH
  DPWASST -.-|"BOE President"| BOE
  DCA -->|"budget, debt & audit oversight"| RF
  DOE -->|"State Monitor (May 6, 2024)"| BOE
  ELEC -->|"Ord. 3539 repealed local pay-to-play"| BOC
  PETRACCO -.->|"endorsed for Congress (Jan 2026)"| GILL
  EVANS -.->|"endorsed for Congress (Jan 2026)"| GILL
  T1 ~~~ T2
  T2 ~~~ T3A
  T3A ~~~ T3B
```

## Relationships in this layer

| ID | From | To | What | Grade | Evidence | Records |
|---|---|---|---|---|---|---|
| G21 | Salvatore Ferraro, Asst. Director of Public Works | Dept. of Public Works | Assistant Director of Public Works; named Public Works Manager by Res. 173-26 (July 7, 2026). | A | [nutleynj.org · 3edde37be48c42fe9bbe054f68d8bfe1.pdf](https://www.nutleynj.org/meetingfiles/98486/agendas/3edde37be48c42fe9bbe054f68d8bfe1.pdf) | 14, 417 |
| M03 | Dept. of Public Works | Passaic Valley Sewerage Commission | Water & Sewer Utility appropriation 'Passaic Valley Sewer Commission' $5,064,992.90 in 2026 (2025: $4,723,463.54). | A | [nutleynj.org · 2026-Introduced-Municipal-Budget.pdf](https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-Introduced-Municipal-Budget.pdf) | 139, 252 |
| M11 | Essex County | Dept. of Public Works | $295,000 federal Community Development Block Grant administered through Essex County for the Franklin Avenue sidewalk project. | A | [nutleynj.org · 22048](https://www.nutleynj.org/news/post/22048/) | 181, 318 |
| R01 | Thomas Tucci Jr. | Passaic Valley Sewerage Commission | Elected PVSC chairman Nov 2015 (Observer); PVSC agenda of Apr 17, 2025 lists him as Chairman; from the May 6, 2025 reorganization Brendan Murphy is Chairman (May 15, 2025 agenda), and he is no longer listed as a commissioner by June 12, 2025. | A | [nj.gov · 20250515.pdf](https://www.nj.gov/pvsc/home/public/agenda/pdf/20250515.pdf) | 139, 384 |
| R02 | Thomas Tucci Jr. | Comm. Mauro G. Tucci | The Observer (2015): 'brother of Nutley Township Councilman Dr. Mauro Tucci'. | C | [theobserver.com · nutleys-tucci-jr-to-chair-pvsc-board](https://www.theobserver.com/2015/11/24/nutleys-tucci-jr-to-chair-pvsc-board/) | 139 |
| R03 | Comm. Mauro G. Tucci | Suburban Metro Joint Insurance Fund | Official bio: Chairman of the Suburban Metro JIF for 21 years; it manages insurance for 13 municipal bodies including Nutley. | A | [nutleynj.org · commissioner-mauro-g-tucci](https://www.nutleynj.org/commissioner-mauro-g-tucci) | 455 |
| R04 | Board of Commissioners | Suburban Metro Joint Insurance Fund | Official bio states Nutley is one of the 13 member bodies. | A | [nutleynj.org · commissioner-mauro-g-tucci](https://www.nutleynj.org/commissioner-mauro-g-tucci) | 455 |
| R05 | Comm. Joseph P. Scarpelli | Essex County | Official bio: Executive Secretary to the Essex County Mental Health Advisory Board; former freeholder. | A | [nutleynj.org · commissioner-dr-joseph-p-scarpelli](https://www.nutleynj.org/commissioner-dr-joseph-p-scarpelli) | 456 |
| R06 | Deputy Mayor Thomas J. Evans | Hackensack Meridian Health / HMH School of Medicine | Official bio: current member of the Hackensack University Medical Center Foundation Board and the HMH John Theurer Cancer Center advisory board. The 2026 budget lists a PILOT for the 'Hackensack Meridian Med School' project at ON3 (9/29/2016-9/29/2046); the financial agreement (Ord. 3346) is with Kingsland Street Urban Renewal, LLC. | A | [nutleynj.org · commissioner-thomas-j-evans](https://www.nutleynj.org/commissioner-thomas-j-evans) | 2 |
| R07 | Salvatore Ferraro, Asst. Director of Public Works | Nutley Board of Education | School district site lists Salvatore Ferraro as Board of Education President; the Township DPW directory lists a Salvatore Ferraro as Assistant Director of Public Works. No document found states they are the same person (name match). | C | [nutleyschools.org · members](https://www.nutleyschools.org/district/boe/members) | 14, 417 |
| R08 | NJ DCA, Division of Local Government Services | Dept. of Revenue & Finance | Budgets are filed on DLGS forms (user-friendly budget, Sheet A). | A | [nutleynj.org · 2026-adopted-user-friendly-budget.pdf](https://www.nutleynj.org/media/Budget%20and%20Financial%20Documents/Budget/2026-adopted-user-friendly-budget.pdf) | 527-529 |
| R09 | NJ Department of Education | Nutley Board of Education | District notice: NJDOE assigned a State Monitor effective May 6, 2024, assuming fiscal control. | A | [nutleyschools.org · district-update-may-7th](https://www.nutleyschools.org/news/2024-05-07/district-update-may-7th) | 144, 270 |
| R10 | NJ pay-to-play law (P.L. 2023, c.30) / NJ ELEC | Board of Commissioners | Ord. 3539 (introduced by Comm. Evans Dec 19, 2023; adopted 2024) repealed Ord. 3403's stricter local limits, citing P.L. 2023, c.30. | A | [evogov.s3.us-west-2.amazonaws.com · 238.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/ordinances/238.pdf) | 170, 262 |
| R11 | Comm. Alphonse Petracco | Brendan Gill, Essex County Commissioner | Press release: Comms. Petracco and Evans endorse Essex County Commissioner Brendan Gill for Congress (NJ-11). | C | [insidernj.com · nutley-commissioners-alphonse-petracco-a](https://www.insidernj.com/press-release/nutley-commissioners-alphonse-petracco-and-thomas-j-evans-endorse-brendan-gill-for-congress-in-nj-11/) | 317 |
| R12 | Deputy Mayor Thomas J. Evans | Brendan Gill, Essex County Commissioner | Same press release; Gill's campaign announcement lists Thomas J. Evans as Nutley Democratic Chair. | C | [insidernj.com · nutley-commissioners-alphonse-petracco-a](https://www.insidernj.com/press-release/nutley-commissioners-alphonse-petracco-and-thomas-j-evans-endorse-brendan-gill-for-congress-in-nj-11/) | 317 |
