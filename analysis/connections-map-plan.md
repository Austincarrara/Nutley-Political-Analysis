# Connections map plan: how to show residents how Nutley is run, where the money goes and where the records disagree

Status: planning, with a first draft built. A one-file draft of the page (phases 2 and 3 in section 10, plus the money, committee and explorer views) is in `site/`; see `site/README.md`. Everything else below is still plan, except one addition made later on October 24: a plain-language layer and a family section (a start-here panel, the household tax bill from the Township's own 2026 budget, a glossary, a timeline guide, a what-you-can-do section, plain lines on every card, and a family section built on `research/family-ties.csv`); see `plain-language-guide.md` and `family-connections.md`. Written October 24, 2026. This answers task 13 ("plan the single connections map") and changes `site-plan.md` only where section 9 says so. Row IDs (S, F, V, O, DR) point to the evidence tables in `research/`. Grades: **A** official record, **B** company or press statement, **C** inference, **D** weak.

## 1. The short version

**Reader.** A Nutley resident on a phone, arriving from a Facebook or Nextdoor link, with two minutes to learn how the town is run and then a wish to see specific, checkable examples. The page is built for that person, not for researchers.

**Recommendation.** One public page that tells the story in order and puts a purpose-built graph at each step. The network of all ties comes last, as a tool for people who want to dig. It does not open the page.

| Step | A resident's question | The graph |
|---|---|---|
| 1. How it fits together | Who decides, who gets paid, who gives? | A fixed schematic of voters, five commissioners, departments, suppliers and donors. The State rule that links gifts to awards is a dashed line, drawn from the statute and not from data |
| 2. Who runs what | Who is in charge of what? | The "roof and five pillars" picture in `site-plan.md` section 2 |
| 3. Where the money goes | Where do my tax dollars go? | An "every $100" bar, then a flow from bill-list sections to suppliers, tagged by how each supplier was chosen |
| 4. Who funds the five | Where does campaign money come from and go? | Stacked bars for each of the five committees: money in by donor type, money out by use |
| 5. Names on both lists | Do donors and suppliers overlap? | One small timeline per name: gifts as dots, awards as bars, the law's one-year look-back shaded |
| 6. Paper versus record | Where do two official records disagree? | Cards that put two quotations side by side |
| 7. Look it up, explore | Is X in here? How are these two linked? | A search box, then the all-ties network (opt-in) |

**Why not open with a network map.**
- The full data is more than 3,000 nodes (section 3). A resident sees a hairball and learns nothing.
- On a graph, nearness reads as guilt: two dots close together look like a relationship whether or not a document records one.
- It does not work on a phone.
- It answers "what is this?" but not "so what?". A network suits a person who already has a question; steps 1 to 6 give the resident the question.

**The signature device.** "The paper says / the record shows": two quotations from two official records, side by side, with the scale, what could reconcile them and what would settle it. It is blunt and memorable, every word is checkable, and it needs no accusation.

**What is ready.** Nineteen cards (section 2): 7 where two records disagree, 5 where the public cannot see something it would expect to, 6 that are lawful but worth knowing, and 1 role overlap. Four "checked, nothing found" items belong on the page too.

**Language.** The page reports documents, dates and amounts. It does not say "corrupt", "kickback", "illegal" or "violation" about a named person or firm. Section 7 gives the reasons and says where a signed "Our view" page can say more.

## 2. What the records support today

The records support five kinds of statement. The first two are the strongest and are what a resident can check unaided. "Ready" means the facts, quotations and IDs are in the repo and verified. Detail files: `campaign-finance.md` (CF), `areas-of-concern.md` (AC), `case-777-bloomfield.md`, `vendors-and-owners.md`.

### 2.1 The paper says, the record shows (two records disagree)

| ID | Card headline | Scale | Grade | Detail |
|---|---|---|---|---|
| P1 | The resolutions say the labor-counsel firm made no reportable gift in the past year. ELEC lists two gifts under the firm's name to the committee of the commissioner who introduced them: $300 on Oct 19, 2023 and $1,000 on Apr 4, 2024. | Res. 305-23 (gift 47 days before) and 294-24 (both gifts inside the year); a gift also falls inside the term of 350-22. Each award up to $75,000. Township paid $276,805; gifts total $1,300 | A and A; same entity C | CF 4A; S051 to S055, S065, F032, F033 |
| P2 | Outside counsel: four awards recite no disqualifying gift. Two of the firm's named partners each gave a commissioner's committee $1,000 on June 4, 2024, which is inside the term of the first award and 182 to 217 days before the other three. Two of the resolutions still cite a local ordinance repealed in January 2024. | Ceilings $25,000, $25,000, $42,000, $50,000. Township paid $261,804; gifts total $2,000 | A and A; the partners' shares C | CF 4B; S056 to S059, S064, F035, F036 |
| P3 | Tax-appeals counsel: the firm gave $200, and two of its lawyers gave $1,000 each inside the contract year. | Up to $42,000. Township paid $47,302; gifts total $2,200 | A and A; C | CF 4C; S060, F037 to F039 |
| P4 | Architect: the firm and its principal gave $250 each, 231 days before an award whose recital names a different company as the one barred from giving. | Up to $38,000. Township paid $78,090; gifts total $500 | A and A; C | CF 4D; S061, F040, F041 |
| P5 | The building purchase: a commissioner said he stepped out of "every vote that had anything to do with" the building. The minutes show Aye votes with no recorded exception on three bill lists that carried $3,180,000 of the payments. | $9.8M price; $9.03M (92%) paid in 2025 before the Township held title | A and A | `case-777-bloomfield.md`; V007, V009, V014, V019, S006, S007 |
| P6 | Three of the Clerk's published notices do not match the resolutions they report: two on the process (the resolution says "non-fair and open", the notice says "FAIR AND OPEN") and one on the work and amount. | 2 process conflicts among 117 notices that state a process | A and A | AC 12; S033 to S036, S041, S042 |
| P7 | The budget's own tables disagree: a retiree line prints $3,588 where the active rate is $35,888 (the total is about $2.03M low), and the governing-body health line shows $65,560 where the sheet shows $86,138 (2024) and $103,747 (2025). | | A and A; my reading of the typo C | AC 12; F031, F026, F027, F029 |

**Base rate for P1 to P4, shown on each card.** Since 2021 there are 201 no-bid, sole-source or professional-services awards. Eleven have a matched gift in the year before, the year after or inside the term: nine over $17,500 (these four firms) and two under (Bruno and Ferraro). The other 190 have none in the data. The firms also give widely (Antonelli: $274,320 statewide, $1,300 of it in Nutley), so a card must say how small the gifts are as well as when they fell.

### 2.2 What the public cannot see

| ID | Card headline | Scale | Grade | Detail |
|---|---|---|---|---|
| G1 | The Board's documents never name 14 suppliers paid $150,000 or more. | $3.87M | A for the gap | AC 9; `vendor-mentions.csv`; S028, S029 |
| G2 | Salary ordinances come after the year they cover and give ranges, not pay. | 13 of 18 adopted six or more months after the effective date; 2026 Township Attorney range $55,000 to $150,000 | A | AC 5; `salary-ordinances.csv` |
| G3 | A no-bid "government relations" retainer: $359,000 paid since 2022, an $87,000 renewal awarded Oct 20, 2026, and no document says who owns the firm or what it delivers. | | A for amounts; nothing on the owner | AC 4; S038, S039, O039, F042 to F045 |
| G4 | The auditors say the Township had no copy of an executed tax-abatement agreement, and its records could not total payments by category to test bid limits. | | A | AC 3; S016 to S018 |
| G5 | The printer all five campaigns used is also a Township supplier that no Board document names. | $69,578 from the five committees; $103,452 from the Township | A for amounts; owner unknown | CF 5 |

### 2.3 Lawful, and worth knowing (how the rules are used)

| ID | Card headline | Scale | Grade | Detail |
|---|---|---|---|---|
| L1 | About half of new awards (111 of 228) were made without bidding, under the professional-services rules. | 49% by count; about 15% of $29.8M stated | text A; classification C | `vendors-and-owners.md`; `procurement-summary.csv` |
| L2 | The 2023 State changes: gifts to party committees no longer bar a no-bid award, the reporting line fell to $200, and a town can no longer keep a stricter local rule. Nutley repealed its own on Jan 16, 2024. | Both ordinances were introduced by Commissioner Evans | A | CF 1; S043 to S050 |
| L3 | Lump sums hide donors: 40% of one committee's itemized money arrives as unnamed small-gift totals. | Evans $33,300 of $82,500; Tucci 12% | A | CF 2 |
| L4 | 71 gifts came from people who list the Township as their employer. | $16,280 from 54 donors. The filings do not say whether anyone was asked | A (the donors' own statements) | CF 2 |
| L5 | About 80 people, including a sitting commissioner, get Medicare premium refunds twice a year. | About $270,000 a year, $1.55M since 2021; the authority is Township Code 127-32 | A; totals C | AC 6; S014, S015 |
| L6 | One trade-association PAC gave a commissioner's committee $32,800, about a quarter of that committee's itemized money. | 7% of all five committees' itemized money; no Township tie found | A | CF 2; F046 to F048 |

### 2.4 Role overlaps

| ID | Card headline | Scale | Grade | Detail |
|---|---|---|---|---|
| R1 | The Township's engineer works for its largest engineering vendor; its forester and purchasing agent are bought as contracts from their own firms; the school board's counsel is also a law firm the Township pays $1.75M. | Pennoni $1.16M; Inglesino $1.75M; Shade Tree Department LLC $139,182 | A and B; none shown improper | AC 4; O029, DR08, DR09, S023 |

### 2.5 Checked, nothing found (these go on the page)

- No gift from Inglesino, Pennoni, Nisivoccia, Millennium, DMR, FAR, Ricci, Viridian, the Banker Group, Scarinci Hollenbeck, Hawkins Delafield or Phoenix Advisors, or from people who give them as employer, appears in any Nutley committee's itemized receipts (CF 3).
- ELEC lists no complaint or decision for any Nutley candidate or committee (CF 1).
- Amounts do not crowd up to the $17,500 line, and no clear same-year splitting turned up (2.6).
- No business address is shared by two different vendors among the 91 in the Clerk's notices (AC 10).

### 2.6 The "complying just enough" idea, tested

You described the Board as using loopholes and complying just enough to stay legal. Part of that can be tested with the award table, so I ran three checks. Two came back negative, and the page should say so.

1. **Do amounts crowd up to the $17,500 line?** Of the 201 awards, 190 state an amount and 102 are over $17,500. Between $15,000 and $17,499 there are 19 awards, 18 of them exactly $15,000: eight to Inglesino under its successive firm names, three to Bruno and Ferraro, two to FAR Planning, one each to three other firms, and two with no awardee name captured. One award is $17,000, one is exactly $17,500 and two are $17,600. Round numbers are common throughout the table ($25,000: 13 awards; $75,000: 12; $5,000: 8), and the round figure just above the line, $20,000, appears 3 times. **Result: no sign of amounts crowding up to the line.** The $15,000 pile is mostly annual law-firm renewals. A comparison with neighboring towns would say whether it is unusual.
2. **Are awards split to stay under the line?** I looked for one firm with two or more awards in a calendar year, each at or under $17,500, that together exceed it. Two sets turned up. Dassa-Haines in 2026 ($10,900 for Fire Station 2 and $6,750 for the Health Department) is two buildings. Hoplite Communications has Res. 16-23 and 35-23, $7,000 each with identical wording three weeks apart, and Res. 280-23, $7,000 for 2024. **Result: no clear splitting.** The Hoplite pair is unexplained (a second adoption of one award, or a repeat) and belongs in the list of leads, not on a card.
3. **Not run yet.** The same tests in three to five neighboring towns; payments made before the award date; renewals at the same ceiling year after year against what is actually paid; change orders that multiply a ceiling (O'Toole Scrivo's Res. 296-23 ceiling was doubled by a $25,000 change order on August 20, 2024).

What this leaves of the loophole idea: L1, L2, L3 and G2 are things the law allows. Whether the law is too loose is an argument residents can make, and the cards give them the facts to make it. Whether the Board uses the rules harder than other towns do cannot be shown without peer towns, so the benchmark is the most useful next piece of research.

## 3. Why not one big network

| Layer | Source | Nodes | Edges | Use |
|---|---|---|---|---|
| Structure: offices, boards, roles | `data/government-web.json` | 125 (80 people) | 173 | Step 2; backbone of the explorer |
| Curated ties, already verified | `data/network.json` | 61 | 90 | Explorer (opt-in) |
| Owners and dual roles | `vendor-owners.csv`, `dual-roles.csv` | 41 and 10 rows | | Name pages, explorer |
| Money out | `vendor-ledger.csv` | 2,204 payees: 1,493 suppliers, 653 individuals, 58 pass-through | 27,836 bill-list lines | Step 3: top suppliers by name, the rest as counts |
| Awards | `vendor-awards.csv` | 649 actions (390 awards); 98 payees matched to a sponsor | 131 sponsor-to-payee pairs | Steps 3, 5, 6 |
| Gifts | `elec-contributions-nutley.csv` | 625 donor names to the five committees; 129 committees in all | 993 gifts, 894 to the five | Step 4 (grouped); step 5 (only names that match a supplier) |
| Campaign spending | `elec-expenses-nutley.csv` | 354 payees of the five committees (405 in all) | 1,130 payments (1,002 by the five) | Step 4; Delgen Press |
| **Everything** | | **more than 3,000** | | Not a readable picture |
| **Default explorer view** | five committees, six bill-list sections, 29 matched Township names, 49 donor spellings, the curated ties | **about 150** | | Readable with the five commissioners pinned in place |

## 4. The views

### 4.1 How it fits together (step 1)

- **Data:** none. Each box carries a source chip to the statute and to S043 to S050.
- **Drawing:** a fixed SVG, at most 12 boxes and 10 arrows, all boxes the same size. One dashed arrow carries the rule.
- **Must not imply:** that gifts cause awards. The dashed line is labelled "the rule", never "what happens".

```mermaid
flowchart LR
  V["Nutley voters"] -->|elect| C["5 commissioners<br/>vote together as the Board"]
  C -->|"each directs"| D["A department"]
  C -->|"Board votes to award"| S["Suppliers and professionals"]
  D -->|"bills paid from its budget"| S
  G["Donors: people, firms, unions, PACs"] -->|give to| K["Each commissioner's<br/>campaign committee"]
  K --- C
  K -. "State rule: a firm that gave to a sitting official's committee in the past year may not get a no-bid award over $17,500" .-> S
```

### 4.2 Who runs what (step 2)

The roof and five pillars in `site-plan.md` section 2, drawn from `data/government-web.json`. No change except its place: it is the second thing a resident sees, not the first.

### 4.3 Where the money goes (step 3)

- **Data:** `vendor-ledger.csv`, `vendor-awards.csv`, `procurement-summary.csv`.
- **First picture, "every $100"** of the $722.5M in the bill lists (January 2021 to October 6, 2026): $64 school and county taxes, $25 other pass-through (health benefits, utilities and authorities, pensions, debt, the insurance fund and the rest), $11 to suppliers and individuals ($80.9M). The first line says that payroll is not itemized in the bill lists, so salaries sit outside this picture.
- **Second picture:** the $80.9M as a flow from the six bill-list sections to the top 20 suppliers, with the rest as "Other (n suppliers)". A keyword category shows as a tag where I have one; 37% of the dollars are unclassified today, so categories are not a layer of the flow. Each ribbon carries a tag for how the supplier was chosen: competitive bid, fair and open, quotes, cooperative or State contract, no-bid professional, sole source, emergency, or "no award item found". Today 61 of the 132 suppliers paid $100,000 or more ($39.0M of $63.5M) have an award item in the catalog and 71 ($24.5M, including the $9.03M building purchase, which has its own ordinance) do not. Many of those are likely vehicle and equipment buys under cooperative or State contracts that the Board approves in general terms, and the bill lists cannot say which, so the tag reads "no award item found", never "unexplained".
- **Phone:** a nested bar list in place of ribbons.
- **Must not imply:** that a bill-list section is the department that benefited. Keep the fixed note from `site-plan.md` section 9.

```
Every $100 in the bill lists, Jan 2021 to Oct 2026
[██████████████████████████████████████████░░░░░░░░░░░░░░░░░▒▒▒▒▒▒]
 $64 school and county taxes          $25 other pass-through   $11 suppliers
                                      (benefits, pensions, debt,   and individuals
                                       utilities, insurance)        -> next picture
```

### 4.4 Who funds the five (step 4)

- **Data:** `elec-donor-summary.csv`, `elec-expense-summary.csv`, `elec-top-donors.csv`.
- **Drawing:** for each of the five committees, in seat order, two horizontal stacked bars. Money in splits into individuals, business entities, PACs and unions, other candidates' funds, party committees, the candidate's own money, and lump sums. Money out splits into printing and mail, media, fundraising events, charitable gifts and sponsorships, transfers to the candidate, and other. The headline numbers are $440,503 in 894 gifts and $642,950 in 1,002 payments.
- **Call-outs, each with its card:** L3 (lump sums), L4 (Township employees as donors), L6 (one PAC), G5 (one printer).
- **Must not imply:** that a donor expects anything. Individual donors appear only in counts and size bands.

### 4.5 Names on both lists (step 5)

- **Data:** `elec-vendor-contributions.csv` (86 rows, 29 Township names), `elec-award-windows.csv` (201 awards), payments by payee.
- **Drawing:** one small timeline per name, 2021 to 2026. Top lane: gifts as dots, sized by amount and labelled with the recipient's surname. Middle lane: awards as bars over the stated term, labelled with the resolution number, sponsor and ceiling. Bottom lane: Township payments by month as a thin area. A pale band shows the 12 months before each award date, labelled "the period the law looks at". Under the lanes sits the paper-versus-record card for that name. Filter chips: awarded without bidding; paid but no award item; retail purchases.
- **Phone:** the lanes stack, and the time axis scrolls sideways inside the card only.
- **Must not imply:** cause. There is no arrow from a gift to an award. Every donor label carries its identity grade ("name match, C"). Name-only matches (Cafone, DiBiasi, Gerard Tucci) are dotted and stay off the featured cards.

```
Antonelli, Kantor and Rivera (layout sketch, not to scale)
                 2022      2023              2024              2025          2026
gifts to Petracco              ●$300 Oct 19    ●$1,000 Apr 4
350-22   vote ▼  [═══════ term ═══════]
305-23                vote ▼   [═══════════ term ═══════════]
294-24                                              vote ▼   [═══ term ═══]
322-25                                                              vote ▼   [═ term ═]
look-back (12 months before each vote) shaded behind the gifts
```

### 4.6 Paper versus record cards (step 6)

```
┌─────────────────────────────────┬──────────────────────────────────┐
│ THE PAPER SAYS                  │ THE RECORD SHOWS                 │
│ "has not made any reportable    │ $300 on Oct 19, 2023             │
│ contributions to a political or │ $1,000 on Apr 4, 2024            │
│ candidate's committee in the    │ from "Antonelli Kantor Rivera"   │
│ Township of Nutley in the       │ to the committee of the          │
│ previous one year"              │ commissioner who introduced it   │
│ Res. 294-24, Oct 15, 2024       │ ELEC filing                      │
│ [A] Township PDF, p. 2          │ [A] record link                  │
├─────────────────────────────────┴──────────────────────────────────┤
│ SCALE        $1,300 of the $274,320 the firm gave statewide;       │
│              the Township paid it $276,805                         │
│ BASE RATE    11 of 201 no-bid awards have a matched gift           │
│ COULD EXPLAIN  a different entity, a refund, a certification       │
│              signed before the gift (not possible for 294-24)      │
│ WOULD SETTLE   the signed certification and its date; ELEC Form BE │
│ ASK FOR IT   opra-requests.md, item G                              │
│ RESPONSE     [the firm's or the Township's reply, verbatim]        │
└────────────────────────────────────────────────────────────────────┘
```

Every card is generated from the evidence tables. Quotations are the verified ones in `key-statements.csv`; figures come from the tables, never from typed text.

### 4.7 Look it up, and explore (step 7)

- **Look up:** a search over suppliers, officials, boards and firms in the curated ties. Individual payees and individual donors are not searchable. A result is a profile: what the Township paid by year, awards by resolution, matched gifts, documented principals and roles, sources.
- **Explore:** a D3 force layout of the roughly 150-node default view, with the five commissioners pinned. Shape shows kind. Edge style shows grade (section 6). Filters: layer, grade, year. Click for the evidence drawer. "Only this name's connections" and "paths between A and B" modes. On a phone, a list is the default. The old rule stays: no chain lines from a person through an LLC to a parcel; chains appear only as numbered, separately sourced steps on deal pages.

## 5. Data model, build and hosting

**One graph, many views.** Every picture reads from one set of JSON bundles built from the CSVs, so a number cannot differ between pages.

```json
{"id":"firm:antonelli-kantor-rivera","kind":"firm","label":"Antonelli, Kantor and Rivera","naming":"named",
 "also_filed_as":["Antonelli Kantor Rivera","ANTONELLI KANTOR P C"],"evidence":["S051","S052","S053","S054"]}
{"id":"gift:<contrib_id>","type":"gives","source":"firm:antonelli-kantor-rivera","target":"committee:petracco",
 "amount":1000,"amount_kind":"gift","date":"2024-04-04","grade":"A","identity_grade":"C",
 "match_basis":"donor's name","evidence":["F033"],"record":"<ELEC record link>"}
```

Edge types: `directs`, `sponsors`, `awards`, `pays`, `gives`, `spends`, `employs`, `principal_of` (documented only), `serves_as`, `appoints`, `same_name` (dotted, off by default). Every amount carries a kind (authorized, paid, gift, purchase price) and the build refuses to add across kinds.

**Build checks (the build fails if any fails).**
- Every edge has at least one evidence ID that resolves to a verified row, and every featured quotation passes `scripts/check_quotes.py`.
- Totals reconcile with the source tables.
- The naming policy in section 7 is applied, and every redaction is listed in `build/review.md`.
- A forbidden-word scan covers every string.
- The color palette passes the data-visualization validator in light and dark.
- Each data bundle is under 1 MB and the first page load is under 300 KB.

**Technology.** D3 v7 modules (selection, scale, axis, shape, array, time, force, zoom, and d3-sankey) in plain JavaScript with no framework, copied into `site/vendor/` at pinned versions so visitors make no third-party requests. Python build scripts in `scripts/`, in the style of the existing ones. Playwright, already installed here, renders the screenshots at 390 px and 1280 px and the share images.

**Pages.** One long page with anchor navigation, plus a separate page per case (for example `cases/antonelli.html`) so a Facebook or Nextdoor share shows that card with its own preview image. A printable one-page summary for residents who are not online.

**Hosting.** A claude.ai artifact is fine for review drafts. For the public I would use an ordinary static host so the page does not depend on a Claude account and each case has its own address. GitHub Pages is free but needs a public repository; Cloudflare Pages and Netlify do not.

## 6. Drawing rules

- **Edges:** solid means a document records the link (A or B); dashed means inferred (C); dotted means same name only (D) and is off by default. X (contradicted) is never drawn.
- **Grade chips** use a letter and a shape, never color alone.
- **Color:** one hue per department as in `site-plan.md`; no red; a neutral palette elsewhere; an outline, not a color, marks a name that appears on both the gift list and the supplier list. The palette is validated for color-blind readers and for both themes before it is used.
- **Amounts** always say what kind they are, and kinds are shown side by side, never added.
- **Type** at 14 px or larger, tap targets at 44 px or larger, 16 px side margins, no horizontal page scroll, no hover-only content. Every chart has a table view and a text summary. Motion only on a user action, and none under "reduce motion".
- **Every page** shows "data through" and the build date, and every figure opens to its record, its quotation and its grade.
- **Layout is structural.** Position never encodes concern: constant box sizes, a fixed order (seat order for the five), and no cluster formed by a shared surname.

## 7. Writing rules

**7.1 The claims ladder.** The evidence layer may use only the first five rungs.
1. A document says X (quotation, source, grade).
2. Two documents disagree (both quotations, side by side).
3. A pattern in the data (the method, the count and the limits stated).
4. A gap (what was searched and what was not found).
5. A question and what would settle it, with a link to the records request.
6. A judgment, in a separate signed page (7.4).

**7.2 Words.** Not used about a named person or firm in the evidence layer: corrupt, bribe, kickback, illegal, violation, scheme, cover-up, "pay-to-play" as a charge. "Pay-to-play" appears only as the name of the law (N.J.S.A. 19:44A-20.4). No "because" between a gift and a decision, and no layout that implies one.

**7.3 Why "corruption" stays off the evidence pages.**
- The records show disagreements and gaps. They do not show intent, an exchange or a broken law. Those need the certifications, bank records and testimony that only the Township, the firms or an investigator can produce.
- Thirty claims in the original research files needed correcting. The same discipline applies to a headline.
- A statement of fact about a named person that cannot be proved is what a defamation claim is made of, and a card that quotes two public records is hard to attack.
- It persuades better. A resident can check the card in two clicks and reach their own conclusion.

**7.4 An "Our view" page.** A separate page, signed by the publisher, labeled opinion. It can say what you think residents should demand: publish the signed certifications, name the vendor behind every award, state salaries in ordinances. Each judgment links to the cards it rests on, and none asserts motive or a crime. I can draft the factual parts; the judgment is yours to write.

**7.5 Naming policy.**

| Who | On the site |
|---|---|
| Elected officials, appointed department heads and professionals paid by the Township, board members | Named, in the public role |
| Firms paid by the Township or holding awards, and their documented principals in that role | Named |
| Campaign committees | Named |
| Donors that are firms, unions or PACs | Named if they match a Township supplier; otherwise counted by type |
| Individual donors | Counted and grouped by size; named only when they are a principal of a Township supplier and the gift is part of a featured card |
| Township employees as donors | Counts only |
| Private individuals (refund recipients, residents, applicants) | Never named; no street addresses |
| Relatives | Only where a Township document records the tie and an official's decision affected the relative; never by surname |

**7.6 On every card:** the scale and base rate, "could reconcile it", "would settle it", "ask for it" with a link to `opra-requests.md`, and a slot for the named party's response.

## 8. Before it goes public

1. Quote check passes for every evidence file; every ID in the graph resolves; every card figure regenerates from the tables.
2. **Right of reply.** Send each case card to the named firm or official, and to the Township Clerk and Attorney, with 10 business days to respond. Print responses verbatim on the card.
3. **Legal read** by a New Jersey attorney who handles defamation, OPRA and ELEC matters, because the page names officials and firms. I am not a lawyer.
4. **Privacy pass** against `build/review.md`: no street addresses, no individual donors outside featured cards, no minors.
5. **Accessibility check:** keyboard only, a screen reader, 390 px and 1280 px screenshots, a color-blind simulation.
6. **Corrections page** with a dated change log and a way to write to you.
7. **A formal route in parallel.** The questions in P1 to P4 go to the bodies that can compel the certifications: the Election Law Enforcement Commission and the NJ Division of Local Government Services. I would build that short packet (cases with exhibits) before the site, because it is what forces an answer. The page links to it.

## 9. Changes to `site-plan.md`

1. **Home page order.** The branches map (section 2) becomes step 2. The first screen is the 60-second summary and the step 1 schematic.
2. **Phase 8 is no longer blocked.** The ELEC data was pulled from the public JSON endpoints on October 24, 2026. The guardrail "no line or sentence joining a donation to a decision" becomes: timelines and cards may put a gift and an award side by side, with the resolution's own recital and the statute's look-back, and may not say or draw that one caused the other.
3. **Case files.** The deal-page template (section 4.6 there) is reused for the pay-to-play cases.
4. **Grade D ties** (same name only) are dotted and off by default. Decision 4 otherwise stands.
5. **Decision 13** (who can see the site) changes from private to public, which requires section 8 above.
6. **The legacy explorer** (decision 12) is replaced by step 7, rebuilt from the same bundles.
7. **New pages:** the 60-second summary, "What you can do", and the optional "Our view".

## 10. Phases

| Phase | Output | Done when |
|---|---|---|
| 1. Finish the evidence base | Area 13 in `areas-of-concern.md`; campaign-finance request note rewritten; READMEs; quote check over every evidence file | Every file in the repo says the same thing |
| 2. `scripts/build_graph.py` | The JSON bundles and `build/report.md` | The report lists nodes and edges by kind and every check in section 5 passes. No visuals yet |
| 3. First visual: the Antonelli case | Card, timeline and evidence drawer at 390 px and 1280 px | You can read it on your phone and say what it claims and what it does not |
| 4. All 19 cards and the step 5 timelines | The paper-versus-record index | Each card passes the section 8 checks |
| 5. Money, committees, schematic, roof and pillars, look-up | Steps 1 to 4 and the search | Totals reconcile with the tables |
| 6. Explorer, then review and publish | Step 7; right of reply; legal read | Section 8 is complete |

## 11. Decisions for you

1. **Host and byline.** A public static site (recommended) or a private link? Who is named as the publisher? GitHub Pages needs the repository to be public.
2. **"Our view" page.** Yes or no. If yes, you write the judgment; I check each sentence against the cards.
3. **Right of reply.** Is 10 business days acceptable before posting?
4. **First release.** My suggested order: P1 (Antonelli), P2 (O'Toole Scrivo), P5 (the building), G1 (unnamed suppliers), G2 (salary ordinances), then P6 and P7.
5. **Neighboring towns for a benchmark.** Which three to five? I would compare no-bid share, threshold crowding and gift overlaps, with the same methods.
6. **The complaint packet.** Build it first, in parallel with the site, or after?
7. **Individual donors.** Counted and grouped, not named (recommended), unless a gift is part of a featured card.
