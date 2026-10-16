# Nutley, NJ — Core Government Connection Map

**Source analyzed:** `Nutley_Master_Knowledge_Document_1015.docx` (single file; 550 numbered records, Records #1–#550, 2019–2026).
Record numbers in brackets (e.g. `[#140]`) point back to that document. The companion spreadsheet uses different numbers for #1–#25 and #51–#75. Every edge below comes from a record in that file. Where the files contradict each other or the official record, the edge is drawn dashed. Where a spot-check of the cited source corrected the file (e.g. Thomas Tucci Jr. is Commissioner Tucci's brother, not his son), the map uses the corrected fact. Both cases are explained in §4, "Data integrity".

---

## 1. Data sources found

| Item | What it is | Records |
|---|---|---|
| Executive synthesis (§1) | Narrative summary of 9 "connection" clusters | — |
| Primary-source compendium, Parts 1–4 (§2–§5) | Elected officials, appointees, employees, vendors, budget lines, ordinances | #1–#210 |
| Phase 8–10 expansions (§6–§8) | Lawsuits, ARPA, no-bid contracts, staff rosters, NJELEC / pay-to-play | #211–#325 |
| Phase 11–12 (§9–§10) | Additional BoC actions, 777 Bloomfield deal, Cedar Grove / PVSC, court dockets, OPRA/charter-reform playbook | #326–#415 |
| Phase 13–14 (§11–§12) | Nonprofits, civic clubs, Chamber, unions, senior housing, land-use hearings | #416–#515 |
| §13 | The document's own Mermaid map, parcel matrix, DCA/ELEC table | #516–#550 |

Underlying citations are mostly Township records (nutleynj.org — ~630 links; evogov meeting files — ~210), plus NJELEC, BOE, OpenPayrolls, court opinions and local press. The document also references a companion Google Sheet that was **not** provided.

**What I excluded from the map, and why:** rank-and-file employee family relationships (§1 items 3–8, #25–#59), nonprofit/civic club memberships (#416–#515), and litigation (#211–#225, #394–#400). These are not primary operational, financial, or legislative relationships, and including them would recreate the tangle you asked to avoid. They can be added as a separate overlay if wanted.

---

## 2. Connection map

Legend: **arrow** = appointment or money/contract flow · **solid line** = documented two-way or oversight relationship · **dashed line** = disputed claim: the files contradict each other or the official record (see §4). Record numbers in labels point to the source document.

```mermaid
graph TD

  %% ===================== TIER 1 =====================
  subgraph T1["TIER 1 — Board of Commissioners (Walsh Act) & Departments"]
    BOC["Board of Commissioners<br/>5 votes: ordinances · contracts · PILOTs · bonds"]
    PAH["Public Affairs & Health<br/>Mayor John V. Kelly III [#1]"]
    RF["Revenue & Finance<br/>Dep. Mayor Thomas J. Evans [#3]<br/>Assessor · Collector · Purchasing · Code Enf."]
    PS["Public Safety<br/>Comm. Alphonse Petracco [#5]<br/>Police · Fire"]
    PW["Public Works<br/>Comm. Joseph P. Scarpelli [#4]<br/>Roads · Water & Sewer Utility"]
    PPP["Parks & Public Property<br/>Comm. Mauro G. Tucci [#2]<br/>Parks · Buildings · IT"]
  end

  %% ===================== TIER 2 =====================
  subgraph T2["TIER 2 — Local Boards, Agencies & Professional Services"]
    PB["Planning Board<br/>[#17–19, #76–82]"]
    ZBA["Zoning Board of Adjustment<br/>[#83–88]"]
    LIB["Library Board<br/>~$2.0M levy [#253]"]
    STC["Shade Tree Committee<br/>[#171]"]
    ONE["One Nutley Committee<br/>Township–BOE [#453]"]
    BOE["Board of Education<br/>(separately elected)"]
    LAW["Redevelopment counsel<br/>Inglesino Taylor [#60, #112–115]"]
    ENG["Municipal engineer<br/>Pennoni [#64, #127]"]
    INS["Insurance broker<br/>Alamo Insurance [#61]"]
  end

  %% ===================== TIER 3 =====================
  subgraph T3S["TIER 3a — State, County & Regional Overlaps"]
    PVSC["Passaic Valley Sewerage Comm.<br/>Chair 2015–24: Thomas Tucci Jr."]
    ESSEX["Essex County"]
    DCA["NJ DCA / DLGS"]
    ELEC["NJ ELEC / pay-to-play law"]
    DOE["NJ Dept. of Education"]
  end

  subgraph T3C["TIER 3b — Key Commercial / Property Stakeholders"]
    ON3["ON3 campus — Prism Capital<br/>~$14.8M/yr PILOTs [#151–153]"]
    B777["777–789 Bloomfield Ave / 413 Kingsland<br/>777 Nutley LLC & 413 Nutley LLC [#140]"]
    DIA["35 Evergreen Ave<br/>Diamond Springs [#495]"]
    DH["Dassa-Haines Architects<br/>[#118–120]"]
    GAB["Gabriele Roofing<br/>[#46, #215]"]
  end

  %% ---------- Tier 1: structure ----------
  BOC --- PAH & RF & PS & PW & PPP

  %% ---------- Appointments (Tier 1 → Tier 2) ----------
  PAH -->|"appoints Class IV + holds Class I seat"| PB
  PW -->|"Class III seat"| PB
  BOC -->|"appoints [#6]"| ZBA
  PAH -->|"appoints trustees"| LIB
  PPP -->|"sole appointer, Ord. 3547"| STC
  BOC -->|"non-fair-and-open contracts"| LAW
  BOC -->|"annual appointment"| ENG
  BOC -->|"annual broker appointment [#61]"| INS
  RF -->|"Evans leads"| ONE
  ONE -->|"capital projects (PILOT $ + state aid)"| BOE
  RF ---|"collects $220k/yr lease [#145]"| BOE
  LAW ---|"also BOE counsel [#271]"| BOE

  %% ---------- Financial / property (Tier 1 → Tier 3b) ----------
  RF ---|"PILOT ordinances ↔ PILOT payments [#388, #537]"| ON3
  BOC -->|"$9.8M bond purchase; Tucci abstained [#140, #345]"| B777
  PB ---|"Aug 2025 subdivision / site plan [#142]"| B777
  RF -->|"30-yr PILOT, Ord. 3562 [#389]"| DIA
  B777 -.-|"shared owners Grogan & Canella [#541]"| DIA
  PPP -->|"no-bid architecture, 2026"| DH
  DH ---|"applicant's architect [#539]"| B777
  PPP -->|"$395k emergency roof, Res. 58-26 [#215]"| GAB

  %% ---------- Regional / state (Tier 1–2 → Tier 3a) ----------
  PW -->|"annual sewer charge [#139, #252]"| PVSC
  PPP ---|"brother chairs PVSC [#139, #384]"| PVSC
  PAH -.-|"PVSC post claimed [#261] — not in Mayor's official bio"| PVSC
  PW ---|"receives CDBG grant [#318]"| ESSEX
  PW -.-|"county DPW job claimed for Scarpelli [#318] — files disagree"| ESSEX
  RF ---|"budget / debt / audit filings [#527–529]"| DCA
  RF ---|"Ord. 3539 repealed local pay-to-play [#170]"| ELEC
  BOE ---|"state fiscal monitor, May 2024 [#144]"| DOE
```

---

## 3. Summary — power dynamics, reporting lines & money flows

**1. Walsh Act concentration of power.** Nutley's five commissioners act as both the legislature and the executives of their own departments [#1–#5, #342]. No manager or separately elected mayor sits between a department and the board, so each department "reports" to the same person who votes on its budget and contracts. Appointment power is split. The Mayor fills the Planning Board's citizen (Class IV) seats and the Library Board. The full board appoints the Zoning Board and awards professional contracts. Commissioner Tucci alone appoints the Shade Tree Committee under Ord. 3547 [#171]. The Planning Board also seats two commissioners directly, the Mayor (Class I) and Scarpelli (Class III).

**2. Revenue & Finance is the financial hub.** One department (Evans) holds the tax assessor, tax collector, purchasing/QPA and code enforcement functions [#3, #363]. It sponsors the PILOT ordinances, bond ordinances, the budget and the 2024 repeal of Nutley's local pay-to-play ordinance (Ord. 3539) [#170]. Most money flows in the map pass through this node.

**3. The ON3 PILOT pipeline.** ON3 redevelopment PILOTs bring in about $14.8M/yr (2026) [#151–#153]. Under NJ PILOT rules that money goes to the municipal budget, not the school tax levy [#537]. The file links this to the school district's ~$7M deficit and the May 2024 state monitor [#144, #270]. That causal link is the document's own inference. The Township's One Nutley release (Post #23287) says PILOT revenue funds school *capital* projects.

**4. The 777 Bloomfield Ave transaction.** This is the clearest place where a family relationship and a public contract meet. The Township bonded $9.8M to buy the property. #140 names the sellers as 777 Nutley LLC / 413 Nutley LLC, but other records name a different company, 777 Partners LLC (see §4). Commissioner Tucci's brother Gerard holds 25% of 777 Nutley LLC, which I confirmed from the Planning Board disclosure. Commissioner Tucci abstained [#345]. The building now houses the BOE and its Early Development Center, and the BOE pays the Township rent ($220k/yr in the 2026 budget per #145; $200k elsewhere). Two of Gerard Tucci's co-owners also control the Diamond Springs project, which received a 30-year PILOT [#389, #495, #541].

**5. Regional overlaps.** Nutley's sewer utility pays PVSC every year. Thomas Tucci Jr., Commissioner Tucci's brother, chaired PVSC from 2015 to 2024 [#139, #384]. The file also links commissioners to Essex County jobs and endorsements [#317, #318], but contradicts itself on who held which post (§4).

**6. Professional-services contracting.** The board awards recurring non-fair-and-open legal, engineering, insurance and architecture contracts [#60–#75, #112–#130]. One overlap stands out: the redevelopment counsel also represents the BOE [#271].

---

## 4. Data integrity — read before relying on the map

I spot-checked a few core claims against their cited sources. The file has errors and internal contradictions.

| Issue | Detail | Status |
|---|---|---|
| **Thomas Tucci Jr.'s relationship** | #139 and #140 say *brother* of Mauro Tucci; #261, #363, #381 and §13 say *son*, and build "father/uncle on PVSC payroll" claims on that. | The cited Observer article (2015) says **brother**. The "son" records and claims built on them are wrong. |
| **"Avoiding a costly referendum"** | §13 and #219 say the $9.8M bond was used to avoid a referendum on the purchase. | Township Post #23287 says the avoided referendum was a proposed **$70–80M middle-school** referendum. The document misreads it. |
| **777 Nutley LLC ownership** | Grogan, G. Tucci, Gambino, Canella at 25% each. | **Confirmed** (Planning Board application PB-25-00008, file 19003.pdf). The same form lists the parcel as **Block 2304, Lot 18**, not Block 3100 as §13 says. |
| **Mayor Kelly's employer** | Word #61 says he is a VP at Alamo Insurance (the Township's broker) and abstains on its contract; #261 says he is a PVSC VP at $155k+. | **Not supported.** His official Township bio and his Norris McLaughlin profile (cited in spreadsheet #1) describe an attorney at that law firm and an Army National Guard officer. Neither mentions Alamo or PVSC. Both Alamo resolution links (Res. 354-24, 61-26) return 404. The spreadsheet doesn't carry the Alamo claim. The map's earlier "Mayor is VP, abstains" label has been removed. |
| Essex County job | #318 says Scarpelli works for the Essex County DPW. The Word doc's #358 attributes the same $75.5k to Mayor Kelly; the spreadsheet's #358 says Scarpelli. | Unverified |
| PVSC posts | Mauro Tucci's PVSC pay is given as both $159k and $69.6k. | Unresolved |
| **Who sold 777 Bloomfield** | #140 names 777 Nutley LLC / 413 Nutley LLC. #303 and #345 name 777 Partners LLC (Frank & Rossa Tucci). Spreadsheet #219 calls 777 Partners "Gerard Tucci's LLC". | Unresolved. Needs the deed or closing statement. |
| Tax assessor | Word #21 names George Librizzi as assessor. Spreadsheet #60 names Edmund B. Brown as assessor and Librizzi as *former* assessor. | Unresolved |
| NJELEC Form L-2 link | The cited elec.nj.gov L-2 "PDF" returns a 212-byte placeholder, not a filing. | Re-source |
| Record numbering | The spreadsheet's #1–#25 and #51–#75 are different records from the Word doc's. This map cites the **Word doc** numbering. | See the mapping plan |
| PVSC annual charge | $2,681,500 (§13), $2,860,000 (#252), $5,064,992.90 (#139). These may be different budget lines (sewer charge vs. total utility payment). | Unresolved |
| BOE lease | $200k/yr (§13) vs. $220k/yr (#145, citing a budget sheet). | Map uses $220k |
| Ord. 3566 link | The nutleynj.org DocumentCenter link returned HTTP 404 on 2026-10-16. | Re-source |
| Record count | The title says "210-Record Edition"; the body holds 550 records. | Cosmetic |

**On framing:** the source document uses conclusory terms such as "cartel," "captured boards," "unlawful," "abuse of power" and "corruption." The map and summary use neutral descriptions of documented actions instead. Legal conclusions in the file (e.g. a Municipal Land Use Law Class IV violation in #31) are the document's assertions and have not been established by a court or regulator.
