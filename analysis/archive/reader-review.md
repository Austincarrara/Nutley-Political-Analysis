# The page read as a resident would (November 1, 2026)

We read the published draft from top to bottom with every dropdown closed, the way a resident on a phone meets it. Then we opened every dropdown. This note lists what got in the way and what changed in response. The page as built is in `site/`. Each change below is in `data/chapters.json`, `data/our_view.json`, `data/residents.json`, `data/records.json`, `data/family.json`, `site/src/app.js`, `site/src/style.css` or `site/src/index.template.html`.

## What got in the way

1. **The same fact, read up to seven times.** On a phone, chapter 1's $1.8 million to $9.8 million appeared in the chapter list (twice), the chapter title, the claim, the first number, the record paragraph, the flow chart's lede and the flow chart's note. Every chapter repeated its claim word for word between the opening list and the chapter itself.
2. **Four "how to read this" lines before the claim.** A banner, a "short on time" line, a section lede and a second "what we are not saying" line all came before the reader reached the argument.
3. **Their side contradicted the record with no answer.** In chapter 1, Deputy Mayor Evans says Commissioner Tucci abstained on every payment. The number directly above says Commissioner Tucci voted Aye three times. The page never put the two side by side, so the reader was left to resolve it.
4. **The options were buried.** In each chapter they came after the tactic cards, the finding cards and as many as five dropdowns. A reader who stopped early never reached them.
5. **Chapter 2 had three open exhibits.** It showed the ON3 timeline, the tax comparison of the site and the retainer chart. The retainer belongs with the gifts in chapter 3. The comparison's title did not say what it showed.
6. **Names that did not match.** The nav, the opening list and the chapter titles used three different names for the same chapter. "Relatives on both sides" did not explain the second side, and chapter 4's Scarpelli block gave no hint of what it held.
7. **Small confusions.** Tactic cards were numbered 1 to 7 across chapters, so chapter 3 started at 4. Two of the chapter headings said "The pattern" and two said "How it is done". The gift table had six firms under a claim about four. The options said both "Residents" and "Anyone". A sentence about "four meetings since September 1" contradicted the newer count of "seven since July 7". "What should happen" said its steps need no lawyer, but its list was of things for the Board and the State to do. Chapter 2, the Kingsland Street project, was missing from that list.
8. **Screen readers heard "A A November 2023"**, because each grade badge was read as a bare letter.

## What changed

- **One order for every chapter:**
  1. a kicker (chapter number and short name);
  2. the headline (the hook used in the opening list);
  3. a claim that adds what the headline does not say;
  4. three numbers;
  5. what the record shows;
  6. their side, then **"The record:"**, our answer from A or C records;
  7. the one exhibit that proves the claim;
  8. the options;
  9. a closed band, **"The detail behind this chapter"**, which holds the tactic cards, finding cards, timelines, tables and other dropdowns.
- **The build checks each answer.** `chapters_bundle` now requires the reply to rest only on A or C records and to pass the word list.
  - Chapter 1: the minutes record Commissioner Tucci abstaining on the purchase and bond ordinances in January 2025 and on a $1,750 refund in December 2025. They also record Commissioner Tucci seconding and voting Aye on three bill lists that paid the group $3.18 million.
  - Chapter 2: the plan already permits a data center by right, and limits can still go into the redevelopment agreement, which the Board has not approved.
  - Chapter 3: the gift certification covers the year before each award, and change orders added $589,168.
  - Chapter 4: Commissioner Tucci's statement came after the three bill-list votes.
  - Chapter 5: meetings with no posted minutes include two that paid the 777 group and the session that adopted the garbage contract.
- **Repeats cut.**
  - The opening list shows each chapter's headline only.
  - Chapter 1's first number is now "No. 1", the seller's rank among all payees since 2021. It replaces a repeat of $1.8 million to $9.8 million.
  - Chapter 5's first number is now "35 of 141" meetings without minutes since 2021. It replaces a repeat of "7 of 21".
  - The flow chart's lede tells the reader how to read it, rather than restating the claim.
  - Chapter 3's record paragraph points to the gift table rather than listing every giver twice.
- **The opening is one line of instructions.** Tap "source", read the five headlines and each chapter's options, and note that the people named have not yet been asked to respond.
- **Chapter 2 is the deal itself.**
  - The ON3 timeline stays open. Its list of steps folds under it, since every mark already opens its records.
  - The rule-by-rule law table, what the Board has not done, and the site and its tax comparison move into closed dropdowns.
  - The comparison's title now states the point: a built lot of the same size in the same zone is assessed at about 2.5 times the Kingsland Street site.
- **The Greco retainer moved to chapter 3.** It sits under the gift table, whose last row shows Thomas Greco's gifts before the first retainer. The gift table now marks Bruno and Ferraro and Thomas Greco Publishing as "Two more firms the Township pays", apart from the four the claim counts.
- **Chapter 4's blocks say what they hold:**
  - Commissioner Tucci's brother is in the group that sold 777, by Commissioner Tucci's own statement.
  - A Salvatore Scarpelli holds three Township roles, one under a resolution Commissioner Scarpelli seconded. The family tie rests on biographies, not on an official record.
- **"What should happen" has five steps, each linked to the chapters it comes from.** The new step covers Kingsland Street: before any agreement or tax break, post the settlement and the proposed terms, hold a hearing, and write limits on noise, generators and water into the agreement. The resident tools follow, under the "no lawyer needed" line that fits them.
- **Labels made consistent.**
  - "How it is done" is the heading everywhere.
  - Tactic cards are numbered within their chapter.
  - Options say "You" for anything a resident can do.
  - The options lede appears once.
  - The stale sentence about "four meetings" is gone.
- **Links into closed parts open them.** A link to anything inside a dropdown opens every dropdown around it. On a phone, the section bar scrolls to keep the current chapter's tab in view.
- **Grade badges read aloud as "Grade A", "Grade C" and so on.**

## Result

| | Phone (390 px) | Desktop (1,280 px) |
|---|---|---|
| Before | 28,446 px | 20,123 px |
| After | 25,661 px | 16,702 px |

- All eight views (artifact and draft, phone and desktop, light and dark) load with no script errors and no sideways scroll.
- All 325 source buttons open the right records, and every chart mark opens its sources.
- The pronoun and naming scans show nothing new.
- Every text block stays at or below a grade 11 reading level.
