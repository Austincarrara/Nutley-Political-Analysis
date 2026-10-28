# How to show the tactics: the method, the tests and the results

Prepared October 27, 2026, at the publisher's request, and extended the same day (see "Round two"): "determine the best way to demonstrate specific corrupt tactics." This file is the answer. The cards it describes are built into the page's opinion section, "Our view" (`data/our_view.json`); the long-form essay is `our-view.md`. Grades as everywhere in the project: A official record, B a party's own statement or a secondary source, C our reading or arithmetic, D lead only.

## The answer in short

Show each tactic as a card that does six things, in this order:

1. **Name it in plain words.** What someone would do, in one sentence, with no legal terms.
2. **Measure it against a published standard, quoted word for word.** The label is not ours. It comes from the State Comptroller, the New Jersey Supreme Court, State law, the Township's own policy, or a standard guide for investigators of public contracts.
3. **Break it into parts and mark each one.** ✓ shown in the records (grade A or B), ≈ our reading of the records (grade C), ? not in any public record. Every card must have at least one "?" part: the thing an investigator would need.
4. **Add one picture where the numbers carry the point**, with a table view under it.
5. **Give their side**, with its sources.
6. **Tell the reader how to check it.**
7. **End with our judgment in one or two sentences**, labeled as ours.

Then show who acted: every commissioner whose name is on the records behind the cards, with what each one introduced, seconded or voted for. Then run tests that could fail, and publish the ones that did ("Tested and not found").

## Why this way

- **A borrowed standard is harder to dismiss than our own word, and safer.** Readers can see that the yardstick was written by someone else, before Nutley came up. The opinion section may say "corruption" in its everyday sense; it never says a crime was committed. Only investigators can find that.
- **Parts show exactly how far the record goes and where it stops.** A list that admits its gaps earns more trust than a story that hides them. It also tells officials what to produce if they want to answer.
- **A failed test shows the method is not just looking for confirmation.** We expected no-bid contracts to cluster just under $17,500. They do not, and the page says so.
- **Pictures make the gaps visible.** "$1.8 million, then $9.8 million" reads as a number; the value ladder shows the jump at a glance.
- **The build enforces the rules** (see the last section), so the next edit cannot quietly break them.

**Considered and set aside:**
- One long narrative: persuasive, but hard to check, and it blurs what the record says with what we conclude.
- A "corruption score": it would invent precision the record does not have.
- Naming criminal statutes: the record cannot show intent, and the label belongs to investigators and courts.
- Comparisons with other towns: the strongest kind of baseline, but it needs the same data from peer towns first (project task: benchmark).

## The seven tactics, ranked by how much the record shows

| # | Tactic | Standard quoted | ✓ / ≈ / ? | Picture | What would settle it |
|---|---|---|---|---|---|
| 1 | Buy before the Township buys (777 Bloomfield) | State Comptroller, Chesterfield report, 2013 [TX07, TX08] | 4 / 2 / 1 | Value ladder: every value the record puts on the property | The deeds, the appraisal, and who knew of the Township's interest when |
| 2 | Build through the seller, pay before owning | Anti-corruption guide on improper no-bid awards [TX04] | 2 / 1 / 1 | none | The purchase agreement, progress certifications, the deed to the Township |
| 3 | Recuse in words, vote in the record | NJ Supreme Court, *Wyzykowski v. Rizas* (1993) [RF58] | 5 / 0 / 1 | none | The minutes of the two unminuted payment nights; the recordings |
| 4 | Award small, add later (change orders) | Anti-corruption guide, change-order red flags [TX01, TX02] | 0 / 5 / 1 | Growth bars: awarded vs added | The invoices behind each change order |
| 5 | Gifts near contracts | NJ pay-to-play law [S043] | 1 / 3 / 1 | the gift-and-award timelines elsewhere on the page | The firms' certifications and ownership |
| 6 | Keep the record thin | Open Public Meetings Act, "promptly available" [AR04, AR05] | 0 / 5 / 1 | the minutes grid elsewhere on the page | The missing minutes, and the closed-session minutes |
| 7 | Family in the posts | Nutley's own nepotism policy [RF40, RF41] | 4 / 0 / 1 | none | How the Township job was filled |

The ranking is by documentation, not by dollars. Cards 4 and 6 are all "≈" because their parts are our counts of official notices and posted files; the notices and files themselves are A. In all: 16 parts shown, 16 our reading, 7 not in any public record.

## The tests run for this round

`scripts/tactics_tests.py` writes three tables from the project's own records; the fourth test reads the award table directly.

1. **Change orders** (`research/change-order-growth.csv`). The Clerk posted 37 change orders from 2021 to 2026, worth $1,127,071. Inglesino Taylor (the Township's special development counsel) received 10 of them, $525,652, or 47% of the money; O'Toole Scrivo 5, $123,516. On the eight no-bid contracts of those two firms whose award is in the Board's resolutions, the awards came to $535,000 and the change orders added $589,168, so the final cost was 2.1 times the award. (One notice cites "Resolution Number 346-2, adopted ... December 7, 2021"; it is read as Resolution 346-21, the award to the same firm that day for the same work.) O'Toole Scrivo's Resolution 9-25 went from $50,000 to $148,516 in four steps; two of its named partners had each given $1,000 to Commissioner Tucci's committee seven months before the award (finding P2). Two contracts were awarded at or under $17,500 and raised above it: Inglesino Taylor, Resolution 264-23 ($15,000 to $30,000), and Viridian Environmental, Resolution 156-23 ($12,700 to $25,400). The Inglesino firm shows no gifts to the five commissioners' committees in the State's filings. [TX10 to TX13]
2. **Just under the limit** (`research/award-amount-bands.csv`, `research/no-bid-awards-near-limit.csv`). Of 108 no-bid awards with a stated amount, one falls between $15,000 and $17,500. The most common amounts are $15,000 (10 awards) and $25,000 (9): round figures, not a cluster under the limit. **Not found**, and shown on the page as such. [TX14]
3. **The 777 value ladder** (`research/state-property-records.csv`). Below.
4. **Split awards** (re-run October 28 from `research/vendor-awards.csv`). We looked for a firm with two or more awards adopted in the same year, each at or under $17,500, that together pass it. Three pairs turned up, and the resolutions explain each: two are a current-year contract and the next year's contract adopted in the same calendar year (Piro Zinna, Resolutions 73-21 and 343-21; DMR Architects, 30-24 and 332-24), and one is two different matters for Inglesino (affordable housing, 75-21, and public safety and ambulance services, 232-21, $15,000 each). Separately, Hoplite Communications' $7,000 wireless-consulting contract was adopted twice, with identical wording, three weeks apart (Resolutions 16-23 and 35-23). **No clear splitting: not found.**

## Round two: what the records added (October 27)

The publisher asked us to keep going. Five things were added, each from a record already in the cache or fetched for this round.

1. **Who knew what, when (card 1).** On December 11, 2023, one week before the December 18 deeds, the Board of Education voted to apply for State Preschool Expansion Aid for 2024-25. The Township later said buying 777 gave the district "much-needed space" for that program. The school board's minutes do not mention 777. [TL37, TL38] This does not show that anyone told the buyers; it shows the need the building later filled was on a public agenda before they bought.
2. **The open-records lawyers (cards 3, 4 and 6).** In October 2024 the Board gave Inglesino Taylor a no-bid 2025 contract for "compliance and procedural issues involving OPRA, OPMA" (the open-records and open-meetings laws) and other legal matters, up to $75,000. Three change orders took it to $182,800, 2.4 times the award. [TX15, TX16, TX19]
   - On September 16, 2025, all five commissioners voted Aye on the first change order, $25,000, Commissioner Tucci seconding. That is the same meeting at which he said he had recused himself from every 777 vote. [TX18]
   - On December 16, 2025, when he seconded the second change order, $65,000, Deputy Mayor Evans stopped him: "You have to abstain to that." He did. The minutes do not say why. [TX17]
   - Part of the $65,000, $13,074, is drawn from a capital-fund account; the posted files do not say what that account funds. [TX16]
3. **Increases after the year was over (card 4).** The Board added $125,000 in February 2025 to two of the firm's 2024 contracts, and $25,175 in March 2026 to two of its 2025 contracts. Each original ran January 1 to December 31. The bill lists show $1,754,574 paid to the firm from 2021 to 2026, the most in 2025 ($508,629). [TX20, TX21] The agendas list five more change orders to the firm, $300,000 in all, for which the Clerk posted no notice online. [TX10]
4. **Who acted (new panel).** The records name every commissioner. Evans moved the 777 ordinances and introduced the open-records contract and the O'Toole Scrivo change orders. Tucci seconded three bill lists that paid his brother's group, the 2024 Inglesino award, and one O'Toole Scrivo change order. Scarpelli, as Mayor, introduced the 2024 Inglesino award and seconded the resolution naming his son to the emergency council. Kelly introduced the 2025 Inglesino award and, as Mayor, appointed Commissioner Scarpelli's son a Library trustee. Petracco introduced the emergency council resolution and seconded the 2025 Inglesino award. [TX22 to TX26, TL11, V002, V004, V007, V009, V014, FT01b, FT01k] Lines that rest on the Music Boosters page for the father-son tie are graded B.
5. **For balance (card 1).** The State's campaign filings show Gerard Tucci gave $535 in five small gifts to his brother's committee from 2013 to 2016, and nothing to the other four. The LLC's other three owners gave nothing to any of the five. No gift ties the deal's owners to the Board's votes. [TL39]

Each card now ends with **our judgment**, one or two sentences in the publisher's voice. The judgments may call a practice wrong; like the rest of the section, they never say a crime was committed.

## The deeds: what the State's own records show

The Essex County Register's online search refused connections from this project's computers, as it did on October 26. The State publishes the same sales without names: the SR1A sales file and the MOD-IV tax lists (`scripts/state_property_records.py`).

- **Confirmed (A).** The December 18, 2023 deeds, recorded December 27 at Book 20230, Pages 76852 (two 800 Bloomfield units, $1,700,000), 76853 (all four 777 units, $1,700,000) and 76854 (the corner lot, $100,000), each with a transfer fee on its own price and each coded "multiple parcels ... conveyed collectively in one transaction." [TL16 to TL19]
- **The seller (A and B).** Before the sale, the tax bills for 777 and the lot went to Genentech's South San Francisco campus, the U.S. headquarters of Roche. [TL20 to TL22]
- **The buyers (C).** The Township's ordinance names 777 Nutley, LLC and 413 Nutley, LLC as owners a year later, and no other sale was recorded in between. [TL23, TL24]
- **The Township's own values (C).** About $3.54 million before the sale (2023 tax list); $1.8 million on the deeds; about $2.27 million on the tax books when the purchase was agreed; about $2.8 million in the appraisal; $9.8 million paid; about $8.55 million on the tax books after the renovation. [TL25 to TL31]
- **After the purchase.** Two $1 deeds of October 1, 2025 split the old condominium into two lots, most likely between its two owners (the Board refunded their joint land-use fees, Commissioner Tucci abstaining). The 2026 tax list classes 777 and the lot as exempt public property used as a nursery school, but still shows the December 2023 deed. No deed to the Township appears in the sales file through June 30, 2026. [TL32 to TL36]
- **Still needed.** The deed images, which name the parties and the people who signed, from the Register (Hall of Records, Room 130, 465 Martin Luther King, Jr. Blvd., Newark; 973-621-4960; weekdays 8:30 to 4:30, last transaction 4:15). Search by book and page: 20230/76852, 76853, 76854; 20260/768, 769; and any deed since 2025 from 777 Nutley LLC or 413 Nutley LLC to the Township of Nutley.

## What would make each card stronger

1. The deed images and the Township's closing papers (cards 1 and 2).
2. The purchase agreement, appraisal and progress certifications: records request A (cards 1 and 2).
3. The invoices behind the change orders to Inglesino Taylor and O'Toole Scrivo, including the three to the 2025 open-records contract: records request O (cards 4 and 6).
4. Why Commissioner Tucci was told to abstain on Resolution 378-25, and why not on 246-25 three months earlier: the recording of December 16, 2025 and a question in his right of reply (card 3).
5. The change-order notices for the five Inglesino Taylor change orders on the agendas but not in the Clerk's posted notices (card 4).
6. The same change-order and no-bid counts for two or three neighboring towns, so readers can see whether Nutley is unusual (card 4; project task: benchmark).
7. Each named person's answer, published with the card (all cards; the right of reply).

## How the build checks the cards

`scripts/build_graph.py` stops the build if any of these fails:

- a card's standard is not found word for word in a record it cites;
- a part marked ✓ is not grade A or B, or a part marked ≈ is not grade C;
- a card has no "?" part, or lacks a plain line, their side, a check or a judgment;
- one of the five commissioners is missing from the "who acted" panel, or a line there is graded stronger than the weakest record it cites;
- a stated grade is stronger than the weakest record it cites, or an evidence ID does not resolve;
- any wording in the section alleges a crime (the thesis keeps its one sentence saying the record cannot show one);
- the chart values differ from the research tables (the ladder and the growth bars are computed from them at build time).
