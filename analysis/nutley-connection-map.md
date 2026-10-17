# Nutley, NJ — Connection Map (start here)

A map of Nutley's local government and the entities around it, built from the investigation's **550-record spreadsheet** (*Source of Truth, 550-record edition*). Each line was checked against the official document it relies on before being kept.

- **90 relationships** among **61 entities**, each graded: **82 A** (confirmed in an official document) and **8 C** (press report, a firm's or group's own web page, or strongly implied by official records).
- **30 claims** from the source files were flagged in the first pass. An Oct 17, 2026 re-check against every Township meeting file 2019–2026 confirmed 2 of them (Commissioner Tucci's abstention; the Township Attorney's firm), found 1 supported at grade C but outside the map's rules, and upheld or sharpened the other 27. See [verification-report.md](verification-report.md).
- Record numbers in brackets are the spreadsheet's. `data/id-crosswalk.csv` maps them to the Word document's numbers.
- Officials, board members, vendors and parties to Township deals are named. Rank-and-file employees are shown by job title.

**Detailed layers:** [1 Governance](maps/1-governance.md) · [2 Money](maps/2-money.md) · [3 Property](maps/3-property.md) · [4 Regional & state](maps/4-regional.md) · [5 Family ties](maps/5-family.md) · [6 Pay-to-play & contracts](maps/6-campaign-finance.md) · [7 Timeline](maps/7-timeline.md). An interactive version of all layers is in [explorer.html](explorer.html).

## Overview diagram

Arrows show authority or money moving one way. Plain lines show membership or family ties. Dashed lines are grade C.

<!-- overview:start -->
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
<!-- overview:end -->

## Summary: power, reporting lines and money

**1. A five-person government that is also its own executive.** Under the Walsh Act, each commissioner runs a department *and* votes on that department's budget and contracts. There's no manager in between [G01–G10].
- **Appointment powers are split.** The Mayor fills the Planning Board's Class I seat (through a designee), its Class II and IV seats, and the library trustees [G24, G28]. The Board as a whole appoints the Zoning Board [G27].
- **Commissioner Tucci alone appoints the Shade Tree Committee,** under Ord. 3547, which he introduced in 2024 [G30].
- **Two commissioners also sit on the Planning Board:** Mayor Kelly and Commissioner Scarpelli are listed there as Class III members [G25, G26].

**2. Revenue & Finance is the financial hub.** Commissioner Evans' department holds the CFO, Tax Assessor, Tax Collector, Purchasing (QPA) and the Construction & Zoning Official [G13–G17].
- He introduced the 2024 repeal of Nutley's stricter local pay-to-play ordinance (Ord. 3539) [R10].
- He introduced the $9.8M purchase of 777–789 Bloomfield Ave (Ord. 3575) [M04].
- He led the One Nutley school-capital initiative [G31].

**3. PILOTs: real, but far smaller than the files claim.** The state's user-friendly budget form shows **$2.96M** in PILOT billings for 2025 [M01, M14]:

| Project | 2025 PILOT billed |
|---|---|
| 100 Metro Blvd | $1.25M |
| 200 Metro Blvd | $1.28M |
| HMH medical school | $0.39M |
| Two small non-ON3 projects | $0.05M |

- Full taxation would have produced $4.47M.
- PILOT money goes into the municipal budget, not the school tax levy. The Township says PILOT revenue pays for school *capital* projects through One Nutley [G31, G32].
- The files' **$14.81M/yr** figure has no supporting document.

**4. The 777 Bloomfield Ave purchase.** This is the clearest point where a family tie and a public deal meet.
- **The deal:** Ord. 3575 commits **$9.8M** to 777 Nutley, LLC and 413 Nutley, LLC as an installment purchase that includes the sellers renovating the building to Township specifications [M04].
- **Who owns the seller:** Gerard Tucci, Commissioner Tucci's brother, owns 25% of 777 Nutley, LLC [P01, F01]. On Aug 27, 2025 he represented the owners when the Planning Board approved the subdivision "to ensure that timelines were met for the completion of the sale" [P07, P08].
- **The Commissioner's vote:** the Jan 7, 2025 verbatim minutes record Commissioner Tucci answering "Abstain" on Ord. 3574 (the $9.8M appropriation and $8M bond ordinance), Ord. 3575 and Res. 1-25. Ord. 3575's own vote table shows 4 yes and 1 not voting [F02, M15]. On Sept 16, 2025 he said on the record that his brother is one of the investors [F01].
- **Payments:** the bill lists show $9.03M paid to 777 Nutley, LLC between Jan 21 and Sept 2, 2025 [F02].
- **Today:** the building houses the BOE offices and the Early Development Center, and the BOE pays the Township a **$220,000** lease (2026 budget) [M02, P10].
- **Diamond Springs:** Robert Grogan, one of the four 777 Nutley owners, owns 75% of the Diamond Springs applicant. The 25% owner is listed as "John Canolla" at the same P.O. box as 777 Nutley's co-owner John Canella; that they are the same person is inferred (grade C). The redeveloper received a long-term PILOT agreement (Ord. 3562, 2024), later assigned to a buyer (Ord. 3576) [P11, P12, M13].

**5. Decisions that touched officials' relatives (documented only)** [layer 5]:
- **Commissioner Tucci's brother:** Res. 43-26, in Commissioner Tucci's own agenda section, sold a surplus 2020 Can-Am to his brother Gerard on a $200 bid [F03].
- **Commissioner Scarpelli's son:** Salvatore Scarpelli works in the Township IT office and was given a 2025–2029 library trustee seat. Commissioner Scarpelli's official bio lists a son Salvatore, and a parent group's bio of Salvatore states he is the Commissioner's son (grade C) [F04–F06]. The files' claim of a second son working in DPW is contradicted by that bio and by the Commissioner's own remarks in the May 17, 2022 minutes, which name his three children.
- **Commissioner Evans' late wife:** Yolanda Perrotta Evans served as Zoning Board counsel, per his official bio [F07, F08].
- **The Berry Sr./Jr. sick-day transfer:** a Board resolution moved 10 sick days from the Construction Official (Sr.) to a DPW employee (Jr.). It's a routine benefit and is shown for completeness [F09, F10].

**6. Regional and outside roles:**
- **PVSC:** Thomas Tucci Jr., Commissioner Tucci's brother, chaired PVSC from 2015 until its May 2025 reorganization. Nutley's sewer utility pays PVSC **$5.06M** (2026) [R01, R02, M03].
- **Insurance pool:** Commissioner Tucci has chaired for 21 years the Suburban Metro Joint Insurance Fund, which insures Nutley [R03, R04].
- **Hackensack Meridian:** Commissioner Evans sits on the HUMC Foundation board, while HMH pays a PILOT for its ON3 medical school [R06, M14].
- **School board:** the Board of Education's president has the same name as the Township's Assistant Director of Public Works. No document found states they are the same person (grade C) [R07, G21].

**7. Contracts without competitive bidding, and pay-to-play.** Since the 2024 repeal, the Township's non-fair-and-open contracts come under state rules only [R10]. Examples:
- Inglesino Taylor: ≤ $95k plus other awards
- Pennoni: ≤ $165k
- Dassa-Haines: ≥ $58k
- Millennium Strategies: $43.2k
- Bruno and Ferraro: $15k a year for outside litigation. The Township Attorney is a partner in the firm, per the firm's own web page (grade C) [M10, G35]
- Gabriele: ≤ $395k emergency roof contract

Whether these vendors gave to Nutley or Essex County campaigns needs NJ ELEC records. See [campaign-finance-request.md](campaign-finance-request.md).

## Biggest corrections to the source files

The full list of 30 is in [verification-report.md](verification-report.md).

1. **Thomas Tucci Jr. is the Commissioner's brother, not his son.**
2. **Mayor Kelly is not documented as a PVSC or Alamo Insurance executive.** His official bio and his law firm describe him as an attorney.
3. **PILOTs are about $3M a year, not $14.8M.**
4. **The PVSC charge is $5.06M (2026), not $2.68M.**
5. **"Frank Tucci, ZBA vice chair and third brother" is not supported.** The roster lists another vice chair, and he isn't among the siblings listed in 2021.
6. **The 777 approval vote:** Mayor Kelly and Ms. Rempusheski were excused, not "yes" votes.
