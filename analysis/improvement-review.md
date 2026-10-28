# Whole-project review: what was improved, what to improve next, and points the case under-uses

Prepared October 28, 2026, at the publisher's request: review ways to improve the whole thing, identify graphs that further understanding, use formatting and drop-down menus, find other areas to improve, and review other confirmed cases.

## 1. Done in this round

| Change | Why | Effect |
|---|---|---|
| **Drop-downs where the page was longest.** Each donor timeline in "Do donors get town contracts?" is now a drop-down. Its summary line shows the firm, the gifts, the number of awards and what the Township paid, and the chart draws when it is opened. Only the first block of each group opens by default: the first family block, the first tactic card and the first donor case. The department cards start closed. Suppliers 6 to 20 sit behind "Show suppliers 6 to 20". | The page was 49,000 pixels tall on a desktop and 61,000 on a phone. A reader had to scroll past six fully drawn donor timelines to reach the findings. | Desktop height down to about 31,800 pixels (35% shorter); phone about 50,700 (17% shorter). Nothing was removed. |
| **"Review the case area by area"** drop-down at the top, under the seven start points. It lists eleven areas. Each has a one-line claim, its strength (the tactic card's ✓ ≈ ? counts, or the grade of its records) and a link that opens the right card. | The strongest material, "Our view", starts three-quarters of the way down. The outline brings the case to the top in one click. | `data/outline.json`. Strength comes from the cards themselves, so the outline cannot drift from them; the build checks every reference. |
| **New chart: 777 in time.** It shows the dated record of the deal as nine numbered events, with the payments to the sellers as a running total. They climb to $9.03 million between January and September 2025. A shaded span marks the period with no deed to the Township in the State's file. | The value ladder shows how much; this shows when, and the order of events: the school board's preschool vote, the $1.8 million sale a week later, the purchase, then eight months of payments before any deed. | Computed from `research/payments.csv`. The build stops if the payments do not total the $9,030,000 on record (F014). |

## 2. The charts, one by one

| Chart | Where | Verdict |
|---|---|---|
| Follow the money (four boxes, four arrows) | Our view | Keep. The clearest single picture of the case. |
| 777 in time (new) | Card 1 | Keep. Answers "when" and "before what". |
| What the record says 777 was worth | Card 1 | Keep. Answers "how much". |
| Change orders: awarded vs added | Card 4 | Keep. **Next:** add the Inglesino firm's payments by year (2021 $240,853 … 2025 $508,629; TX21) as a small bar strip under it. That would show the 2025 peak. |
| Largest suppliers, with 777 Nutley, LLC highlighted | Where the money goes | Keep. |
| Minutes grid, 2024 outlined | What the Township posts | Keep. |
| Gift-and-award timelines | Do donors get town contracts? | Keep, now in drop-downs. They are the most detailed charts on the page and the hardest to read. The "How to read these timelines" guide is essential. |
| Committees' money in and out | Who funds the five commissioners | Keep. **Next:** the "Money out" table scrolls sideways on a desktop; split it into two tables, or show only the four largest uses with a drop-down for the rest. |
| Connections map with seven guided cases | Explore the documented ties | Keep. **Next:** a "copy link to this case" button, so one case can be shared. |
| Tax bill, money split, five-town comparison | Your tax bill; Where the money goes | Keep as context. They show the stakes for a household; they are not evidence of wrongdoing, and the page says so. |

**Graphs worth adding next, in order of value:**
1. **Payments to the Inglesino firm by year** (above). The data is in TX21.
2. **Minutes posted per year for the Board, as a single line** next to the Planning Board's. The 2024 drop (9 of 25 against 18 of 18) would show at a glance. The data is in `research/minutes-posting.csv`.
3. **Who introduced what.** A five-column strip, one column per commissioner, counting the actions behind the case: purchases, no-bid awards, change orders, appointments. It would back the "all five commissioners" panel with a picture. The data is in `research/actions.csv` and `vendor-awards.csv`.

## 3. Other areas to improve

1. **Order.** "Our view" is near the end. The new outline and the banner point to it, but a reader on a phone still meets the tax bill and the departments first. Two options:
   - move the opinion section up, after "Six numbers"; or
   - keep the order and rely on the outline.

   The publisher should choose. Moving it makes the page an argument first and a reference second.
2. **The "19 findings" section.** It is a list of drop-downs with no grouping. Grouping them under the outline's areas (777, contracts, gifts, records, family) would let a reader follow one thread.
3. **Phone length.** The phone page is still about 50,000 pixels tall. The longest remaining parts are the 19 findings and the glossary. The glossary could become one drop-down per letter range.
4. **Sharing.** A short version for print or social media (a one-page summary and three share cards) does not exist yet. The page cannot print itself; a separate file would.
5. **Before release (unchanged):**
   - a New Jersey lawyer's read;
   - ten business days for each person named to respond;
   - the right-of-reply letters (not yet drafted);
   - the 777 deed images from the county;
   - an accessibility check with a screen reader.
6. **Benchmark.** Whether Nutley is unusual (no-bid share, change orders, posted minutes) needs the same counts for two or three neighboring towns. This is the strongest answer to "every town does this."

## 4. Other confirmed points the case under-uses

Each of these is already a finding on the page, with its records. Only the garbage-contract session is also in "Our view" (card 6); the rest were in neither the opinion nor the outline until this round, which adds them to the outline as "Other confirmed points". In order of how much they add:

| Finding | What the record shows | Card | Why it matters to the case |
|---|---|---|---|
| **The garbage contract session** | The $8.2 million garbage contract was adopted at a continued session on September 20, 2024. The Township's site has no agenda or minutes posted for that session, and no recording for two of the four such sessions. | AR21, AR22 (records section) | The largest recurring contract was decided where the record is thinnest. Already a part of card 6 ("Keep the record thin"). |
| **Suppliers no Board paper names** | Fourteen suppliers were each paid $150,000 or more since 2021 ($3.87 million in all), and no agenda, resolution or minutes names them. | G1 | Money leaves without a named decision. Many are probably cooperative or State-contract purchases; the purchase records would show it. |
| **One printer for all five campaigns and the Township** | The printer all five commissioners' campaigns used is also a Township supplier that no Board document names. | G5 | The same local vendor on both the campaign side and the public side, for all five, is a small but concrete example of the closed circle. |
| **Lump-sum donors** | 40% of Commissioner Evans's committee's itemized money is reported as unnamed small-gift totals. | L3 | Legal, but it means a resident cannot check whether those donors do business with the Township. |
| **The trade-association PAC** | One trade-association PAC gave Commissioner Petracco's committee $32,800, about a quarter of its itemized money. | L6 | Lawful, and no Township contract is tied to it; it shows where the largest single source of one campaign's money came from. |
| **The tax-break agreement the auditors could not see** | The Township's auditors said it had no copy of an executed tax-abatement agreement, and its records could not total payments by category to test bid limits. | G4 | An outside check on the same weakness the case points to: decisions the paper trail does not support. |
| **Pay ordinances adopted late** | 13 of 18 salary ordinances were adopted six months or more after the pay took effect, and the newest lists ranges, not salaries. | G2 | Another part of card 6. |

**Done and recommended:** the unnamed suppliers, the shared printer and the lump-sum donors are now in the outline ("Other confirmed points"). A next step is to make the first two parts of cards 6 and 5. They are built from whole tables rather than one record each, so each part should cite the table rows, `research/vendor-ledger.csv` and `research/elec-expense-payees.csv`.

## 5. Not recommended

- Restoring any claim from the "18 families" file that the audit found contradicted or unsupported (`family-file-audit.md` section 4).
- Any link resting on a shared surname alone.
- Any wording that says a crime was committed. The record does not show one; the case is stronger for saying so.
