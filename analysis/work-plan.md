# Work plan: what to do next, in order

Prepared October 30, 2026, at the publisher's request to keep reviewing, plan ahead and carry the plan out. It is updated at the end of each round. Items are ranked by what they add to the case, how likely the public record is to settle them, and what they cost. Each research item is written to the template in `research-prompts.md`.

## 1. Done in the latest rounds

| Item | Result | Where |
|---|---|---|
| The flood study | Promised "within a month" in 2022; no final report in the posted files. A purchase order matching the study was paid **exactly $85,000.00**, the full contract, by July 2025, with $59,500 paid before the "still in the draft" answer (C). | `archive/whole-review.md` 3a; RC14 to RC27; page timeline |
| Kingsland Street votes | Settlement adopted a day after the Board received it; every ON3 vote unanimous (5-0, except the June 2025 escrow payment, 4-0 with Commissioner Petracco absent); no public speaker on the tax exemption. | RC21 to RC24 |
| **ON3 case file** | 27 sourced rows: 2021 condemnation resolution; a county board upholding Prism's challenge to $127,608.31 in escrow charges; $177,996.71 paid to close the escrow; $553,055 to four ON3-only advisers, $359,000 of it to a government-relations retainer funded by all five departments. | `case-on3.md`; `research/case-on3-timeline.csv`; page chart |
| Checks | The build now fails if two tables share an evidence ID, if the outline's count drifts, or if a timeline is out of order. The quotation count was corrected (648 plus the sweep table). | `scripts/build_graph.py`; `archive/whole-review.md` 4 |
| Residents' concerns | Classifier corrected (park verb, "Public Safety", speakers vs meetings); sub-themes; each concern set against the record. The broadest concerns (development, traffic, flooding, taxes) meet in the ON3 and 777 decisions; parks and policing show no pattern. | `resident-concerns.md`; RC28 to RC31 |
| Explaining the case | The case in one paragraph, the five proofs, how to say it, formats, the investigation steps and agencies; a one-page summary for residents. | `explaining-the-case.md`; `one-page-summary.md` |
| Outside newsletter reviewed | Government Through Line checked figure by figure against Township and school documents: all matched. Added the sixth Greco renewal ($87,000) and the Board's stated reason for split funding, the September and October minutes gap, the April 2026 warehouse ban, the 2026 stormwater ordinance and the school forensic audit. | `source-review-thruline.md`; OC29, OC30, RC32 to RC35, AR36, BE39 to BE43 |
| Ties and methods | The eight methods that found the ties were run across every deal, gift, payee, staff post and professional firm. 777 stays unique. Franklin Avenue is a third deal with the same steps but no insider tie. Three local firms work on both sides. | `tie-methods-review.md`; TR01 to TR11; requests P11, P12 |

**The final version is planned in `archive/final-version-plan.md`:** five proofs first, nine lead graphics, the rest collapsed, and a clean-release checklist. The build waits on the decisions in its section 7.

## 2. Next: research the record can settle

| # | Question | Where to look | Test (it fails if…) | Deliverable | Cost |
|---|---|---|---|---|---|
| 1 | **Who billed the escrow charges the county found improper?** | *Checked October 30:* the posted bill lists are arranged by department and have no trust or escrow section; Prism's February 2025 escrow refund appears on none. | The payees are not in the posted record. | Moved to records request P item 7 | Done |
| 2 | **Who introduced what.** One column per commissioner: purchases, no-bid awards, change orders, appointments, ON3 actions. | `research/actions.csv`, `vendor-awards.csv` | …introductions follow departments evenly; the page would say so. | Chart in "Our view", beside "All five commissioners" | Low |
| 3 | **Is Nutley unusual?** *Posted minutes done October 30:* in 2024 Belleville posted 17 of 17 and Lyndhurst 14 of 14 against Nutley's 9 of 25 (AR35; `research/minutes-benchmark.csv`). Next: no-bid share and change orders. | The same two towns' 2023 to 2025 resolutions and published contract notices. | …Nutley's no-bid share sits in the middle; the page reports it either way. | Second comparison chart in "What the Township posts" or card 4 | Medium |
| 4 | **What did the Ida bond buy?** Ordinance 3481, $5.7 million for storm damage. | Bill lists and capital budgets 2021 to 2024; the Third River embankment (Res. 326-22). | …spending matches the bond's stated purposes. | Rows in `resident-concerns.csv`; flood section | Medium |
| 5 | **The Greco retainer's work.** | Minutes and Township press releases 2021 to 2026 for any presentation, report or release credited to the firm. | …work product appears in the record. | Row in `case-on3-timeline.csv` | Low |
| 5a | **Dassa-Haines in 2026.** Six actions adding up to $90,900: four awards, a change order and an extension; two no-bid awards over $17,500. | `research/actions.csv`, bill lists | …the awards are for separate buildings and scopes; the split-award test in `tactics.md` decides. | Row in `tactics.md` test 4 | Low |
| 6 | Payments to Inglesino Taylor by year (the 2025 peak) | Tactics fact TX21 | — | Small chart under card 4 | Low |
| 7 | Minutes posted: Board against Planning Board | `research/minutes-posting.csv` | — | Line chart in "What the Township posts" | Low |

## 3. Next: steps only the publisher can take

1. **Send the records requests.** In order of value:
   - P: the flood study, the stormwater plan, the ON3 settlement and PILOT terms, escrow invoices;
   - A: the 777 purchase agreement and appraisal;
   - B: the missing minutes;
   - O: the change-order invoices;
   - G: pay-to-play certifications;
   - I: family and nepotism records.

   The Township must answer within seven business days, or say why not.
2. **Right of reply.** The letters can be drafted from the page as it stands; say "draft the reply letters" (`research-prompts.md`, request 4). Each person and firm named gets ten business days.
3. **A New Jersey lawyer's read** of the opinion section and the ON3 file.
4. **The 777 deed images** from the Essex County Register of Deeds (Book 20230, Pages 76852 to 76854).
5. **Decide the page order:** opinion first, or reference first (`archive/improvement-review.md` 3.1).

## 4. Not planned

- Restoring any claim from the "18 families" file that the audit found contradicted or unsupported.
- Any link that rests on a shared surname alone.
- Any wording that says a crime was committed. The record does not show one.

## 5. If credits are short

Do research item 1 (escrow payees), then the reply letters. They are cheap and they finish the strongest new thread.
