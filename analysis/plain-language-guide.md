# Making the page understandable to people who do not follow local politics

Prepared October 24, 2026. This note records what was added to the draft page (`site/`) to serve a resident who has never read an agenda, how it was checked, and what is still open. The wording lives in `data/plain.json`, `data/family.json` and the `plain` and `sowhat` fields of `data/cards.json`; the household numbers come from `research/resident-facts.csv`.

## What a non-political reader needs first

1. **A bill they recognize.** Most people meet town government as a property tax bill, so the page now opens with that: what the average home pays, which part the five commissioners set, and where the town's part goes. Every figure is the Township's own, from its 2026 budget presentation and user-friendly budget (grade A); the four parts of the bill add to the total and the eleven municipal-tax lines add to the municipal tax, and the build fails if they do not.
2. **A scale they can feel.** "$359,000" means little. The page converts dollars to the average home: every $1 million raised in property tax adds about $99 a year. This is my arithmetic from two Township numbers (grade C, shown as such), with a small calculator and three examples from the page. The check against the Township's own figures is in the example: the town levy rose $3,147,989 and the deck says the average bill rose $324; the rule gives about $313, a little low because the State requires a cushion for unpaid taxes.
3. **Fair context.** The Township's own five-town table shows Nutley's average bill in the middle: Belleville and Bloomfield lower, West Orange and Montclair higher. The page shows it with the Township's caveat that it chose the towns and with the school-aid column, which the Township says explains part of the gap. A page about how a government works against residents should also show what looks ordinary.
4. **Words defined where they are first needed, and once more at the end.** A 22-term glossary (`#words`) defines bid limit, pay-to-play rule, certification, ELEC, OPRA, recuse, Financial Disclosure Statement and the rest in plain sentences. Where the State's or the Township's own wording matters, the glossary entry cites it.
5. **A way to read the charts.** The timelines carry a short "How to read these timelines" guide, which ends with what to look for and what the picture does not show.
6. **What to do next.** "What you can do" gives the meeting time and place, the public-comment rule (agenda items only, three minutes), how the Clerk handles records requests, where campaign filings are searched, how to get a Financial Disclosure Statement, and where an ethics complaint goes. Five questions are written to fit the three-minute, agenda-items-only rule.

## How each finding card was rewritten

Each of the 19 cards now has two plain lines above the exact wording:

- a **plain sentence** (what the record says), and
- a **why it matters** line that says what the record can and cannot show, in neutral words.

The exact headline moves inside the card ("In exact terms"). Rules used: one idea per sentence; the State's terms are explained or replaced ("State filings" for the ELEC records); no sentence says or implies motive; each "why it matters" line names the record that would settle the question.

## Reading level

`python3 -I scripts/readability.py` prints approximate Flesch–Kincaid grades for each block. On this build:

| Block | Grade |
|---|---:|
| Start here (seven points) | 6.7 |
| Cards: plain sentence | 8.0 |
| Cards: why it matters | 6.2 |
| Cards: the exact wording they sit above | 10.9 |
| Glossary definitions | 6.0 |
| What you can do | 7.4 |
| Family: framing | 7.5 |
| Family: statements | 8.7 |

The syllable count is a heuristic and numbers are stripped first, so treat these as within about a grade. The target was grade 8 or below for anything a reader meets before opening a card; the family statements are the densest because they carry names, dates and record numbers.

## What was deliberately not done

- **No "corruption" framing and no scoring of commissioners.** The page keeps the claims ladder in `connections-map-plan.md` (what a document says; where two documents differ; a pattern; a gap; a question). Judgment belongs on a separate, signed page.
- **No same-name inference.** The family section says so in its first paragraph and gives the count of same-surname pairs without treating them as relatives.
- **No simplification that changes a fact.** Where a plain sentence would have dropped a qualifier (for example, that the minutes for one meeting are not in the files), the qualifier stays in the sentence or in the "not shown" line.

## Still open

1. **Test with readers.** Five or six residents who do not follow local government should read the Start-here panel and one finding and say it back. Changes should follow what they say, not this note.
2. **A short mode.** A one-screen version (the average bill, three findings, what to do) for sharing; the page is long.
3. **Other languages.** Not started. A translator, not machine output, should do any version that goes public.
4. **Accessibility check.** The page uses real headings, buttons and labels, a table view for each chart and a reduced-motion rule; it has not had a screen-reader pass or a color-vision simulation beyond the validated palette.
5. **Peer-town benchmark.** The Township's five-town table is its own selection. An independent comparison of no-bid share and gift overlaps in nearby towns (task #28) needs the user's list of towns.
6. **Right of reply.** Each named party should have ten business days to respond before anything is public; the page says it has not been done.
