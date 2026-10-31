# Plan for the final version: the graphs that carry the case, and how to make it clean

Prepared October 30, 2026, at the publisher's request: identify the best way to highlight the information with graphs, and make sure the final version can be clean. **This is a plan. Nothing in it has been built yet.** The decisions in section 7 come first.

## 1. Where the page is now

Measured on the current draft:

| Measure | Now | Target for the final |
|---|---|---|
| Page height, desktop | 36,800 px, 18 sections | about 15,000 px open; everything else collapsed |
| Page height, phone | **60,700 px** | under 25,000 px |
| Charts | 21, plus 6 tables | 9 lead graphics, each answering one question; the rest folded away |
| Where the strongest material sits | "Our view" is the 15th of 18 sections | the five proofs first, right after a one-minute summary |

The page grew by adding sections as the research grew. It now reads like a research notebook: everything is there, but a resident has to dig for the five things that matter. The final version should read like a case: short, in order, with each claim shown once, clearly.

## 2. The story the final version tells

The spine is the five proofs in `explaining-the-case.md`. Each can be checked by any resident with one document. The page opens from residents' own concerns, which are also the way into the proofs.

| Order | Section | Its one job | Lead graphic |
|---|---|---|---|
| 0 | Header | The stance in one line, the "as of" date, "every number links to the Township's own record" | none |
| 1 | **The case in one minute** | Five numbers, one per proof, each opening its section | 5 stat tiles (G1) |
| 2 | **What you asked** | Residents' concerns, and what the record answers | concerns bars (G2) |
| 3 | Proof 1: 777 Bloomfield Avenue | How much, and when | price ladder (G3) and paid-before-title timeline (G3b) |
| 4 | Proof 2: "I recused myself" | What was said against what was done | said/did panel (G4) |
| 5 | Proof 3: The missing minutes | Is Nutley unusual? | neighboring-town bars (G5) |
| 6 | Proof 4: The flood study | Promised, paid, not posted | flood timeline with money paid (G6) |
| 7 | Proof 5: Kingsland Street and ON3 | Years of talks, then six weeks of 5-0 votes | ON3 timeline with a zoom on mid-2025 (G7) |
| 8 | Also on the record | Change orders, the government-relations retainer, gifts near contracts, staff hired through their own firms | G8, G9 (each section collapsed) |
| 9 | Who acted | All five commissioners on the record | who-introduced strip (G10) |
| 10 | What we checked and did not find | Limits, stated plainly | none |
| 11 | What you can do | Questions for a Board meeting, records requests, agencies | none |
| 12 | Reference (all collapsed) | Tax bill, departments, suppliers, committees, donor timelines, family, One Nutley, all findings, the map, glossary, sources and method, corrections | the existing charts, unchanged |

Each proof section has the same five parts, in the same order:
1. the headline;
2. the lead graphic;
3. three sentences of explanation;
4. **Check it yourself:** the one Township document, linked;
5. **Their side**, then **What is still not public**, with the records request that would settle it.

## 3. The graphics

Rules for every graphic, from the page's chart rules and the data-visualization checks:
- **The headline states the finding** with its number. A chart's title is never just a topic.
- **Color has one meaning each:** orange is the point, gray is context, blue is the Township's own money or action. No other colors.
  - Orange and blue pass the colorblind checks in both themes, at a distance of about 25.
  - Gray is a deliberate neutral, with low contrast (1.75:1 light, 1.93:1 dark). So **every gray mark carries a printed value, and every chart has a table view.** This is a rule, not an option.
- **Direct labels** on the marks; a legend only when there are two or more colors.
- **Every graphic has a source line** with its grade and the evidence chips, and a "Show as a table" drop-down.
- **Phone first.** Each graphic is checked at 390 px wide: no sideways scrolling, and labels never overlap.

| # | Graphic | Form, and why | Draft headline (numbers verified) | Data | Status |
|---|---|---|---|---|---|
| G1 | **Five stat tiles** | A single number is clearer than a chart for a summary: one big number, one line, one link | "$1.8M → $9.8M" · "3 Aye votes" · "9 of 25" · "$85,000, no report" · "6 weeks, all unanimous" | TL16, F001, F014, V019, AR01, AR35, RC14, RC27, OC18 | New |
| G2 | What residents raise | Ranked bars, by number of different speakers; the two topics missing from the Mayor's address in orange | "Residents most often raise development, traffic, schools and safety" | `public-comment-topics.csv` | Exists. Trim to the top 8 plus "others"; sub-themes stay in their drop-down. |
| G3 | 777: every value on one scale | Ranked bars in time order (a ladder): the clearest way to show the gap | "A year after the group paid $1.8 million, the Township agreed to pay $9.8 million" | TL, F rows | Exists. Keep as the lead graphic. |
| G3b | 777: paid before title | A timeline with a running total and a shaded span with no deed | "The Township paid $9.03 million in eight months; the State's file shows no deed to the Township" | `payments.csv` | Exists. Second graphic in the section. |
| G4 | **Said against did** | Not a chart. On the left, the quotation; on the right, three vote cards (date, amount paid, "Aye") | "'I recused myself from every vote' — the minutes show three Aye votes that paid the sellers $3.18 million" | V019 (the quotation and the votes), V007, V009, V014 | New |
| G5 | Minutes, three towns | Bars, Nutley in orange, 2024 and five years together | "In 2024 Nutley posted minutes for 9 of 25 meetings; Belleville 17 of 17; Lyndhurst 14 of 14" | `minutes-benchmark.csv` | Exists. Make it the lead graphic; the six-board minutes grid moves into a drop-down. |
| G6 | Flood study in time | The existing dated strip, plus a thin running total of money paid under it | "$85,000 paid; the report was due within a month; four years later it is not posted" | RC14 to RC27 | Exists. Add the money paid. |
| G7 | **ON3: years, then six weeks** | A timeline in two parts: 2021 to 2024 compressed on the left, then a zoomed panel of June 3 to July 15, 2025 with the tally on each vote ("5-0", or "4-0, one absent" for the escrow payment) | "Years of lawsuits and talks, then in six weeks: a settlement, two zones, a street, a redeveloper and a $177,996.71 payment, every vote unanimous" | `case-on3-timeline.csv`, RC rows | New. The current numbered list stays as the table view. |
| G8 | Change orders | Awarded against added, per contract | "10 no-bid contracts grew by half or more after the Board approved them" | `change-order-growth.csv` | Exists |
| G9 | Government-relations retainer | Paid by year in orange, with the authorized 2026-27 contract as an outlined bar | "$359,000 paid since 2022 for 'government relations'; renewed through 2027 for up to $87,000" | OC25, OC29, `payments.csv` | Exists. Add the authorized bar and "their side" beneath it. |
| G10 | **Who acted** | Five columns, one per commissioner; a mark for each action behind the case (introduced, seconded, voted Aye) | "All five commissioners introduced or voted for the actions behind these findings" | `actions.csv`, `vote-log.csv`, TX22 to TX26 | New (work-plan item 2) |

**Charts that move into Reference unchanged:**
- the tax bill and money split;
- the five-town tax comparison;
- the largest suppliers;
- the committees' money in and out;
- the five donor timelines;
- the six-board minutes grid;
- the connections map.

They are correct and useful to someone checking, but they are not the case.

**The "Follow the money" diagram** (four boxes) moves to the top of Proof 1, as the picture of how the 777 money moved.

## 4. Words and layout

- **One voice.** The page uses "I" in one heading ("What I checked and did not find") and "we" elsewhere. The final version uses "we" throughout.
- **One name for each thing:**
  - "777 Bloomfield Avenue" (with "and the corner lot" where it matters);
  - "the former Roche campus (ON3)";
  - "the Board" for the Board of Commissioners;
  - "Commissioner Tucci" on first mention in each section.
- **No pronouns the record does not state.** Name the official ("Commissioner Tucci") instead of "he", "his", "the commissioner" or "a commissioner". Say "a commissioner" only for a rule that applies to any of the five. Today's page and several analysis files use them; the words pass removes them.
- **Evidence IDs stay, but quietly.** They become small "source" chips that open the quotation and link. A reader never has to know what "OC18" means.
- **Grades in words.** On first use: "official record", "the party's own words or the press", "our count". The letters A, B, C appear only in the chips.
- **Opinion is marked.** The stance sits in the header and in a boxed "Our view" at the end of each proof, never mixed into the evidence lines (the build already enforces the word rules).
- **Collapsed by default:** Reference, the sub-themes, the donor timelines, the departments, the glossary, the full list of findings.

## 5. Making the final version clean

**Content**
- A content freeze date, and an "as of" date in the header and the footer.
- A corrections box listing what changed after first publication. The corrections we have already made can open it: the 18 families, the public-comment recount, the bill-list columns, the verification count, and the June 2025 escrow vote (4-0, not 5-0).
- Every number on the page traces to a research row. The build already stops on missing IDs, grades stronger than their sources, and banned words. Add one gate: **every graphic has a table view and a source line.**

**People and privacy**
- No private residents, no staff below department head, no family members without a public role.
- Before the repository goes public, `research/staff-roster.csv` is reduced to titles.

**Before release (unchanged and required)**
- A New Jersey lawyer's read of the opinion and both case files.
- Ten business days of reply for each person and firm named, with the answers published.
- The 777 deed images.

**Accessibility**
- Each graphic has a text description that states the finding and the numbers, and the table view.
- Keyboard focus reaches every chip and drop-down.
- Contrast checked: done for the chart colors above; text colors meet the usual reading contrast.
- One screen-reader pass.

**Repository**
- The working reviews move to `analysis/archive/`: `whole-review.md`, `improvement-review.md` and this plan, once built. The front of the repository is then:
  - `README.md`;
  - `one-page-summary.md`;
  - the two case files;
  - `our-view.md`;
  - `opra-requests.md`;
  - the evidence folders.
- A version tag on the release commit.

**Quality checks, run on the final build**
- the eight-view check (artifact and draft, phone and desktop, light and dark);
- the quotation check over every table;
- the readability script;
- phone height under 25,000 px;
- no console errors, no sideways scrolling;
- every evidence chip resolves.

## 6. Beyond the page

- **The flyer:** `one-page-summary.md`, with G1's five numbers along the top.
- **Five share cards,** one per proof: the stat tile, the headline, the source, the page link. Each must stand alone and say what we do not claim.
- **A slide version** for a residents' evening: one slide per proof, using G3, G4, G5, G6 and G7.

## 6a. Mock-ups for approval

`site/mockups/final-mockups.html` shows G1 (the five tiles), G4 (said against did) and G7 (ON3, years then six weeks), built from verified rows in the page's own colors. It has been checked at desktop and phone widths in light and dark themes: no overlaps, no sideways scrolling.

## 7a. Decisions made (October 30, 2026)

1. **Order: approved.** The stance in one line at the top, the evidence first, the full opinion after the proofs.
2. **The five proofs: left to us.** We keep 777, recusal, minutes, flood and ON3:
   - each can be checked with one document;
   - together they touch residents' broadest concerns: development, schools, flooding, and public records.

   The government-relations retainer becomes the second graphic in Proof 5 (G9), since it is paid for work on the same site. The change orders lead "Also on the record" (G8).

**A correction made while preparing the mock-ups.** Our files said every ON3 vote in the six weeks was 5-0. Reading each roll call showed one exception, now corrected in every file:
- the June 17, 2025 escrow payment passed 4-0, with Commissioner Petracco absent (OC31);
- every other vote in the six weeks was 5-0 (OC33).

The same minutes give the Board's reason for the payment, which now sits beside it (OC32). This correction goes in the page's corrections box.

**Decisions 3 to 6, left to us (October 30, 2026):**
3. **The tactic cards are folded into the proofs.** Each proof gets its published standard and our judgment in a boxed "Our view" at its end. The card text moves, unchanged, into Reference.
4. **The title is "Nutley's Board of Commissioners: what the record shows".** "We" means the publisher. A group can be named later if others sign on.
5. **The page stays private until the release checklist is done:** the lawyer's read, the ten-day replies, the deed images and the accessibility pass. Where the public copy lives is the publisher's call at that point.
6. **The Government Through Line newsletter is credited by name.** It is used only as the source for what was said at meetings with no posted minutes (grade B), with a link to the recording.

**Unsupported claims removed (October 30):**
- 131 proposed connections that a checker had not accepted as stated, and that nothing else used, were removed from `research/new-ties.csv`. They remain in the history.
- Two summary lines that said the Board decides things "usually 5-0" or "made 5-0" were reworded; we have not counted that, and the 777 purchase votes had an abstention.
- The "Start here" line on family ties now cites its five rows.

Every page statement was walked. Those without a source chip are either computed from the research tables, marked as not public, or recommendations.

## 7. Decisions needed before building

1. **Order.** The recommendation is the stance in one line at the top, the evidence first, and the full opinion after the proofs. The alternative is to keep "Our view" as its own section.
2. **The five proofs.** Do we agree on 777, recusal, minutes, flood and ON3? The alternatives for a proof slot are the change orders and the government-relations retainer, which otherwise sit in "Also on the record".
3. **The seven tactic cards.** Fold them into the proofs (the recommendation), or keep them as they are.
4. **Name and voice** of the page, and whether "we" is the publisher alone or a group.
5. **Where it will live in public, and when.** The current page is a private link.
6. **Whether to name the Government Through Line newsletter** on the page as a source for what was said at meetings without minutes.

## 8. The order of work, once decided

1. Mock-ups of G1, G4 and G7 (the three new lead graphics) for approval.
2. Restructure the page into the order in section 2, with Reference collapsed.
3. Build G1, G4, G7 and G10; modify G2, G5, G6 and G9.
4. Words pass (section 4); corrections box; table-view gate in the build.
5. The full set of quality checks; measure the phone height.
6. Lawyer's read and replies; then the release commit, the version tag and the public link.
