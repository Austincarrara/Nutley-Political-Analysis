# Layer 6: Pay-to-play rules, political roles & contracts awarded without competitive bidding

Donation records from NJ ELEC are not yet in the dataset (see campaign-finance-request.md). This layer shows the rule change, the documented political roles, and the non-fair-and-open contracts whose vendors' donations need checking.

**Reading the diagram:** an arrow means authority or money flowing one way (appoints, pays, awards, owns); a plain line means membership, service or a family tie. A **solid** line is grade A or B; a **dashed** line is grade C. "(pending)" marks grade B. Grades: **A** = confirmed in an official document; **B** = official record exists but this specific point is not confirmed; **C** = press report, or strongly implied by official records. Record numbers are the spreadsheet's (Source of Truth, 550-record edition).

```mermaid
---
config:
  layout: elk
---
graph TD
  subgraph T1["Tier 1 · Board of Commissioners & departments"]
    BOC["Board of Commissioners"]
    PPP["Dept. of Parks & Public Property"]
    RF["Dept. of Revenue & Finance"]
    PETRACCO["Comm. Alphonse Petracco"]
    EVANS["Deputy Mayor Thomas J. Evans"]
  end
  subgraph T2["Tier 2 · Local boards, agencies & professionals"]
    INGLESINO["Inglesino Taylor, LLC"]
    PENNONI["Pennoni Associates"]
  end
  subgraph T3A["Tier 3 · State, county & regional"]
    ELEC["NJ pay-to-play law (P.L. 2023, c.30) / NJ ELEC"]
    GILL["Brendan Gill, Essex County Commissioner"]
  end
  subgraph T3B["Tier 3 · Commercial & property stakeholders"]
    GABRIELE["Gabriele Roofing & Siding, Inc."]
    DASSA["Dassa-Haines Architectural Group"]
    MILLENNIUM["Millennium Strategies, LLC"]
    BRUNOFERRARO["The Law Firm of Bruno and Ferraro"]
  end
  BOC -->|"special development counsel ≤$95k (2026)"| INGLESINO
  BOC -->|"engineering consultant ≤$165k (2026)"| PENNONI
  PPP -->|"emergency roofs ≤$395k (Res. 58-26)"| GABRIELE
  PPP -->|"fire-station architecture ≥$58k"| DASSA
  RF -->|"grant consulting $43.2k (2026)"| MILLENNIUM
  BOC -->|"outside litigation ≤$15k"| BRUNOFERRARO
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
| G33 | Board of Commissioners | Inglesino Taylor, LLC | Res. 361-25: special development counsel, 2026, not to exceed $95,000. Also Res. 300-25 (affordable housing, ≤$15,000) and change orders (Res. 246-25 $25,000; Res. 52-26 $17,799.58). | A | [nutleynj.org · 2025 December 17th Contracts Awarded.pdf](https://www.nutleynj.org/media/Public%20Notices/2025/2025%20December%2017th%20Contracts%20Awarded.pdf) | 112-115 |
| G34 | Board of Commissioners | Pennoni Associates | Res. 95-26: amended non-fair-and-open contract, engineering consultant, 2026, not to exceed $165,000; its engineer is listed as Municipal Engineer. | A | [evogov.s3.us-west-2.amazonaws.com · d1bbbc08c47e4aad98576e1f196e4010.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/agendas/d1bbbc08c47e4aad98576e1f196e4010.pdf) | 127 |
| M06 | Dept. of Parks & Public Property | Gabriele Roofing & Siding, Inc. | Res. 58-26, on Comm. Tucci's agenda section: emergency contract for roof replacement at the DPW Garage and Town Hall, not to exceed $395,000, subject to Ord. 3609. | A | [evogov.s3.us-west-2.amazonaws.com · 37089.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/agendas/37089.pdf) | 46, 215 |
| M08 | Dept. of Parks & Public Property | Dassa-Haines Architectural Group | Non-fair-and-open architecture contracts: Res. 265-25 ($19,750, Fire HQ bunk area), Res. 54-26 ($10,900, Station 2; on Comm. Tucci's agenda section), Res. 123-26 ($27,700, 119 Chestnut St bathrooms/dormitory); plus extension Res. 131-26 and field-house award Res. 245-26. | A | [nutleynj.org · contracts-awarded-and-extended---5-19-26](https://www.nutleynj.org/media/Public%20Notices/2026/Contracts%20and%20Change%20Orders%20Awarded/contracts-awarded-and-extended---5-19-26.pdf) | 118-120, 282 |
| M09 | Dept. of Revenue & Finance | Millennium Strategies, LLC | Revenue & Finance non-fair-and-open contract, $3,600/month, not to exceed $43,200 for 2026. | A | [evogov.s3.us-west-2.amazonaws.com · 1443.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/resolution/1443.pdf) | 123, 276 |
| M10 | Board of Commissioners | The Law Firm of Bruno and Ferraro | Res. 283-25: outside litigation counsel Oct 15, 2025-Oct 14, 2026, not to exceed $15,000. | A | [nutleynj.org · 2025 Contracts Awarded Reso 277-25 279-2](https://www.nutleynj.org/media/Public%20Notices/2025/2025%20Contracts%20Awarded%20Reso%20277-25%20279-25%20280-25%20282-25%20283-25.pdf) | 107, 277 |
| R10 | NJ pay-to-play law (P.L. 2023, c.30) / NJ ELEC | Board of Commissioners | Ord. 3539 (introduced by Comm. Evans Dec 19, 2023; adopted 2024) repealed Ord. 3403's stricter local limits, citing P.L. 2023, c.30. | A | [evogov.s3.us-west-2.amazonaws.com · 238.pdf](https://evogov.s3.us-west-2.amazonaws.com/meetings/20/ordinances/238.pdf) | 170, 262 |
| R11 | Comm. Alphonse Petracco | Brendan Gill, Essex County Commissioner | Press release: Comms. Petracco and Evans endorse Essex County Commissioner Brendan Gill for Congress (NJ-11). | C | [insidernj.com · nutley-commissioners-alphonse-petracco-a](https://www.insidernj.com/press-release/nutley-commissioners-alphonse-petracco-and-thomas-j-evans-endorse-brendan-gill-for-congress-in-nj-11/) | 317 |
| R12 | Deputy Mayor Thomas J. Evans | Brendan Gill, Essex County Commissioner | Same press release; Gill's campaign announcement lists Thomas J. Evans as Nutley Democratic Chair. | C | [insidernj.com · nutley-commissioners-alphonse-petracco-a](https://www.insidernj.com/press-release/nutley-commissioners-alphonse-petracco-and-thomas-j-evans-endorse-brendan-gill-for-congress-in-nj-11/) | 317 |
