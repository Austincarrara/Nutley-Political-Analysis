# How to show the tactics: the method, the tests and the results

Prepared October 27, 2026, at the publisher's request: "determine the best way to demonstrate specific corrupt tactics." This file is the answer. The cards it describes are built into the page's opinion section, "Our view" (`data/our_view.json`); the long-form essay is `our-view.md`. Grades as everywhere in the project: A official record, B a party's own statement or a secondary source, C our reading or arithmetic, D lead only.

## The answer in short

Show each tactic as a card that does six things, in this order:

1. **Name it in plain words.** What someone would do, in one sentence, with no legal terms.
2. **Measure it against a published standard, quoted word for word.** The label is not ours. It comes from the State Comptroller, the New Jersey Supreme Court, State law, the Township's own policy, or a standard guide for investigators of public contracts.
3. **Break it into parts and mark each one.** ✓ shown in the records (grade A or B), ≈ our reading of the records (grade C), ? not in any public record. Every card must have at least one "?" part: the thing an investigator would need.
4. **Add one picture where the numbers carry the point**, with a table view under it.
5. **Give their side**, with its sources.
6. **Tell the reader how to check it.**

Then run tests that could fail, and publish the ones that did ("Tested and not found").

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
| 1 | Buy before the Township buys (777 Bloomfield) | State Comptroller, Chesterfield report, 2013 [TX07, TX08] | 3 / 2 / 1 | Value ladder: every value the record puts on the property | The deeds, the appraisal, and who knew of the Township's interest when |
| 2 | Build through the seller, pay before owning | Anti-corruption guide on improper no-bid awards [TX04] | 2 / 1 / 1 | none | The purchase agreement, progress certifications, the deed to the Township |
| 3 | Recuse in words, vote in the record | NJ Supreme Court, *Wyzykowski v. Rizas* (1993) [RF58] | 4 / 0 / 1 | none | The minutes of the two unminuted payment nights; the recordings |
| 4 | Award small, add later (change orders) | Anti-corruption guide, change-order red flags [TX01, TX02] | 0 / 4 / 1 | Growth bars: awarded vs added | The invoices behind each change order |
| 5 | Gifts near contracts | NJ pay-to-play law [S043] | 1 / 3 / 1 | the gift-and-award timelines elsewhere on the page | The firms' certifications and ownership |
| 6 | Keep the record thin | Open Public Meetings Act, "promptly available" [AR04, AR05] | 0 / 4 / 1 | the minutes grid elsewhere on the page | The missing minutes, and the closed-session minutes |
| 7 | Family in the posts | Nutley's own nepotism policy [RF40, RF41] | 4 / 0 / 1 | none | How the Township job was filled |

The ranking is by documentation, not by dollars. Card 4 is all "≈" because its parts are our counts of official notices; the notices themselves are A.

## The tests run for this round

`scripts/tactics_tests.py` writes three tables from the project's own records.

1. **Change orders** (`research/change-order-growth.csv`). The Clerk posted 37 change orders from 2021 to 2026, worth $1,127,071. Inglesino Taylor (the Township's special development counsel) received 10 of them, $525,652, or 47% of the money; O'Toole Scrivo 5, $123,516. On the eight no-bid contracts of those two firms whose award is in the Board's resolutions, the awards came to $535,000 and the change orders added $589,168, so the final cost was 2.1 times the award. (One notice cites "Resolution Number 346-2, adopted ... December 7, 2021"; it is read as Resolution 346-21, the award to the same firm that day for the same work.) O'Toole Scrivo's Resolution 9-25 went from $50,000 to $148,516 in four steps; two of its named partners had each given $1,000 to Commissioner Tucci's committee seven months before the award (finding P2). Two contracts were awarded at or under $17,500 and raised above it: Inglesino Taylor, Resolution 264-23 ($15,000 to $30,000), and Viridian Environmental, Resolution 156-23 ($12,700 to $25,400). The Inglesino firm shows no gifts to the five commissioners' committees in the State's filings. [TX10 to TX13]
2. **Just under the limit** (`research/award-amount-bands.csv`, `research/no-bid-awards-near-limit.csv`). Of 108 no-bid awards with a stated amount, one falls between $15,000 and $17,500. The most common amounts are $15,000 (10 awards) and $25,000 (9): round figures, not a cluster under the limit. **Not found**, and shown on the page as such. [TX14]
3. **The 777 value ladder** (`research/state-property-records.csv`). Below.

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
3. The invoices behind the change orders to Inglesino Taylor and O'Toole Scrivo: a new item for the records requests (card 4).
4. The same change-order and no-bid counts for two or three neighboring towns, so readers can see whether Nutley is unusual (card 4; project task: benchmark).
5. Each named person's answer, published with the card (all cards; the right of reply).

## How the build checks the cards

`scripts/build_graph.py` stops the build if any of these fails:

- a card's standard is not found word for word in a record it cites;
- a part marked ✓ is not grade A or B, or a part marked ≈ is not grade C;
- a card has no "?" part;
- a stated grade is stronger than the weakest record it cites, or an evidence ID does not resolve;
- any wording in the section alleges a crime (the thesis keeps its one sentence saying the record cannot show one);
- the chart values differ from the research tables (the ladder and the growth bars are computed from them at build time).
