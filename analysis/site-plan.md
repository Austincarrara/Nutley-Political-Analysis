# Nutley Civic Map: organization plan

Status: planning only. Nothing below has been built yet. Written Oct 17, 2026.

**Update, Oct 24, 2026.** `connections-map-plan.md` amends this plan in seven places (its section 9): the home page opens with a 60-second summary and a schematic, with the branches map as step 2; the ELEC data is in hand, so Phase 8 is no longer blocked and its guardrail on gifts and awards is reworded; the deal-page template is reused for the pay-to-play cases; same-name-only ties are dotted and off by default; the site is meant to be public, which requires that plan's pre-publication checks; the legacy explorer is replaced by a rebuilt network; and there are new summary, "What you can do" and optional "Our view" pages. Where the two differ, the newer plan governs.

**At a glance**
- **One home map, fixed in place:** voters → the Board of Commissioners (the "roof") → five department "pillars" → appointed boards → the separately elected Board of Education → outside bodies → a tray of private parties.
- **A "Show" control** switches what the map displays: ordinances, resolutions, contracts, payments, appointments, land use, PILOTs, votes and abstentions, or documented ties. A Year control narrows the years. Boxes never move; only counts, bars and a few sourced arrows change.
- **Every number opens the list behind it,** then a detail page, then the Township document with its grade and a quote.
- **Detail pages:** one per department, board, payee, deal/topic and meeting, plus Board actions, Money, People, Fact check, Sources and What's new.
- **It's built in phases.** Structure comes first, for your review. Then come Board actions, money, land use, deal pages, and the full fact check of the 550 records.
- **Decisions for you** are in section 10.

 This plan starts from the resident-first "One Roof, Five Pillars" design. It applies every fix the review required and borrows the best parts of the two other designs. Numbers in this plan come from the current catalogs and get rechecked at every build.

## 1. What we're building

The site is a small set of phone-friendly web pages, published together as one private claude.ai artifact. The repo gets a matching set of Markdown and Mermaid pages. One build script makes both from the repo's CSV files.

The home page is a fixed picture of how Nutley is run under the Walsh Act. The Board of Commissioners is drawn as a roof over five pillars. Each pillar is one commissioner standing on the department they direct. Below that, in labelled bands, sit the appointed boards, the separately elected Board of Education, outside bodies, and a tray of private parties.

A **Show** control picks one kind of record:
- ordinances
- resolutions
- contracts
- payments
- appointments
- land use
- PILOTs
- votes and abstentions
- documented ties

A **Year** control picks the years. The boxes never move; only the badges, bars and a few sourced arrows change. Every number opens the list behind it, then a detail page, then the Township document with its evidence grade and a quote.

The detail pages answer the questions residents ask:
- Who decides?
- Who appoints whom?
- Where does the money go?
- What happened on this deal, or at this meeting?

Corrections to the original research stay visible. Spreadsheet record numbers (S###) appear on every item they support. Every page says the site is independent research, not a Township publication.

```mermaid
flowchart TB
  home["Home: branches map<br/>index.html"]
  home --> office["Office pages, one per department<br/>office.html"]
  home --> body["Board and outside-body pages<br/>body.html"]
  home --> people["People directory<br/>people.html"]
  home --> money["Where the money goes<br/>money.html"]
  money --> payee["Payee pages<br/>payee.html"]
  home --> deals["Deals and topics index<br/>deals.html"]
  deals --> deal["Deal or topic page<br/>deal.html"]
  home --> actions["Board actions list<br/>actions.html"]
  home --> meetings["Meetings index<br/>meetings.html"]
  meetings --> meeting["Meeting page<br/>meeting.html"]
  home --> check["Fact check: records and corrections<br/>check.html"]
  home --> sources["Sources registry<br/>sources.html"]
  home --> whatsnew["What's new<br/>new.html"]
  home --> about["About and how to read this<br/>about.html"]
```

**Earlier decisions this plan keeps:**
- The family layer shows only documented ties where an official's decision affected a relative. Surname matches are never used.
- Officials, department heads, board members, vendors and parties to Township deals are named. Rank-and-file staff appear by job title only.
- Spreadsheet record numbers are cited everywhere.
- The repo keeps Mermaid pages, and the site is the interactive explorer.
- The campaign-finance layer waits for your NJ ELEC exports.

## 2. The branches map

### Layout

Box positions come from a hand-written coordinate table, `data/map_layout.csv`. There is no automatic layout. A resident always finds things in the same place, and no filter moves or resizes a box. All boxes are the same size. Being inside a box means "runs it".

| Band | What it holds | Notes |
|---|---|---|
| 0. Nutley voters | "Elect the 5 commissioners every 4 years (nonpartisan, May)" and "separately elect the Board of Education" | Its two short arrows are the only arrows in the default view |
| 1. Roof: Board of Commissioners | Five seat chips (Kelly, Evans, Petracco, Scarpelli, Tucci), each in its department's color, plus Mayor and Deputy Mayor tags | The tags move with the year: Tucci Mayor 2020–22, Scarpelli 2022–24, Kelly from May 2024, Evans Deputy Mayor from May 2024 (all from `mayors.csv`) |
| 1a. "Serves the whole Board" | Municipal Clerk, Township Attorney, and a collapsed chip "Professionals under contract (n)" | Attached under the roof. Municipal Court is added once its appointment is sourced |
| Teaching strip | "A department brings an item → the Board votes → the department carries it out, and the bill is paid at a later meeting." Plus: "Ordinances take two meetings; resolutions take one vote." | Each teaching line carries a source chip. Vote thresholds (most items need 3 of 5; some kinds need more) are stated only with the statute cited in the glossary |
| 2. Five pillars | One card per department, headed for example "Public Safety · run by Comm. Petracco". A colored spine runs from the seat chip into the card | Each card holds the named department heads and statutory officers, then "Staff: about N people by job title". Disputed placements carry their grade (for example CTO under Parks & Public Property, "B · pending") |
| 3. Appointed boards | Planning Board, Zoning Board of Adjustment, Historic Preservation, Library Trustees, Shade Tree, Board of Health, One Nutley | Each chip carries an "Appointed by:" line from `seats.csv`, so "who appoints whom" can be read without any lines |
| 3a. "Appointing authority not yet sourced" | Any board whose appointing authority isn't documented yet. Today that is Rent Leveling (G29 is grade B) | A board moves out of this slot only once a source is found. No guessing |
| 4. Separately elected | Board of Education, labelled "not run by the commissioners" | Its links to the Township (lease, shared services) are shown as text |
| 5. Outside bodies | Essex County, PVSC, Suburban Metro JIF, the water suppliers, NJ DCA, NJ DOE, and the state pay-to-play law | Sorted by kind: county, utility authorities, insurance pool, state oversight, state law |
| 6. Private parties tray | Empty by default ("Pick something to show"). Under a lens it lists the top 5–8 firms, LLCs or sites, with "See all" | Has a visible sort (amount, or A to Z). Always ends with count-only rows such as "Residential applications (n)" and "Individual payees (n), names withheld" |

**Drawing rules:**
- **Caption under the map:** "Position on this map shows the structure of government only. A line appears only where a document records a link."
- **Who a line starts from:**
  - Board votes, awards and approvals start at the roof.
  - Bill-list charges start at the bill-list section, shown on its pillar.
  - A commissioner chip is the start of a line only when a document records that person acting: sponsoring, appointing alone under an ordinance, or abstaining.
  - A department that brought an item is shown as a colored tag or dot on the line, never as its starting point.
- **Office, not person:** where a document names an office as the appointer, the line starts from the office.
  - Planning Board and Library appointments belong to the office of Mayor. G24, G28, G29 and F06 currently name Kelly personally and will be re-keyed to the Mayor role.
  - The arrow starts from whichever chip holds the Mayor tag in the selected year.
  - Under "All years" it starts from a "Mayor (office rotates)" tag, and the side panel splits the appointments by term.
  - Shade Tree works the same way: it is keyed to the office of Director of Parks & Public Property (G30, Ord. 3547).
- **No chain lines:** the map never draws a line from a person to a parcel because the person is linked to an LLC that owns it. Chains appear only as numbered, separately sourced steps on deal pages.
- **Arrow limits:**
  - At most 8 arrows per view.
  - Arrows run along straight channels between the bands.
  - The build fails if any arrow crosses a box it doesn't connect.
  - Where no clean route exists, the build draws a labelled stub instead ("→ PVSC · 3 items").
- **Color:** five department hues, checked for contrast in light and dark themes. Color only tells departments apart. It is never used to signal concern, and red is not used. Meaning never depends on color alone: grade C lines are dashed, and grade B items carry the word "pending".
- **No family groupings:** nothing on the map is grouped by surname or family, and tray firms are never placed next to an official because of a shared name.
- **As-of date:** names on seats and board rosters follow an "as of" date, which defaults to the end of the selected year range.
- **Coverage strip:** under the map, a strip shows which document series exist for each year, so an empty badge isn't read as inactivity. For example: 2020 has 1 parsed Board action; bill lists start in 2021; Planning Board and Zoning Board files go back to 2019.

### Levels

There are no pinch-zoom canvases. Instead there are four levels:

| Level | What you see | How you get there |
|---|---|---|
| 1. Map | Bands, chips, badges, a few arrows | Home page |
| 2. Sheet (phone) or right panel (desktop) | A 2-line plain description, the number for the current lens, the top 5 items (each with grade pill, source chip and S# tags), "Open full page" and "See all in list" | Tap any box, badge or line |
| 3. Detail page | The full office, body, payee, deal or meeting page (section 4) | "Open full page" |
| 4. Document | Source chip, then the verbatim quote, then "Open document" | Tap any source chip |

Under the default lens, tapping a seat chip highlights that pillar and anything that office appoints alone; everything else fades to 35%. Under any other lens, tapping a box focuses the tray and the sheet on that box ("Clear focus ×" resets it). A "List view" toggle shows the same structure as an indented list, for screen readers and small phones.

### Phone behavior (360–430px)

- 16px side gutters, no horizontal scroll, tap targets at least 44px.
- The roof is a full-width bar with five seat chips in one row (surnames, about 62px each) and the Mayor tag.
- The five pillars are stacked cards in seat order. On load they are all collapsed the same way, so no department comes first. Each card has a color edge and a small up-arrow back to its seat chip.
- The boards and outside bodies are 2-column chip grids. The tray is a stacked list.
- Arrows become text rows inside the source card ("appoints → Planning Board · A"), plus a department-colored dot on the target.
- The Show and Year buttons stick to the top of the screen while scrolling. Sheets open from the bottom.
- On desktop (900px and wider) the map is a true five-column building, with boards and outside bodies below and the tray on the right. Arrows are an inline SVG layer drawn from the same layout table.

### Default view (sketch)

Names and tags are as of the end of the year range. The colored spines from seat chips to pillars aren't shown here.

```mermaid
flowchart TB
  V["0 · Nutley voters<br/>elect 5 commissioners every 4 years<br/>separately elect the Board of Education"]
  subgraph R1["1 · Board of Commissioners: votes on ordinances, resolutions, contracts, bill lists"]
    direction LR
    K["Kelly<br/>Mayor"] ~~~ E["Evans<br/>Deputy Mayor"] ~~~ P["Petracco"] ~~~ S["Scarpelli"] ~~~ T["Tucci"]
  end
  SB["Serves the whole Board<br/>Clerk · Attorney · Professionals (n)"]
  subgraph R2["2 · Five pillars: each run by one commissioner"]
    direction LR
    PAH["Public Affairs<br/>and Health"] ~~~ RF["Revenue<br/>and Finance"] ~~~ PS["Public<br/>Safety"] ~~~ PW["Public<br/>Works"] ~~~ PPP["Parks and<br/>Public Property"]
  end
  subgraph R3["3 · Appointed boards: each chip says who appoints"]
    direction LR
    PB["Planning Board"] ~~~ ZBA["Zoning Board"] ~~~ LIB["Library Trustees"] ~~~ STC["Shade Tree"] ~~~ OTH["HPC · Board of Health<br/>One Nutley"] ~~~ NYS["Not yet sourced<br/>Rent Leveling"]
  end
  BOE["4 · Board of Education<br/>separately elected"]
  OUT["5 · Outside bodies<br/>Essex County · PVSC · JIF · water · NJ DCA · NJ DOE"]
  TRAY["6 · Private parties<br/>Pick something to show"]
  V --> R1
  V --> BOE
  R1 ~~~ SB
  R1 ~~~ R2
  R2 ~~~ R3
  R3 ~~~ BOE
  BOE ~~~ OUT
  OUT ~~~ TRAY
```

### Around the map on the home page

- **Header:** "Nutley Civic Map: independent research, not a Township publication", plus "Data through <last meeting date>".
- **Explainer (three sentences):** "Nutley has no separate mayor's office or council. Five elected commissioners do both jobs: together they vote as the Board of Commissioners, and each one runs a department. The Mayor is one of the five, chosen by the commissioners."
- **Question cards:** a fixed set that doesn't depend on any one deal: "Who decides?", "Who appoints the boards?", "Where does the money go?", "Township property purchases and redevelopment sites", "What did the Board do at its last meeting?"
- **Latest meeting strip:** up to 3 items from the most recent Board meeting, picked by a fixed rule: adopted ordinances first, then resolutions with the largest stated amount, ceremonial items excluded, ties broken by number. Never picked by hand.
- **Footer:** grade legend, About and Fact check links, and the disclaimer.

## 3. Filters

**The controls:**
- **Show:** one lens at a time, chosen from a sheet of large buttons.
- **Year:** "All 2021–2026" (the default) or a single year. Under All, each sheet shows a small per-year sparkline.
- **Focus:** tap a box to narrow the tray and sheet to it.
- **More:** hidden by default. It holds:
  - evidence grades (A, B and C on; C drawn dashed; D and X never drawn)
  - "include pass-through money" (off)
  - "include ceremonial resolutions" (off)
  - "include lines from bill lists whose totals didn't match" (off)
  - "show items not yet hand-reviewed" (on, with an "auto-parsed" marker)

**Shared rules:**
- A box with nothing under the current lens fades to 35% but stays in place.
- Every badge names its amount kind and opens the list behind it.
- Once the payee review is done, map badges count reviewed counterparties only.

| Filter | What it selects | How the map changes | Data (repo source → published bundle) |
|---|---|---|---|
| How it's organized (default) | Structure only | Voters arrows, "Appointed by" text on board chips, the Mayor tag for the year, coverage strip. No badges | `data/entities.csv`, `map_layout.csv`, `mayors.csv`, `seats.csv` → `core.js` |
| Laws (ordinances) | Ordinances, with the introduced and adopted stages grouped under one number | Seat chip badges for the sponsoring commissioner ("12 introduced · 11 adopted"). The roof shows the total adopted. The tray lists the 5 most recent adopted ordinances in plain words. Sub-chips by topic, labelled "our keyword guess" | `research/actions.csv` + `data/action_overrides.csv` → `counts.js`, `actions-YYYY.js` |
| Resolutions | Resolutions (ceremonial off) | Pillar badges count resolutions brought by each department. The roof shows "n on agenda · n confirmed adopted". No lines. The sheet says "Brought by this department; decided by all five commissioners." Sub-chips by parsed category (keyword guess) | Same as Laws |
| Contracts and awards | Contracts and purchases, change orders, bid authorizations, professional appointments | The roof badge shows awards made by the Board ("n awards · up to $X authorized"). Up to 8 arrows run from the roof to the top tray firms. Each firm row carries the requesting department's colored tag and its procurement tag where the title states one (fair and open, non-fair and open, emergency, change order). No arrows from pillars | `actions.csv` + `data/action_entities.csv` → `counts.js`, `actions-YYYY.js` |
| Payments (bill lists) | Bill-list lines, with pass-through and unmatched-total lines excluded by default | Each pillar gets a bar labelled "bill-list section · $X paid per bill lists", with sections assigned to pillars only through the reviewed `sections.csv` (the Water Utility shows under the pillar that file assigns). The roof shows "Bills approved at N meetings" with the fixed note "The Board approves each bill list as a whole." Outside bodies get dollar badges. A grey note always shows what was excluded. The tray lists the top payees. No lines | `research/payments.csv` + `data/payee_map.csv` + `data/sections.csv` → `counts.js`, `money.js` |
| Appointments | Board seats and appointment ties | Up to 8 authority arrows: from the chip holding the Mayor tag (office of Mayor) to Planning Board and Library; from the roof to Zoning Board, Clerk, Attorney and professionals; from the Director of Parks & Public Property to Shade Tree. Boards in the not-yet-sourced slot get no arrow. Board chips show "seats filled / total" as of the date. B and C arrows are dashed and marked pending | `data/seats.csv`, `mayors.csv`, `relationships.csv` → `core.js` |
| Land use | Planning, Zoning and Historic Preservation applications; redevelopment designations, plans and zoning ordinances | Those three boards light up with "heard · decided" badges. The roof counts designations, plans and zoning ordinances. Pillars fade. The tray lists commercial and redevelopment sites with the applicant and the representing attorney or planner, then "Residential applications (n)" as a count only | `research/land_use.csv`, `board_files.csv` → `landuse.js` |
| PILOTs and redevelopment | PILOT agreements, billings by year, and PILOT or redevelopment actions | One arrow per site, from the site to the roof, labelled "PILOT billed by the Township · $X · year · agreement ends YYYY". The sheet lists the approving ordinances and notes that the Tax Collector's office collects. No arrow to the Revenue & Finance pillar. The roof counts PILOT and redevelopment actions | `data/pilots.csv`, `pilot_billings.csv`, `actions.csv` → `core.js`, `money.js` |
| Votes and abstentions | Abstention and recusal remarks in the minutes (48 so far), plus roll calls where they are parsed | Seat chips get split badges: "routine" (approving minutes of a meeting the member missed) and "on an item". Recusals with a stated reason get a separate mark. The tray shows recent item abstentions with the quoted line. A coverage note says "minutes parsed for N of M meetings". No lines. Never shows "unanimous" or vote counts for unparsed roll calls | `research/abstentions.csv` → `abstentions.js` |
| Documented ties | Graded A, B and C ties | Sub-chip "Outside roles" (on by default): serves-on and chairs lines from officials to outside bodies. Sub-chip "Family ties" (a second tap, with an explainer): each kinship tie is drawn only together with the Township action it attaches to, labelled "Township action involving a documented relative". Every line carries a grade pill. At most 8 lines | `data/relationships.csv` → `core.js` |
| Year | 2021–2026 or one year | Changes badges, the Mayor tag, and the as-of names | All of the above |
| Focus | One box | Narrows the tray and sheet; adds "Clear focus ×" | Same bundle as the lens |

**Rules for keyword sub-chips:**
- Category sub-chips always say "our keyword guess".
- Hand fixes go in `data/action_overrides.csv`.
- Known mis-tags must be fixed before the Land use lens and the Ordinances sub-chips ship. For example, ceremonial resolutions are currently tagged "land use or zoning".

**Links that carry a view:**
- The address keeps the view: `index.html#<lens>/<year>/<focus>+<subchip>`, for example `#contracts/2025/public-works` or `#resolutions/2024/revenue-finance+grants`.
- Missing parts fall back to the defaults, and unknown keys fall back to the structure view.
- `actions.html` and `money.html` read the same keys, so "See all" keeps your selection.
- The browser remembers your last lens and year only when the link has no fragment. If storage is blocked, the page still works.

## 4. Detail pages

**Shared frame for every detail page:**
- a breadcrumb back to the map that keeps the lens
- the title and a one-sentence plain description
- a "Key facts" strip of 3–4 linked numbers, each with its amount kind
- sections as folded cards with a count in each heading (the first two open on phones)
- a correction banner when one applies
- "Sources and corrections" as the last section
- the footer disclaimer with the "data through" date

Every list item shows a grade pill, a source chip and its S# tags.

### 4.1 Office page (`office.html#public-safety`, five pages)

1. **Two jobs, one person:** one of five Board votes, and Director of the department. Term, years as Mayor or Deputy Mayor, and the official bio link.
2. **What the department runs:** divisions, named heads and statutory officers with their appointing resolutions, staff counts by job title.
3. **Brought to the Board:** ordinances and resolutions by topic (keyword guess) and year, the latest 10, and a link to the filtered list.
4. **Money:**
   - bill-list section spending by year, labelled "bill-list section", with pass-through shown separately
   - the top 10 payees
   - awards this department requested, shown as "authorized up to", next to "paid per bill lists" and never added to it
5. **Appointments this office makes alone,** for example Shade Tree for the Director of Parks & Public Property. Appointments by the office of Mayor appear here only for the years this commissioner held it.
6. **Outside public roles,** graded.
7. **Abstentions and recusals:** routine vs on an item, with quotes.
8. **Documented family ties:** shown only if a tie meets the rule, as a decision pair, behind an explainer.
9. **Sources and corrections:** any C## that involves this office or person.

### 4.2 Body page (`body.html#planning-board`, also outside bodies and the BOE)

1. **What it decides,** in plain language.
2. **Seats:** class, holder, appointed by (office), appointing action, term end, vacancies. Or "appointing authority not yet sourced".
3. **Members and officers:** board attorney, engineer and planner, with their appointing resolutions.
4. **Applications and decisions (land-use boards):** by date, relief and decision. Commercial applicants and their professionals are named. Residential applications appear as "Residential application" with no name or address.
5. **Money between this body and the Township,** by amount kind: for example the library tax, BOE lease and shared services, PVSC sewer charges, JIF premiums.
6. **Oversight relationships:** DCA over the budget, the DOE monitor over the BOE.
7. **Meeting files by year,** linked to meeting pages, with a coverage strip.
8. **Ties and sources.**

### 4.3 People directory (`people.html#municipal-clerk`)

Groups:
- the five elected commissioners, with Mayor and Deputy Mayor years
- an "Office of Mayor" card listing appointments by term and holder
- officers serving the whole Board
- department heads and statutory officers
- board members, by board
- professionals under contract (firm, role, years, appointing resolution)

Each card shows the role, appointed by, term, grade and ties. Rank-and-file staff appear only as counts by title. Someone who is both a staff member and a board member is named only in the board-member role.

### 4.4 Where the money goes (`money.html#2025`)

1. **Explainer:** about $722M was paid on bill lists from 2021 to 2026. That includes money Nutley collects and passes on: about $356M of school tax and about $106M of county tax, plus pensions, health benefits and debt service.
2. **Spending by bill-list section and year,** pass-through excluded.
3. **A "Passed through" panel,** by class.
4. **Top 25 payees** with their section split.
5. **PILOT billings** by site and year, labelled "billed".
6. **A payee search** across all 2,231 payees. Individual payees are shown as one row.
7. **"How we counted":** 128 bill lists. Lines from bill lists whose parsed totals didn't match the printed totals are excluded by default and marked "check" (currently 986 lines from 4 lists).
8. **"Download this view (CSV)"** with redacted titles.

### 4.5 Payee page (`payee.html#pennoni-associates`)

These pages are made for payees with at least $100k, any award resolution, or any tie. Everyone else is a row on `money.html`.

1. **What they are,** from documents, and their class (vendor, professional, regional authority, pass-through).
2. **Paid per bill lists,** by year and section, plus the payee names seen on bill lists.
3. **Awards and appointments:** resolutions with ceiling ("up to"), contract type and procurement method.
4. **Award and payment matching:**
   - A payment is linked to an award only where a PO number or an explicit reference in a document joins them.
   - Everything else appears in two separate tables, with no link between them.
   - Yearly "authorized up to" and "paid" totals sit side by side and are never added together.
5. **Appearances before boards** (representing or applying).
6. **Owners or principals,** only where an official filing names them.
7. **Ties.**
8. **Bill-list lines,** 50 at a time, loaded on request.
9. **Sources.** Campaign-finance contributions are added here in Phase 8.

### 4.6 Deal and topic page (`deal.html#777-bloomfield`)

Every deal and topic page uses one fixed template. Each page is defined as a saved view (lens plus filter) and a list of pinned record IDs. New matching actions and payments therefore appear on their own, flagged "added since this page was written" until reviewed. You review each page before it is published. The heading names the subject and never makes a claim.

0. **Reading note at the top:** "This page lists documented actions. Being named here means a person or company appears in a document about this matter; it does not suggest wrongdoing."
1. **In one paragraph:** a neutral, dated summary.
2. **What the documents show:** numbered facts, one claim per sentence, each ending in a source chip. Facts from two documents are never merged into one sentence.
3. **Step by step:** numbered, dated cards, each with its own source. Where a link between steps is not documented, the page shows a gap labelled "not established". There is no diagram linking a person to a parcel through an LLC.
4. **Who is named here and why:** a table of entity, role in this matter, source.
5. **Decisions and votes:** for each action, the department that brought it, the body that acted, its status, and the roll call or "Vote record not located", plus abstentions with quotes.
6. **Money, by kind:** purchase price, authorized up to, paid per bill lists, billed, budgeted. Never added together.
7. **What the Township has said:** verbatim official statements, labelled as the Township's account.
8. **Context:** labelled background with its own sources, such as how a PILOT works. It is never applied to a person.
9. **Open questions,** written as missing documents, each with what it would settle.
10. **Corrections:** cards for the related C## items.
11. **Sources.**

**Specific requirements:**
- **777 Bloomfield Ave / 413 Kingsland St:**
  - C06 appears as a correction card: the research files named 777 Partners LLC. Ord. 3575 names 777 Nutley, LLC and 413 Nutley, LLC as the sellers. The Aug 2025 subdivision applicants were 777 Nutley, LLC and 789 Bloomfield C95, LLC. No document names 777 Partners LLC. The deed or closing statement stays listed as an open question for the full ownership picture.
  - C15 is now settled and goes under "Decisions and votes", not open questions. The Jan 7, 2025 verbatim minutes record Comm. Tucci answering "Abstain" on Ord. 3574 (the .8M appropriation and M bond ordinance), Ord. 3575 (the acquisition) and Res. 1-25 (the installment purchase agreement). Ord. 3575's own Record of Vote shows 4 Yes and 1 Not Voting.
- **Pay-to-play repeal (Ord. 3539):**
  - A plain dated table of awards with procurement method.
  - The fixed note "Timing alone does not show a link between events."
  - No before-and-after counts.

### 4.7 Board actions list (`actions.html#R-361-25` or `#resolutions/2024`)

- **Search:** number, words, firm, street (commercial sites only).
- **Lens chips** that match the map.
- **Each row:**
  - number and date
  - plain status ("On agenda", "Adopted, confirmed in minutes", "Introduced; hearing <date>", "Adopted, ordinance posted")
  - "Brought by: <department>"
  - topic (our keyword guess)
  - amount with its kind
  - the redacted Township title
- **An expanded row adds:**
  - a 280-character excerpt
  - agenda and document links
  - linked entities, each with its match method
  - abstentions recorded on it
  - payments joined by PO or explicit reference only
- **"Download this view (CSV)."**

### 4.8 Meetings index and meeting page (`meetings.html`, `meeting.html#BOC-2025-12-16`)

- **Index:** one row per meeting per body, showing which of agenda, minutes, bill list and packet exist, with counts per lens. Gaps and OCR-only files are flagged.
- **Meeting page:**
  - date, body and document links
  - ordinances introduced and adopted
  - resolutions by topic, with ceremonial items folded
  - bill-list totals by section, with the totals-check status
  - abstentions and recusals quoted from the minutes
  - previous and next links
- Other boards use the same template, listing the applications heard. Residential applications appear as counts only.

### 4.9 Fact check (`check.html#S309`, `#C06`)

- Counts by verdict, and search by record number or name.
- **Each research record shows:**
  - its cells as written, with privacy redactions
  - each claim with its evidence state, quote, source and corrected value
  - links to every map item it supports
- **Correction cards** (C01–C30 plus new ones):
  - The documented fact comes first.
  - Then "The research files said … / The documents show … / Source".
  - For kinship or employment claims about private individuals or staff, the card doesn't repeat the names.

### 4.10 Sources (`sources.html#DOC-3f9a2c41b0`)

One row per cited document:
- title, body, type, date
- link status: ok, OCR scan, placeholder, or broken with HTTP code (37 broken links and 7 placeholders are known today)
- retrieval date and sha256
- everything that cites it

Every entity link elsewhere shows how it was matched (hand, exact or alias).

### 4.11 What's new (`new.html`)

One entry per build:
- meetings ingested
- new actions by lens
- status changes from "On agenda" to "Adopted"
- new and regraded ties
- new corrections
- the last meeting per body
- the build hash

### 4.12 About (`about.html#grades`)

- the grade and evidence-state legend with examples
- what counts as a source
- privacy rules
- a plain-language glossary, with statute citations for the teaching lines
- coverage gaps (missing minutes, OCR scans, NJ ELEC data pending)
- how the site is built and the address format
- how to report an error

## 5. Data model

CSV in the repo is the source of truth. The published `.js` and `.json` files are generated output only.

### IDs

IDs come from document numbers and meeting dates, never from row order. They are never reused. A retired ID goes in `data/id-retired.csv` with its replacement. Hand decisions are stored by ID, so re-parsing never loses review work.

| Thing | Format | Example |
|---|---|---|
| Entity | Existing uppercase ID plus a lowercase slug | `KELLY` / `kelly`; `PB` / `planning-board` |
| Office or role | Role ID, resolved to a person by date | `MAYOR`, `DEPUTY_MAYOR`, `DIR_PPP` |
| Board action | `R-<n>-<yy>`; `O-<n>-introduced` / `-adopted`, grouped as `O-<n>` | `R-361-25`, `O-3575` |
| Meeting | `<BODY>-<yyyy-mm-dd>` | `BOC-2025-12-16`, `PB-2025-08-27` |
| Document | `DOC-` plus the first 10 hex characters of sha1 of the canonical URL | `DOC-3f9a2c41b0` |
| Payment line | `PAY-<yyyymmdd>-<po>-<n>` (n is the line's order under that PO) | `PAY-20250916-25-00890-1` |
| Payee | `PY-<normalized name>` | `PY-pennoni-associates` |
| Tie | Existing `G/M/P/R/F##`; new ties `T####` | `G24`, `T0007` |
| Seat | `SEAT-<body>-<class>-<n>` | `SEAT-PB-IV-3` |
| Land-use application | Board file number, or `<BODY>-<date>-<seq>` | `PB-25-00008` |
| PILOT | `PILOT-<site>` | `PILOT-ON3-HMH` |
| Abstention | `AB-<yyyy-mm-dd>-<n>` | `AB-2021-10-05-1` |
| Research record, claim | `S###` (Word doc `W###` through `id-crosswalk.csv`), `S###.c#` | `S309`, `S309.c2` |
| Correction | `C##` | `C06` |
| Deal or topic | `D-<slug>` | `D-777-bloomfield` |

Five resolutions were printed with the wrong number. They keep the corrected ID, and the printed number goes in a `printed_as` field.

### Curated files (`data/`, edited by hand)

| File | Holds | Key fields | Change |
|---|---|---|---|
| `entities.csv` | People in public roles, offices, departments, bodies, firms, LLCs, sites | entity_id, slug, name, kind, branch, parent_id, privacy (name / title_only), plain_description, page, records | Extend |
| `map_layout.csv` | Fixed box positions and channels | node_id, band, order, desktop_col, phone_group, label_short | New |
| `mayors.csv` | Who held Mayor and Deputy Mayor, and when | from_date, to_date, mayor_id, deputy_id, doc_id | New |
| `seats.csv` | Board seats | seat_id, body_id, seat_class, holder_id or vacant, authority_role (MAYOR / BOC / DIR_PPP / not_sourced), action_id, term_start, term_end, doc_id, grade | New |
| `relationships.csv` | Graded ties | rel_id, source, target, rel_type, label, amount, amount_kind, date, date_end, action_ids, doc_id, quote, grade, lenses, records, supersedes, note | Extend. Re-key G24, G28, G29, F06 to `MAYOR` and G30 to `DIR_PPP` |
| `sections.csv` | Bill-list section → pillar | section_raw, pillar_id, note, doc_id | New, reviewed (for example Water Utility; health benefits listed under Parks & Public Property) |
| `payee_map.csv` | Payee spellings → payee → entity | vendor_normalized, payee_id, entity_id, display_name, payee_class, aliases, match_method | New. Top ~300 payees reviewed |
| `action_entities.csv` | Entities an action names | action_id, entity_id, role, match_method (hand / exact / alias), reviewed | New. Any link to a named person needs a hand match |
| `action_overrides.csv` | Hand fixes to parsed fields | action_id, field, value, reason | New |
| `deals.csv` | Deal and topic definitions | deal_id, kind, title, saved_view, pinned_ids, status, last_reviewed | New |
| `deal_steps.csv` | Numbered facts and steps | deal_id, n, date, actor_id, what, amount, amount_kind, action_id, doc_id, quote, grade, gap (y/n) | New |
| `deal_text/<id>.md` | Summary, Township statements, context, open questions | Each paragraph tagged with doc_ids | New |
| `pilots.csv`, `pilot_billings.csv` | Agreements; billings by year | pilot_id, site_id, entity_id, action_ids, start, end; pilot_id, year, billed, doc_id | New |
| `documents.csv` | Source registry | doc_id, url, title, body, kind, date, meeting_id, ocr, http_status, sha256, retrieved_on | New (built automatically, checked by hand) |
| `coverage.csv` | Document series per body and year | series, body, year, expected, found, ocr, note | New (built automatically) |
| `glossary.csv` | Plain definitions | term, definition, doc_id, example_action_id | New |
| `conflicts.csv` | Corrections | as now, plus entity_ids and deal_ids | Extend |
| `id-crosswalk.csv`, `id-retired.csv` | Old and new IDs | old_id, new_id, reason | Existing / new |
| `vocab/*.csv` | Fixed lists: lenses, rel_types, statuses, amount kinds, payee classes, evidence states, allowed verbs, banned words | value, label | New |

**Amount kinds,** one of which is required on every figure:
- authorized up to
- paid per bill lists
- billed
- purchase price
- authorized debt
- refund
- lease
- budgeted

### Parsed files (`research/`, regenerated by scripts)

| File | Holds | Columns added by the build (written to `build/`) |
|---|---|---|
| `actions.csv` | 2,360 Board actions | lens_tags, topic (keyword guess), status, amount_kind, redacted_title, reviewed_fields |
| `payments.csv` | 27,836 bill-list lines | pay_id, payee_id, payee_class, pass_through, pillar (from sections.csv), award_ref (only a PO or an explicit reference) |
| `abstentions.csv` | 48 remarks | abstention_type (routine / item / stated recusal / unclear), action_id, reason_quote, meeting_id |
| `land_use.csv` (new) | Applications from the board-files sweep | app_id, body, meeting_ids, site_id, applicant_id or residential, representative_ids, relief, decision, decision_date, doc_id, grade |
| `meetings.csv` (new) | One row per meeting | meeting_id, body, date, agenda_doc, minutes_doc, bill_list_doc, packet_doc, totals_check |
| `record-verification.csv`, `record-claims.csv` | 550 records, claim by claim (in progress) | verdict, grade, evidence state, corrected_value, doc_id, quote |
| `board_files.csv`, `vendor_totals.csv` | As now | none |

### How records link

| From | To | Through |
|---|---|---|
| Every tie, step, claim, land-use row and abstention | Its document | doc_id plus a quote of 300 characters or fewer |
| A document | Its meeting | meeting_id in `documents.csv` |
| An action | The Board (actor) and the department that brought it | Acting body is the Board; sponsor → department |
| An action | Firms, boards, sites | `action_entities.csv`, with match method |
| A payment line | Payee, then entity | payee_id → `payee_map.entity_id` |
| A payment line | An award | award_ref only (PO or explicit reference). Otherwise no link |
| A seat | Holder and appointing office | `seats.csv`. `MAYOR` → person by date through `mayors.csv` |
| An abstention | Meeting, and action where the transcript names the item | meeting_id, action_id |
| A research record (S###) | Ties, deals, entities | records columns |
| A correction | Entities, ties, deals | entity_ids, supersedes, deal_ids |
| A deal or topic | Actions, payments, steps | saved_view plus pinned_ids; `deal_steps.csv` |

### Published bundles (`site/data/`)

Each bundle is a `.js` file that sets `window.NUT.<name>`, with an identical `.json` copy. Pages load them with script tags, so they work in the artifact and from a local clone.

| Bundle | Contents | Loaded by | Rough size |
|---|---|---|---|
| `core.js` | Entities, layout and routes, mayors, seats, A/B/C ties, deals and steps, glossary, corrections, coverage, vocab | Every page | ~300 KB |
| `counts.js` | Lens × year × box → count, amount by kind, top-8 tray IDs | Map | ~150 KB |
| `actions-YYYY.js` | Redacted titles, excerpts, status | Actions, meeting, office pages | ~150 KB each |
| `money.js` | Section × year × class totals, top 300 payees, PILOT billings | Money, payee, office pages | ~300 KB |
| `payments-YYYY.js` | Line items | Payee pages, on request | ~0.5 MB each |
| `landuse.js`, `abstentions.js`, `meetings.js`, `records.js`, `sources.js`, `search.js` | One per topic area | The matching pages | Small |
| `manifest.json` | Build time, last meeting per body, row counts, sha256 of each bundle | What's new, footer | Small |

## 6. How evidence and corrections appear

The same visual rules apply on the map, in sheets, on pages and in lists.

**Evidence states.** Each state is shown as a glyph plus a word, never by color alone:

| State | Shown as | Comes from | May appear |
|---|---|---|---|
| Documented | Filled square, "A · Documented" | Grade A; claim supported | Everywhere. Solid line on the map |
| Documented, detail pending | Outlined square, "B · Detail pending" | Grade B | Everywhere. Map items carry "pending" |
| Reported | Dashed square, "C · Reported" | Grade C (press, or strongly implied) | Everywhere. Dashed line on the map |
| Corrected value | Arrow glyph, "old → new" | Claim corrected | Detail pages, Fact check. The map shows only the corrected value |
| Not established | Hollow circle | Grade D; unsupported; unverified | Fact check and deal pages only (gaps, open questions) |
| Contradicted | Slashed circle | Grade X | Fact check and deal pages only (correction cards) |
| Characterization | Quote-mark glyph | Opinion or motive wording in the research files | Fact check only |

**Other display rules:**
- **Source chip:** document type, body and host, for example "Resolution 361-25 · Board of Commissioners · PDF". Tapping it opens the verbatim quote (300 characters at most), the date, the page and "Open document". Scanned documents add "machine-read scan; names and numbers may be misread". An OCR-only fact can't be graded A until a second document confirms it.
- **Status words for actions:**
  - "On agenda"
  - "Adopted, confirmed in minutes"
  - "Adopted, ordinance posted"
  - "Introduced; public hearing <date>"

  An agenda listing is never called passed.
- **Amounts:** every figure carries its kind ("up to $X authorized", "$X paid per bill lists", "$X billed"). Figures of different kinds are never added together.
- **Auto-parsed fields:** a parsed category, sponsor, counterparty or amount that hasn't been hand-reviewed gets a dotted underline and "auto-parsed" in its tooltip.
- **"How we counted":** every total carries this link. For example: "Sum of N lines from M bill lists; totals matched on K of M."
- **Record tags:** a small `S309` tag on any item drawn from the research spreadsheet, linking to its Fact check entry.
- **Correction banner:** a quiet line at the top of any page whose subject has a C##: "One claim about this in the original research did not hold up", linking to the correction card.
- **Absence is written out:** "Vote record not located", "No document found", "Not yet checked", "Coverage begins 2021". A coverage strip appears on the map, the actions list and the money page.
- **Privacy shows as a visible absence:** "[resident]", "Individual payee (name withheld)", "Personnel matter (employee by title)", count-only tray rows. The Township document stays one tap away.
- **Neutral wording:**
  - Verbs come from a fixed list: awarded, appointed, introduced, adopted, abstained, recused, represented, applied, paid, billed, sold, leased, owns, serves on, chairs.
  - The build fails on banned words: corruption, cartel, machine, crony, cronyism, patronage, kickback, scheme, rigged, illegal, unlawful.
  - There are no scores, rankings of officials, or tie counts per person.
- **Footer on every page:** "Independent research by a Nutley resident from public Township records. Not a Township publication. Data through <date>. Spotted an error? <how to report>."

## 7. Build pipeline

The flow is: fetch → parse → enrich → human review → validate → layout check → build → screenshot check → publish and commit.

All scripts use the Python standard library only, run with `python3 -I`, take paths as arguments, and are safe to re-run.

| Step | Script | Reads | Writes |
|---|---|---|---|
| 1. Fetch | `fetch_sources.py`, `cache_tool.py` (existing) | Township meeting pages | Local document cache (outside the repo) |
| 2. Parse | `parse_actions.py`, `ocr_scanned.py` (existing) | Cache | `research/*.csv` |
| 3. Enrich | `enrich.py` (new) | `research/`, `data/` | `build/*.csv` and `build/review.md` |
| 4. Validate | `validate.py` (new) | `data/`, `build/` | Pass or fail, with a list of problems |
| 5. Layout | `layout.py` (new) | `map_layout.csv`, ties | Pre-computed arrow routes, or a failure |
| 6. Site | `build_site.py` (new) | All of the above | `site/*.html`, `site/site.css`, `site/site.js`, `site/data/*` |
| 7. Repo pages | `build_md.py` (replaces `build_maps.py`) | Same bundles | `analysis/maps/0-branches.md`, `analysis/pages/...` |
| 8. Screenshots | `qa_site.py` (new) | `site/` | Screenshots at 390px and 1280px, light and dark |
| 9. Publish | Artifact publish | `site/index.html` plus every other file | The same artifact URL every time |

**What `enrich.py` does:**
- applies `action_overrides.csv`
- tags each action with its lenses
- sets adoption status from minutes and posted ordinances
- matches names to entities (recording the match method)
- classifies payees and pass-through money
- assigns bill-list sections to pillars through `sections.csv`
- classifies abstentions
- builds the meetings, land-use, documents and coverage tables
- redacts private individuals:
  - names not in `entities.csv` inside refund, raffle, personnel and residential items
  - street addresses outside commercial sites
  - medical or leave wording

It writes everything a person should check to `build/review.md`: unmatched payees, new payees over $25k, new abstentions and appointments, low-confidence matches, and every redaction.

**The build fails when any of these is true:**
- **Missing evidence:**
  - A tie, step, claim, figure or action status has no doc_id, grade or quote.
  - A quote runs over 300 characters.
  - A sentence in a deal page's facts section has no source chip.
- **Ungraded material shown:** a grade D or X item is set to show.
- **Family ties:**
  - A kinship tie lacks a document stating the kinship.
  - A kinship tie lacks the decision it pairs with.
- **Privacy:**
  - A title-only person, an individual payee or a residential applicant is named in any output.
  - A street address is attached to an individual.
- **Wording:** a banned word appears in any generated text.
- **IDs:**
  - an ID is dangling
  - a slug is duplicated
  - an ID changes without an `id-retired.csv` entry
- **Matches:** a link to a named person lacks a hand match.
- **Wrong appointer:** an appointment tie starts from a person where the document names an office, unless a document records that person acting.
- **Inferred payment links:** a payment is linked to an award without a PO or an explicit reference.
- **Amounts:**
  - A figure has no amount kind.
  - Any total mixes amount kinds.
  - A badge doesn't name its kind.
- **Map counts:** `counts.js` doesn't equal the totals recomputed from the actions and payments bundles, for every lens × year × box.
- **Map lines:**
  - An arrow crosses a box it doesn't connect.
  - A view has more than 8 arrows.
- **Size:**
  - A data file exceeds 5 MB.
  - A repo Mermaid diagram exceeds 30 nodes (tables carry the rest).
- **Legacy explorer:** `network.html`, if it is kept, isn't built from the same bundles or doesn't pass the same checks.

Warnings, which don't stop the build:
- unmatched payees over $5,000
- auto-parsed counterparties over $50,000
- unclassified abstentions

`qa_site.py` fails on horizontal scroll or console errors.

**Loading data:** pages load the `.js` bundles with script tags, so first paint works in the artifact preview and from a local copy. A `--inline` option embeds all data in each page in case script loading is blocked. The first private publish confirms which method works.

### Repo vs published pages

| Lives in | What |
|---|---|
| Repo only | `data/`, `research/`, `scripts/`, the `build/` CSVs and `review.md`, document cache settings |
| Both (same build) | `site/` (pages and bundles, so the map also opens from a clone); `analysis/` Markdown and Mermaid with the same doc links, grades and S# tags |
| Published artifact | `site/index.html` plus every other page, `site.css`, `site.js` and `site/data/*`, private until you choose to share |

`manifest.json` carries a data hash. The commit message and the published build carry the same hash, so you can tell which commit any published page came from.

### After each Board meeting (about twice a month)

1. Fetch the new meeting files.
2. Run the parsers.
3. Run `enrich.py`.
4. Read `build/review.md` and fix `payee_map.csv`, `sections.csv` or `action_overrides.csv`. Approve every redaction.
5. Run `validate.py` and `layout.py`. Fix anything that fails.
6. Build the site and the repo pages, then run `qa_site.py`.
7. Read the What's new page for the build. Review any deal page flagged "added since this page was written".
8. Commit with "Data through <date> · <hash>".
9. Republish to the same artifact URL.

Ties, deal steps, seats and Mayor terms change only through hand edits to `data/*.csv`, never automatically.

## 8. Phases

### Phase 0: Data foundations
Starts after the verification files and the sweep ties land.
- **Output:**
  - extended `entities.csv`
  - new `map_layout.csv`, `mayors.csv`, `seats.csv`, `sections.csv`, `payee_map.csv` (top 300 payees), `action_overrides.csv`, `documents.csv`, vocab files
  - re-keyed G24, G28, G29, F06 and G30
  - `enrich.py` and `validate.py`
  - the first `build/review.md`, cleared
- **Done when:**
  - `validate.py` passes with 0 errors on the 88 existing ties plus the accepted sweep ties
  - every tie has a doc_id, grade and quote
  - the 5 misprinted resolutions carry `printed_as`
  - no appointment tie names a person where the document names an office
  - the review list has no open privacy items

### Phase 1: Structure-only first version (private)
- **Output:**
  - the map with the "How it's organized" lens, the Year control and the coverage strip
  - the five office pages (structure sections), body pages (seats and roles) and `people.html`
  - `about.html`, `sources.html`, and the corrections cards on `check.html`
  - `analysis/maps/0-branches.md`
- **Done when:**
  - the Mayor tag and as-of names are right for every year 2021–2026
  - the route check passes
  - `qa_site.py` shows no horizontal scroll or console errors at 390px and 1280px, light and dark
  - data loads in the artifact preview and from a local clone
  - you have reviewed the structure, wording and evidence chips and signed off

### Phase 2: Board actions and appointments
- **Output:**
  - the Laws, Resolutions and Appointments lenses
  - `actions.html` with search and CSV download
  - the meetings index and meeting pages
  - the What's new page
  - adoption status from minutes and posted ordinances
- **Done when:**
  - for 20 sampled lens/year/focus states, map badge totals equal the `actions.html` totals
  - the `counts.js` consistency check passes
  - known keyword mis-tags are fixed before the sub-chips ship
  - no agenda-only item is shown as adopted

### Phase 3: Money
- **Output:**
  - the Contracts, Payments and PILOTs lenses
  - `money.html` with the pass-through explainer
  - payee pages
  - a reviewed `sections.csv`
  - `pilots.csv` and `pilot_billings.csv`
- **Done when:**
  - the amount-kind check passes everywhere
  - for 20 sampled states, map totals equal the `money.html` totals
  - pass-through and unmatched-total lines are excluded by default and shown in the grey note
  - every payment-to-award link has a PO or explicit reference
  - the top 300 payees are reviewed
  - no individual payee is named

### Phase 4: Land use and boards
- **Output:**
  - `research/land_use.csv` from the board-files sweep
  - full body pages for all boards and outside bodies
  - the Land use lens
- **Done when:**
  - every commercial application has its decision document, or "not located"
  - residential applications appear only as counts
  - no board sits under a guessed appointing authority

### Phase 5: Deals and topics
- **Output:**
  - `deals.html`
  - deal pages in this order: 777 Bloomfield/413 Kingsland, ON3/Prism with the HMH PILOTs, pay-to-play repeal, then Diamond Spring/35 Evergreen, the Commission Chambers, and Block 3100/Franklin Ave
- **Done when, for each page:**
  - every fact sentence has a chip
  - every missing link shows as "not established"
  - C06 appears as a correction card and the Jan 7, 2025 abstentions (C15) appear under "Decisions and votes" with their quotes
  - the saved view reproduces the page's record list
  - you have approved the page

### Phase 6: Votes, ties and the full fact check
- **Output:**
  - the Votes and abstentions lens with classified abstentions
  - the Documented ties lens (outside roles first, then the family sub-lens)
  - `check.html` with all 550 records claim by claim
  - correction banners across the site
- **Done when:**
  - every abstention has a type and, where the transcript shows it, an item
  - every S### links to its claims
  - every corrected claim shows the old value, the new value and the quote
  - family ties appear only as decision pairs

### Phase 7: Upkeep and testing
- **Output:**
  - the per-meeting routine, documented
  - the repo pages at parity with the site
  - your decision on the legacy explorer carried out (decision 12)
  - a phone test with 5 residents. Tasks: find who appoints the Planning Board; find what was paid to a named firm in 2025; explain the 777 purchase in one sentence.
- **Done when:**
  - one real new meeting has gone end to end (fetch to republish), with the review taking under an hour
  - the defaults are adjusted based on what the test residents found

### Phase 8: Campaign finance (blocked on your NJ ELEC exports)
- **Output:**
  - a Donations section on payee and office pages
  - contributors marked in the tray beside award counts
- **Done when:** donations appear as dated tables beside awards, with no line or sentence joining a donation to a decision.

## 9. Risks and guardrails

| Risk | Guardrail |
|---|---|
| Treating the person as the office: G24/G28/G29/F06 credit Kelly with Mayor appointments, which misstates 2021–24 under "All years" | Appointments keyed to the `MAYOR` role and resolved by date; "Mayor (office rotates)" under All years; the build fails on person-keyed appointments the documents don't support |
| A department or commissioner looking like the acting party on contracts or PILOTs | Award lines start at the roof; the department is shown only as a tag; PILOT lines go to the roof labelled "billed by the Township"; fixed copy "Brought by this department; decided by all five commissioners" |
| Pass-through money (about $461M of school and county tax) read as Revenue & Finance spending | Excluded by default, shown in a grey panel, explained in the first sentence of `money.html` |
| A bill-list section read as the department that benefited (for example health benefits under Parks & Public Property) | Labelled "bill-list section" everywhere; mapped to pillars only through the reviewed `sections.csv`; fixed note "The Board approves each bill list as a whole." |
| Mixing amount kinds (authorized, paid, billed, purchase price) | A required amount kind on every figure; the build blocks cross-kind totals; side-by-side display, never added |
| Inferred links presented as fact (same vendor, award "possibly related") | Removed. Payments link to awards only by PO or explicit reference; otherwise separate tables |
| Agenda items read as passed (2,131 actions not yet confirmed adopted) | Plain status words; adoption confirmed from minutes; the confirmed share shown on the roof badge |
| Abstentions read as wrongdoing | Split into routine and on-an-item; fixed copy; reasons quoted, never inferred; no "unanimous" or counts for unparsed roll calls |
| Chains read as cause and effect (person → LLC → parcel; awards before and after a repeal) | No chain lines; numbered, separately sourced steps with "not established" gaps; plain dated tables with "Timing alone does not show a link between events." |
| Guilt by proximity on the map | Fixed layout by structure only; constant box size; arrows only from documents; at most 8; route-crossing check; no surname groupings; caption under the map |
| Home-page choices looking selective | Question cards fixed and generic; latest-meeting items chosen by a fixed rule; all phone pillar cards collapsed equally |
| Private individuals exposed (refunds, raffles, personnel, residential applicants, individual payees) | Rule-based redaction, every redaction listed in `build/review.md`, validator checks before every publish, count-only tray rows |
| A person who is both staff and a board member named in the staff role | Named only in the public role; the validator checks title-only entities across all text |
| Keyword categories and name matching wrong in places | "Our keyword guess" labels; overrides by ID; the auto-parsed marker; match method shown; hand match required for named people; known mis-tags fixed before sub-chips ship |
| Coverage gaps read as inactivity (2020, missing minutes, OCR-only boards) | Coverage strips; absence written out; `coverage.csv` built every time |
| OCR misreads | OCR flag on the quote; a second source required before grade A |
| Pages failing to load in the artifact or from a clone | Script-tag bundles with a `--inline` fallback; confirmed in Phase 1 |
| Repo and site drifting apart; broken source links (37 today) | One build makes both; a shared hash; `sources.html` with link status, sha256 and quotes |
| The legacy explorer bypassing the checks | Retired, or rebuilt from the same bundles under the same checks (decision 12) |
| Topic pages drifting into conclusions | Fixed template, reading note, banned-word check, chips on every fact sentence, your review before publishing |

## 10. Decisions for you

1. **Site name.** Options: "Nutley Civic Map", or a title you choose. *Recommended:* "Nutley Civic Map", with the subtitle "Independent research from public records. Not a Township publication."
2. **Year shown when the map opens.** Options: All 2021–2026, or the current year. *Recommended:* All 2021–2026, with the as-of names set to today.
3. **Private individuals** (residential land-use applicants, resident refunds, individual payees). Options: count-only rows with no names or addresses, or leave them out entirely. *Recommended:* count-only rows, so the gap stays visible.
4. **Grade C (press-only) ties on the map.** Options: shown dashed by default, or shown only on detail pages. *Recommended:* dashed by default, each with a grade pill.
5. **Ceremonial resolutions (296).** Options: hidden by default with one tap to include, or always shown. *Recommended:* hidden by default.
6. **Board of Education coverage.** Options: only its dealings with the Township (lease, shared services, school tax, state monitor), or its own decisions too. *Recommended:* dealings with the Township only, since it is separately elected.
7. **Order of the first deal and topic pages.** *Recommended:* 777 Bloomfield/413 Kingsland, ON3/Prism with the HMH PILOTs, the pay-to-play repeal, then Diamond Spring/35 Evergreen, the Commission Chambers, and Block 3100/Franklin Ave.
8. **The researcher's original cell text on the Fact check page.** Options: show it with privacy redactions next to each verdict, or show only verdicts and corrected values. *Recommended:* show the redacted original text, so readers can see exactly what changed.
9. **"Context" sections on topic pages.** Options: allowed, quoting relevant law (for example how PILOTs work) and never applied to a person, or Township documents only. *Recommended:* allowed, labelled and separately sourced. Ethics-law commentary is left out either way.
10. **Years before 2021.** Options: start everything at 2021, or include the 2019–2020 Planning and Zoning Board files with a coverage note. *Recommended:* include the 2019–2020 land-use files with the note. Backfilling 2019–2020 Board of Commissioners actions can come later if you want it.
11. **How readers report an error or send a document.** Options: an email address you name, comments on the artifact, or a GitHub issue link. *Recommended:* an email address you name, since people you share a private link with may not have GitHub access or comment rights.
12. **The old network explorer (`analysis/explorer.html`).** Options: retire it once the Documented ties lens ships, or rebuild it as `network.html` from the same bundles under the same checks. *Recommended:* retire it, and keep it in the repo marked as superseded.
13. **Who can see the site.** Options: a private link you share selectively, or public. *Recommended:* private and selective for now. Going public means a full privacy pass of `build/review.md` before every publish.
14. **Copies of Township PDFs.** Options: links, quotes and checksums only, or also publish copies in case links break. *Recommended:* links, quotes and checksums only. We can revisit if more links break.