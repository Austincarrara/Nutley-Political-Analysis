# Mapping Plan — Nutley Connection Network

Status: **built** (Oct 16, 2026). All five decisions were approved as recommended. Phases 1–3 and 5 are done. Phase 4 (campaign finance) waits on NJ ELEC exports; see `campaign-finance-request.md`. The results are in `analysis/README.md`.

**Superseded for the next stage:** the plan for the finished site (branches map, filters, detail pages) is [site-plan.md](site-plan.md).

---

## 1. What the four source files are

| File | What it actually contains | Role in the mapping |
|---|---|---|
| **Master Investigation & Source of Truth — 550-Record Edition** (.xlsx) | One sheet, 550 records × 12 columns: record #, category, primary entity, status, appointing authority / connection, counterparty, action, amount, date, Res./Ord., primary URL, secondary URL. 300 records carry a dollar figure. 1,100 citation cells point to **390 unique URLs**. | **Backbone.** Structured, one row per record, and every row cites sources. |
| **Master Knowledge Document** (.docx, received earlier) | Narrative and table version of the same 550 records, plus its own Mermaid map. | Cross-reference only. Its record numbers differ from the spreadsheet's for **#1–#25 and #51–#75**; elsewhere about 95% align. |
| **4-Tier Patronage Network & 18-Family Matrix** (.docx) | A visual summary: Tier 1 regional authorities → Tier 2 five commissioners → Tier 3 an 18-family × department matrix → Tier 4 money loops. | Presentation idea only. **No new primary data.** |
| **18-Family Patronage & NJELEC Campaign Finance Matrix** (.docx) | Export of an interactive chart page: the same tiers, color-coded line types (family / money / boards / regional), 2020 vs 2024 vote totals, statewide NJELEC statistics, the pay-to-play repeal. | Presentation idea only. **Contains no contribution records** (no donor → committee → amount → date), so it can't support a campaign-finance map yet. |

---

## 2. What the files mean for the mapping

**Use the spreadsheet as the single source, and treat the three documents as earlier drafts of how to present it.** The two visual documents have useful layout ideas: the tier layout, and separate line styles for family, money, boards and regional links. They also repeat claims that are contradicted by primary sources.

### Accuracy problems to fix before anything is mapped

| Problem | Evidence |
|---|---|
| Thomas Tucci Jr. is called Commissioner Tucci's **son** in 9 spreadsheet records (#309, #310, #316, #325, #358, #363, #381, #382, #414) and in both visual docs. | The cited Observer article (2015) says **brother**, and spreadsheet #5 and #139 also say brother. |
| Mayor Kelly is said to be a **PVSC VP ($155k+)** and, in the Word doc, an **Alamo Insurance VP** who abstains on that firm's Township contract. | His official Township bio and law-firm profile describe an **attorney at Norris McLaughlin** and an Army National Guard officer, with no mention of PVSC or Alamo. Both Alamo resolution links return 404. **I've removed this edge from the committed map.** |
| Who sold 777 Bloomfield Ave: **777 Nutley LLC** (Gerard Tucci + 3 partners) or **777 Partners LLC** (Frank & Rossa Tucci)? | Records disagree, and #219 merges the two. The Planning Board disclosure confirms only 777 Nutley LLC's owners. The deed or closing statement would settle it. |
| Tax assessor: Librizzi (Word #21) vs. Edmund B. Brown, with Librizzi as former (spreadsheet #60). | Conflict between the files. |
| "Avoided a costly referendum" is read as referring to the $9.8M purchase. | The Township release refers to a proposed **$70–80M middle-school** referendum. |
| NJELEC Form L-2 ("Scarpelli registered Millennium Strategies"). | The cited link returns a 212-byte placeholder, not a filing. |
| **Family links rest mostly on surnames.** In 19 of the 33 "Family Network" rows (#29–#30, #37, #40–#51, #53–#55, #442), no relationship is stated at all. | The sources cited for family rows are staff directories, payroll listings, or the researcher's own Google Sheet (cited by 14 records). Those sources show employment, not family relationships. |
| Citations are often generic. | The most-cited URLs are the 2026 budget PDFs (69 cites) and department directory pages, which can't confirm specific claims such as kinship or motive. |

---

## 3. Proposed approach: one dataset, several small maps

A single diagram of 550 records would be unreadable. Instead:

1. Turn the spreadsheet into a clean **list of entities** and a **list of relationships**.
2. Grade every relationship by evidence.
3. Generate **small, focused maps** (layers) from that one dataset, each with a filter on evidence grade.

### 3.1 Data model

**`entities.csv`**: `entity_id, name, type, tier, roles, public_role`
- `type`: person · office · department · board · agency · company/LLC · parcel · committee
- `public_role`: elected official · appointee · department head · employee · vendor · private individual. This drives what the maps display (see decision 2).

**`relationships.csv`**: `rel_id, source, target, rel_type, amount, date, authority (Res./Ord.), records (spreadsheet + Word IDs), source_url, evidence_grade, conflict_note`

Relationship types, a fixed list instead of the spreadsheet's 536 free-text categories:

| `rel_type` | Example |
|---|---|
| `heads` | Commissioner → department |
| `appoints` | Mayor → Planning Board seat; Board → Zoning Board member |
| `employs / supervises` | Department → position |
| `member_of / chairs` | Person → board or agency |
| `contracts_with` | Township → vendor ($, Res. #) |
| `pays` | Township → PVSC; BOE → Township (lease); developer → Township (PILOT) |
| `owns` | Person → LLC → parcel |
| `transacts` | LLC → Township (sale, $9.8M) |
| `regulates / oversees` | NJ DCA → Township; NJ DOE → BOE |
| `sponsors` | Commissioner → ordinance/resolution |
| `related_to` | Kinship. **Gated:** only documented relationships (see 3.2). |
| `donates_to` | Vendor → campaign/party committee (Phase 4 data) |

Many spreadsheet rows bundle several people or facts in one cell. A script will propose candidate relationships, and I'll review them by hand, one layer at a time, rather than trusting automatic parsing.

**Stable IDs:** a crosswalk table maps spreadsheet ↔ Word-doc record numbers, and all maps cite the spreadsheet numbering.

### 3.2 Evidence grades

| Grade | Meaning | Shown on maps? |
|---|---|---|
| **A** | Confirmed in an official primary document I opened (resolution, ordinance, minutes, budget, filing, court record) | Yes, solid |
| **B** | The cited official document exists, but the specific claim wasn't found in it yet (or it's a scanned PDF pending review) | Yes, marked "pending" |
| **C** | Press or secondary source only | Yes, dashed |
| **D** | Inference: shared surname, timing, a "connection that helped" narrative, or a circular source (the researcher's own sheet) | **No.** Kept in a research queue. |
| **X** | Contradicted by a primary source | No, logged in a conflicts table |

### 3.3 Map layers

Each layer is a Mermaid diagram of about 25 nodes or fewer, generated from the dataset.

| # | Layer | Shows | Main data |
|---|---|---|---|
| 1 | **Governance & appointments** | Board of Commissioners → departments → boards; who appoints whom | Already drafted (`nutley-connection-map.md`), to be regenerated from the dataset |
| 2 | **Money flows** | PILOTs, bonds, BOE lease, PVSC charges, contracts ≥ $50k, with amounts and dates | 300 records with $ figures; 2026 budget |
| 3 | **Property & redevelopment chains** | One chain per site: parcel → owning LLC → its members → Township action (purchase, PILOT, approval) → professionals involved. Sites: 777 Bloomfield/413 Kingsland, ON3, 35 Evergreen, Block 3100/Franklin Ave | #140–#156, #516–#526, #539–#546 |
| 4 | **Outside public roles** | Officials' posts at PVSC, Essex County, other towns and school districts. Grade A/B only. | #139, #261, #318, #358, #381–#385 |
| 5 | **Family & employment overlaps** | Only **documented** relationships, and only where an official's decision touches a relative: appointed, hired, supervised, voted on, or awarded a contract to them | 33 family-network rows, after verification |
| 6 | **Campaign finance ↔ contracts** | Vendor → committee donations ($, date) next to the same vendor's Township contracts ($, date) | **New data needed from NJELEC** (Phase 4) |
| 7 | **Timeline** | Key dated events on one axis, e.g. 2019 Block 3100 study → 2020 parcel purchase → Jan 2024 pay-to-play repeal → May 2024 election → Jan 2025 purchase ordinance → Aug 2025 approval → 2026 BOE lease | Makes the documents' timing-based claims checkable |

**Formats:** Mermaid for the repo, since GitHub renders it. Optionally also one interactive explorer page with all layers, filters for layer and evidence grade, and a click-through from each line to its source document.

---

## 4. Work plan

| Phase | Work | Output |
|---|---|---|
| **1. Dataset** | Script reads the spreadsheet → candidate entities and relationships; crosswalk of record IDs; hand review | `entities.csv`, `relationships.csv`, `id-crosswalk.csv` |
| **2. Verification** | Script fetches the 390 unique URLs and checks that each resolves to a real file and contains the record's key terms (names, $ amounts, Res./Ord. numbers). Scanned PDFs are reviewed visually. Priority: (1) claims of family ties or misconduct, (2) headline dollar figures, (3) the rest. | Evidence grade on every relationship; `verification-report.md`; conflicts table |
| **3. Layers 1–5 and 7** | Generate each layer from graded data; review each with you before moving on | One Mermaid file per layer, plus a summary |
| **4. Campaign finance** | Pull NJELEC records: Nutley candidate committees (2020 and 2024 cycles); Business Entity (Form BE) disclosures for the Township's non-fair-and-open vendors; Essex County party committee receipts from those vendors. elec.nj.gov is reachable from this environment. If its search forms can't be scripted, you may need to export CSVs from ELEC's contribution search. | Layer 6 |
| **5. Explorer (optional)** | Single interactive page with all layers | Private page or HTML file |

**Language rule for all outputs:** describe documented actions such as "awarded," "appointed," "abstained" or "sold." Don't put conclusions like "cartel," "captured," "unlawful" or "corruption" on the maps.

**Source files stay out of the repo** unless you add them. The scripts take file paths as arguments.

---

## 5. Decisions needed before Phase 1

1. **Family layer scope.** Recommended: only documented relationships where an official's decision touches the relative. Alternatives: all documented relationships; or also show surname-only matches, flagged (not recommended — it would put unproven claims about named people on the map).
2. **Rank-and-file employees: names or role titles?** Recommended: names for elected officials, department heads, board members and vendors; role titles (e.g. "DPW water operator") for rank-and-file staff.
3. **Campaign finance:** which cycles and committees to pull (recommended: 2020 and 2024 municipal, plus Essex County party committees 2023–2026).
4. **Output:** Mermaid in the repo only, or also the interactive explorer.
5. **Canonical numbering:** use the spreadsheet's record numbers (recommended).
