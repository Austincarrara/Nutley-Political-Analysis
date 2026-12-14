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

## Corrections pass (Version 30, November 1, 2026)

A second read, with every dropdown open, checked each line against its source.

**Errors corrected** (each is also listed in the page's "Corrections we have made"):

- **The July 15, 2025 agreement.** The page said the Board authorized a redevelopment agreement for Kingsland Street that night. It did not.
  - The agreement authorized that night (Resolution 189-25) covers the Roche Innovation Center plan.
  - Kingsland Street got only a redeveloper, "subject to the subsequent approval and execution of a redevelopment agreement" (Resolution 188-25).
  - The timeline, the step list, the ON3 case file and records request P.8 now say so.
- **The old zone.** The zoning table listed warehouses among the uses the old M-O zone allowed, from an unofficial copy of the code (B). The zoning officer's 2021 denial, read into the record (A), says warehouses were not a listed use there. The row and `analysis/data-center-review.md` are corrected.
- **The retainer split.** The retainer chart said the whole $359,000 was split equally among the five departments. Only the 2022, 2023 and 2025 renewals say so; the 2021 award and the 2024 renewal do not.
- **Evans's title and dates.** Chapter 1's "their side" put two statements under "Deputy Mayor Evans". The abstention claim is from September 2025, as Deputy Mayor. The savings claim is from January 2025, as Commissioner. A September 2025 line in a tactic card said "Commissioner Evans", and one line said plain "Tucci".
- **Smaller fixes.**
  - Proof tile 2 dropped the "I" from "I recused myself from every vote", and the recusal chart's quote did the same. The transcript has the "I" at the end of the line before.
  - A dead pointer to finding card P5 was removed.
  - A pointer to a "What's posted" section that no longer exists was fixed.
  - Chapter 4 said the nepotism policy covers "only hiring"; it covers hiring, promotion and transfer.

**Improvements:**

- **Our answer covers the savings claim too.** The appraisal behind the $1.5 million figure is not among the posted files (C, AR33).
- **More names.** The records name:
  - who introduced the Greco retainer: Commissioner Tucci in 2021, then-Mayor Scarpelli for the 2022 and 2023 renewals, and Mayor Kelly for the 2025 and 2026 renewals. This is in the who-acted panel and the gift table.
  - "the ON3 developer" as Prism or Prism's PB Nutclif;
  - "a Nutley publishing firm" as Thomas Greco Publishing;
  - "the Township Attorney's own law firm" as Bruno and Ferraro.
- **A records list to act on.** "The records to ask the Clerk for first" gives the top five requests, each linked to its chapter. The six resident tools are now open, not folded.
- **No repository file paths on the page.** They are gone from the finding cards and the empty-search list, along with internal request letters ("Records request C") that meant nothing to a reader.
- **A repeat cut.** The flow chart's note repeated the $7 million renovation figure from the paragraph above it.

## Third pass (Version 31, November 1, 2026)

This pass checked titles by date and checked each sponsor line against the resolution's own header.

**Corrected:**

- **Payee rank.** Chapter 1 ranked 777 Nutley, LLC first "among all payees". It is first among suppliers paid ($9.03 million, ahead of F. Basso Jr. Rubbish Removal at $8.24 million). School and county taxes, pensions, benefits and debt payments are larger.
- **Who brought the Greco retainer.**
  - Each Greco resolution was "introduced by" the sitting Mayor "on behalf of the Board of Commissioners": Mayor Tucci in 2021, Mayor Scarpelli in 2022 and 2023, and Mayor Kelly in 2024, 2025 and 2026. The page had said Commissioner Tucci introduced the first retainer.
  - The individual acts are the seconds. Commissioner Petracco seconded the 2021 award (Res. 323-21). Commissioner Tucci seconded the 2022, 2025 and 2026 renewals (Res. 270-22, 282-25 and 284-26). Both had received gifts from Thomas Greco.
  - The gift table, the who-acted panel, the step list, the research rows (OC07, OC10, OC13, OC14, OC22, OC29), the ON3 case file and the README now say so.
- **Mayor Tucci, not Commissioner Tucci, in 2021 and early 2022.** The minutes and resolutions call Tucci "Mayor" until May 2022. Rows OC01, OC05, OC07 and OC09 and the case file are corrected.
- **Card G3**, which is not shown on the page, had the same every-year-split error and a first-person "I read". Both are fixed.
- **"Nutley Records Requests" doc.** It tied Resolution 189-25 to the Kingsland Street parcels. It now says 189-25 covers the Roche Innovation Center plan, and that the Kingsland Street agreement is still to be approved under 188-25.

**Checked and left as they were:**

- **Thomas Evans's titles.** The January 7, 2025 minutes list "Thomas J. Evans, Commissioner"; Evans is called Deputy Mayor from September 2025. So "Commissioner Evans" for January 2025 and "Deputy Mayor Evans" for September and December 2025 are both right.
- **The 2024 Inglesino Taylor award.** It was adopted November 9, 2023, when Scarpelli was Mayor.

## Fourth pass: every source checked (Version 32, November 2, 2026)

**How the check worked.**

- We paired every sourced line on the page (368 lines, 450 records) with the text of the records it cites, and read them side by side. The headline layer came first: chapter openings, numbers, answers, options, names and proof tiles. Then the dropdowns: tactic cards, steps, tables, cards, family records and the glossary.
- We re-checked every quotation in the 14 cited research tables against the cached source documents: 401 verified, none missing.

**Corrected:**

- **The "No. 1 supplier" number.** It cited three records, none of which shows the ranking. A new row, AR38, records our count: 777 Nutley, LLC received $9,031,750, ahead of F. Basso Jr. Rubbish Removal at $8,239,975. Only pass-through payees received more.
- **The flood study.**
  - "Has never been posted" and "no resident has seen" went beyond the record. Both now say what the record supports: no final report is among the Township's posted files.
  - The promise, "hopefully within the - a month", had been quoted as "within a month". It is now quoted with the break, or paraphrased.
- **Sponsor wording.** Two more resolutions read "on behalf of the Board", and the page now says so: Ordinance 3539, the gift-rule repeal, and several of Commissioner Evans's change orders.
  - Card L2's "Commissioner Evans introduced both" read as if Evans introduced the State law. It now says Evans introduced Nutley's rule in 2018 and, on behalf of the Board, its repeal.
- **Titles by date.** The minutes call Thomas Evans "Commissioner" through July 1, 2025 and "Deputy Mayor" from July 15, 2025.
  - The June 17, 2025 escrow item is corrected, along with research rows OC16 and OC32.
  - OC11 (June 2023) now says Mayor Scarpelli.
- **Missing citations added:**
  - RF40 for the nepotism policy's scope;
  - ON01 for the 2022 start of the school-space committee;
  - F18a for "the Township Attorney's firm".
- **A missing-record line.** The line about the purchase agreement and renovation estimates now says what the search showed: neither is among the posted files we searched.

**Checked and left as they were:**

- **The $2.8 million appraisal.** The transcript gives the building at about $2.2 million and the corner lot at about $600,000. The S002 quotation now includes the lot, so readers can see the sum.
- **The gift table's sponsor lines.** They match the resolution headers.

**Added for readers:**

- **"Names on this page".** A dropdown in the header, linked from the section bar, lists the 13 private people and firms with a role, a grade, sources and their chapter.
- **Chapter 4's first number.** It now contrasts the two rules: any relative by blood or marriage under Nutley's own policy, against two kinds on the State form. It no longer repeats chapter 1's brother.
- **The seconds.** The gift table names Commissioner Tucci as seconder of the O'Toole Scrivo (2023 and 2024) and Iacullo, Martino & Reinitz (2023) awards. Partners at both firms gave $2,000 each to Commissioner Tucci's committee in 2024.

## Fifth pass: read as an older resident (Version 34, November 2, 2026)

We read the page as an older Nutley resident who uses a phone or tablet only a little.

**What got in the way:**

1. Small print. Body text was 16 px, and the "source" links were about 12 px, pale, with a dotted underline.
2. Letter grades ("A", "C") that mean nothing without opening a legend.
3. No plain-words account. The chapter openings use "bill lists", "redeveloper", "no-bid", "PILOT" and "by right".
4. Dropdowns that do not look tappable.
5. Abbreviations: "$9.03M", "2.1×", and symbols on the tactic cards (✓5 ≈1 ?1).
6. No help for someone who reads with difficulty.

**What changed:**

- **A short version first.** "The short version, in plain words" now sits right under the headline. It has five sentences, one per chapter, each with its sources and a "Read chapter N" link, and a closing line that says it is our opinion and how to check it. It reads at grade 7.1.
- **Plain words in every chapter.** An "In plain words" paragraph sits under each headline (grade 6.8). The build holds these, like the rest of the page, to official records or our counts of them, and checks them against the banned-word list.
- **"Listen" buttons.** They read the short version, or a chapter's plain-words paragraph, aloud in the browser's own voice. Where a browser has no voice, the button does not appear.
- **"Text size" button.** It has three steps (normal, large, larger) and is remembered on the device. The default text is one step larger: body 17 px, small text 15 px. The page fits a 360 px phone at every size.
- **"source" is a visible, underlined link** in the link colour, with a bigger tap area.
- **Labels in words.** "Record", "Our count", "Not an official record" and "Lead only" replace the letters A, C, B and D. The "What the labels and charts mean" legend gives both.
- **Every dropdown says "Open" or "Close"** in a button-like label. The small triangle is gone.
- **"How to use this page"** gives four steps in plain words: tap source, tap Open, tap a dotted word, use Text size.
- **Plain amounts and words:**
  - "$9.03 million" and "2.1 times" replace the abbreviations.
  - The tactic counts read "5 shown in the records · 1 our reading · 1 not public".
  - "Colors: automatic" replaces "Theme: auto".
- **No grade letters in running notes.** "(grade C)" and "(A)" were removed from the text.

The page is longer on a phone, 34,500 px, because the type is bigger. A reader who stops after the short version still has the whole argument, with its sources.

## Sixth pass: every statement for a reader with no background in local politics (Version 35, November 2, 2026)

We read every statement as someone who has never followed town government, and marked each word or idea such a reader would not know.

**What we found:**

- The glossary had 32 entries, but only 13 could be tapped where they appear, and only in some kinds of text, one per paragraph.
- Many common words had no definition at all, and the short version named "Commissioner Tucci" without saying what a commissioner is. The undefined words were:

  | Kind | Words |
  |---|---|
  | Records and meetings | minutes, settlement, closed session, Municipal Clerk |
  | Companies and places | LLC, ON3, Roche, Prism and PB Nutclif, M-O zone |
  | Board votes and offices | seconded, Aye, Deputy Mayor, Planning Board, Zoning Board |
  | Land and building | redeveloper, site plan, overlay zone, appraisal, title, deed, paper street |
  | Money and hiring | bond, surplus sale, outside counsel, fair and open process |
  | State bodies and rules | Local Finance Board, State Comptroller, nepotism |

- Some numbers and options used insider phrasing:
  - "held title" and "voted Aye";
  - "abstains on that payee's line";
  - "preempted";
  - "PILOT forecast tool";
  - "contribution disclosure";
  - "certify a noise officer".

**What changed:**

- **A plain opening.** The short version now opens by saying who runs Nutley: "Nutley is run by five elected commissioners. Together they are the Board of Commissioners, and each one also runs a town department." (RF15)
- **23 new plain definitions,** 55 in all. Each is one or two sentences, sourced wherever it states a Nutley fact.
- **Tap-to-explain rebuilt.** The first use of each hard word in every chapter, and in the short version, is now a dotted-underlined button that opens its plain meaning. It works in any text, several words per paragraph, but not in headings, buttons or quotations. 145 words across the page can now be tapped.
- **Plain wording in place of insider phrasing.** Facts and sources are unchanged.
  - "Legally owned the building" replaces "held title", and "voted yes" replaces "voted Aye" in our own sentences.
  - Chapter 1's opening says what a bill list is.
  - Chapter 2's claim says what Prism and ON3 are, and its opening says what "by right" means. The warehouse sentence is rewritten.
  - Chapter 3's claim describes the signed gift statement in plain words. Its headline reads "Nine no-bid contracts to four firms whose people gave to campaigns".
  - Chapter 5's first number says what minutes are.
  - The options are rewritten in everyday words: "step aside from voting on any payment to that company", "a 2023 State law overrode local rules", "the State's tool for estimating what a tax break will cost the town", "ask for records under the State's records law (OPRA), and appeal if the Township says no".
- **Renamed heading.** "Options on the record" is now "What can be done, and why".

**Checks:**

- Every text block reads at grade 10.3 or lower; the plain-words layers read at about grade 7.
- All eight views load cleanly, the page fits a phone at every text size, all 384 source buttons work, and the pronoun scan is clean.

## Seventh pass: clean-up and reorganization (Version 36, November 2, 2026)

**What the earlier passes had piled up:**

- **The top of the page summarized the five chapters three times in a row:** the short version, the "argument, chapter by chapter" list, and the five-proofs dropdown.
- **Each chapter stated the same facts in five layers before its first chart:** the headline, the claim line, "In plain words", the numbers, and "What the record shows". In chapter 1, the $1.8 million → $9.8 million and the three "yes" votes appeared again and again.
- **The page never said who the five commissioners are** or which department each runs, though nearly every line names one. It also didn't explain why the page says "Mayor Tucci" for 2021 and "Mayor Scarpelli" for 2022 and 2023.
- **Nothing showed the whole story in time order across chapters.**
- **No chapter said in one line why it matters to a resident.**

**What changed:**

- **The short version names the five commissioners** in its first sentence. Each of its five items now starts with its chapter's name ("The 777 deal.", "Kingsland Street and ON3.", and so on).
- **Our view is now the opinion and its limits**, then three dropdowns. The duplicate chapter list is gone. The dropdowns are:
  - **"The five commissioners: who they are and what each did".** Each entry gives the commissioner's role and department, from the May 21, 2024 reorganization minutes (GW-KELLY, GW-EVANS, GW-PETRACCO, GW-SCARPELLI, GW-TUCCI). It also gives Evans's Deputy Mayor title from July 2025, and when Tucci and Scarpelli were Mayor. Order: Mayor, Deputy Mayor, then the other three alphabetically.
  - **"Everything in date order, 2021 to 2026".** 18 events from all five chapters, each with its sources and a link to its chapter.
  - **"The five proofs"**, unchanged.
- **Each chapter now opens:**
  1. headline;
  2. "In plain words", ending with a sourced "Why it matters" line;
  3. a dropdown, "The exact record, with names, dates and quotes", holding the formal record paragraph;
  4. the three numbers;
  5. their side and the record's answer.

  The claim line is retired, because the plain-words paragraph says the same thing more simply. "Why it matters" lines are held to official records or our counts of them, like every other line.
- **The Listen button** now also reads "Why it matters".

**Checks:**

- Readability: the headline block reads at grade 3.7; the plain-words layers at 6.8 to 7.1.
- On a phone, the page is 33,235 px, down from 34,532 px, despite the additions.
- All eight views load cleanly at every text size. All 412 source buttons work, and the pronoun scan is clean.

## Eighth pass: what proves the case, and what does not (Version 37, November 2, 2026)

The question for every part of the page: does it help a resident see how the Board serves insiders? Parts that do stay, and the strongest move up. Repeats, neutral background and side topics leave the page. They stay in the repository (`data/`, `research/`, `analysis/`) for anyone checking our work.

**Moved up, because it proves the case:**

- **Chapter 1's two strongest charts** had been inside closed tactic cards at the bottom of the chapter. They now sit open in the chapter:
  - "I recused myself from every vote" beside the three Aye votes that paid the group $3.18 million;
  - every value the record puts on the property, against the $9.8 million price.
- **Chapter 1's plain words** now give the order of events: the 2021 study on Mayor Tucci's resolution, the 2023 purchase by the group that includes a brother, the $9.8 million deal, and the recusal statement against the minutes (four abstentions, three yes votes). The short version quotes the recusal statement too.
- **Chapter 2 now says who worked the deal for the Township.** This was the insider link the chapter lacked. A new box, "Who worked the deal for the Township", gives the record:
  - the special counsel who presented the one-day settlement is from O'Toole Scrivo (RC24);
  - that firm's no-bid ON3 contract went from $50,000 to $148,516 in four raises (TX12);
  - seven months before the award, its two named partners each gave $1,000 to Commissioner Tucci's committee (F035, F036);
  - Thomas Greco Publishing has been paid $359,000, without bidding, for "government relations" on the Roche site.

  The box also says that no gift from Prism, its companies or Eugene Diaz was found. The number $148,516 replaces "0 of 2 documents posted", which chapter 5 covers.
- **Each chapter now carries "Our judgment" under the record**, so the opinion is stated where the proof is. Four are the tactic cards' judgments; chapter 2's is new.
- **The five commissioners' lines** now name acts the reader sees in the chapters:
  - Mayor Kelly moved the one-day settlement vote and the Kingsland plan;
  - Evans introduced the gift-rule repeal;
  - Petracco introduced the Antonelli awards;
  - Scarpelli introduced the 2023 Bruno and Ferraro award (checked against Resolution 259-23).

  Mentions of awards that appear nowhere else on the page (the Inglesino Taylor award, the Franklin Avenue fee waiver) are gone.
- **Chapter 5's short-version line** now says what the missing record hides: two nights that paid the 777 group have no minutes, and the 777 appraisal and the Kingsland settlement are not posted. The flood study moves to chapter 5's detail.

**Removed from the page:**

- **The five-proofs dropdown.** It was a third summary of the short version and the chapter numbers.
- **The network map** (65 offices, boards, people and firms). Most of its links are the ordinary structure of government: who reports to whom, who sits on which board. "Names on this page" and each chapter's named ties show the insider links more clearly. The map's data stays in `data/network.json`.
- **Chapter 1's "Follow the money" loop.** It restated the plain words; the recusal chart now carries the point.
- **Chapter 2's step lists** ("The six weeks step by step", "Before the settlement"). They repeated the timeline chart.
- **Chapter 2's "What the Board has not done".** It repeated the options.
- **The Kingsland site's history**: the old wastewater plant, the River Road comparison and other towns' bans.
- **Two data-center options** (a noise ordinance; bans in other zones). These are land-use policy, not the insider problem.
- **Two zoning rows** (coverage, parking).
- **Finding cards that do not show insiders benefiting:**
  - G1, unnamed suppliers; it concedes most are probably cooperative purchases;
  - G2, salary ordinances;
  - G5, the campaigns' printer;
  - R1, staff hired through their own firms;
  - P6, notices that do not match resolutions: two of 117;
  - P1 to P4, which appeared twice; they remain in the firm-by-firm timelines.
- **Chapter 5's "When someone outside looked".** It mixed in the school district's State monitor, which is not the Board of Commissioners. Its other items repeat the chart and the options.
- **"Other records, and where they are".** Its posted rows now sit in one fair line in "their side": agendas for all 145 meetings, recordings for 141.
- **The Greco department-split bars.** Five equal bars now read as one sentence.
- **One B-graded line in the Tucci family record** (a sewer commission chair). The Township does not choose that commission or set its charges.
- **Seven glossary entries** no longer used on the page.
- **The data the page no longer shows** is still built and checked, but not sent to the page. The bundle fell from 720 KB to 428 KB.

**Errors found and fixed:**

- **A malformed row in `research/key-statements.csv`.** S002 (Commissioner Evans on the appraisal) had an unquoted comma, so the build read part of the quotation as the grade. The build had flagged it as a problem since the fourth pass (commit bb551b4). The page had shown that statement with a garbled label and a cut-off quotation. The row is now quoted, and the build reports no problems.
- **The same kind of error in three other tables.** One trailing note each in `data-center-actions.csv`, `family-ties.csv` and `money-flows.csv` was split. No grade or link was affected.
- **Chapter 3's plain words implied the four gift-giving firms got the change-order raises.** Six of those eight contracts are Inglesino Taylor's, and no gift from that firm or its people was found. The page now names both firms. Logged in "Corrections we have made".
- **At the largest text size on a 360 px phone, chapter 4's family records pushed the page 6 px sideways.** The record label now sits above its line on phones at larger sizes.

**Checks:**

- The page opened in full is 19,101 words, down from 23,731. Closed, it is 6,121 words, up from 5,655, because the two charts now sit open in chapter 1.
- All eight views load cleanly, with no sideways scroll at any text size.
- All 335 source buttons open their records.
- The pronoun scan is clean, and every text block reads at or below grade 11.
- The quotes in the repaired tables verify against their cached sources.

## Ninth pass: stronger points, and options where they were missing (Version 38, November 2, 2026)

- **Chapter 1's "No. 1" number now gives the comparison.** 777 Nutley, LLC was paid $9.03 million in eight months, more than the garbage hauler's $8.24 million over almost six years (AR38).
- **New options, each resting on a record:**
  - Chapter 1: pay nothing more on the 777 deal until the deed is recorded and the closing papers are posted. $9.03 million of $9.8 million is paid, and there is no deed in the State's file through June 2026.
  - Chapter 2: post any settlement or redevelopment agreement two weeks before the vote. The ON3 settlement was approved the evening after it arrived, and it is still not posted.
  - Chapter 2: post O'Toole Scrivo's ON3 bills, so residents can see what each of the four raises paid for.
  - Chapter 5: review the 74 private-session minutes and release those whose reason has passed. N.J.S.A. 10:4-13, added as AR41 and checked word for word, requires each closed-session resolution to say when the discussion can be made public.
- **The 45-day minutes option is now a Board rule, not a deadline.** It now cites the Appellate Division's holding that 58 and 94 business days were not "promptly available" (AR39). It no longer implies a court-set deadline, which that court vacated.

## Tenth pass: read as a resident, then as a civic-technology reviewer (Version 39, November 2, 2026)

**As a resident:**

- **Every option is rewritten in a plain, human voice.** Each now says who acts ("You can", "The Board should", "Each commissioner should"). The "Why" line reads as one sentence, with its label and sources at the end instead of breaking it in the middle.
  - Example: "Hold back the last $770,000 until the Township actually owns the building."
  - Each option still rests on a record and passes the same checks.
- **The five closing steps are rewritten the same way.** For example: "Ask the State to look", "Close the gaps in the rules".
- **Lines that were hard to follow are clearer:**
  - "saved about $1.5 million and a year" now reads "a year of time";
  - "meaning Commissioner Tucci took no part" now reads "in other words";
  - "Three months later it sold the site" now says the redeveloper sold it;
  - the short version's relatives line now reads naturally;
  - "Ranked by how much each would settle" now reads "how much each would tell us";
  - "preempted" now reads "overrode";
  - "Their side is given with each proof" now reads "in each chapter".
- **Chapter 5's lede** no longer promises a list of other records that the previous pass removed.

**As a civic-technology reviewer:**

- **Preserving the evidence.** The cited documents were cached only in a temporary workspace. If the Township changed or removed a file, nothing would show what it had said.
  - `scripts/source_manifest.py` now writes `research/source-manifest.csv`: the SHA-256 fingerprint, size, type and save date of each document the page links to.
  - 226 of 255 links are fingerprinted. The other 29 are live database pages (the State's campaign-finance search, the towns' meeting lists, the State's tax-list downloads), whose figures are kept in our tables.
  - The About section explains this to readers.
- **Guarding the data.** The build now refuses any research table with a row whose column count is wrong. That kind of error garbled S002 for four versions.
- **Fairness in labels.** Chapter 5's fairness line is a fact in the Township's favor, not a statement anyone made. It is now labeled "In the Township's favor", not "Their side".
- **A no-JavaScript notice.** The page says plainly that it needs JavaScript, instead of showing a blank screen.

**Checks:**

- All eight views load cleanly, with no sideways scroll at any text size.
- All 339 source buttons open their records, and all 12 chart click-targets open.
- The pronoun scan is clean, and every text block reads at or below grade 11.

## Eleventh pass: a second outside review, checked line by line (Version 40, November 2, 2026)

A second AI-assisted review ("Nutley Civic Map — Review: Areas to Improve With Sources") was checked against our cached records, and new sources were fetched where it cited them. What held was applied. What could not be verified was left out.

**Held, and fixed:**

- **Two Iacullo contracts were misread.** Resolutions 112-22 and 294-22 showed ceilings of $4 and $4,200, because the scanned amounts had spaces in them. Each is $42,000 (Resolution 112-22's text and the November 1, 2022 agenda). The count of nine contracts is unchanged.
- **Award records were incomplete.** Seven awards were missing their terms, now filled in from the resolutions, and Resolution 296-23 was missing its link.
  - With its term filled in, the 2023 Bruno and Ferraro award now has the firm's $300 gift inside its contract year. The award is $15,000, under the $17,500 line.
- **Records with two grades rendered badly.** F032 to F045 ("A (record); C (link to the firm)") showed a sentence inside a badge. They now show two badges.
- **The Greco chart repeated its links.** Each bill list appeared five times, once per department line. Each now appears once, with its total.
- **CSS bugs.**
  - A comment had broken the zoning table's selector, so the table never got its minimum width.
  - A stray closing brace and an empty media block were left over from the previous pass.
- **Page setup.**
  - The page language is now set to English, for screen readers and the Listen button.
  - The D3 chart library is pinned with an integrity hash; the CDN file is byte-for-byte our vendored copy.
  - If D3 cannot load, the page still works, and each chart shows a note pointing to its table.
- **Wording slips.**
  - The repeated word in "9 contracts contracts" is gone.
  - "Pass-through" is defined again; chapter 1 uses it.
  - Matchers for two words the page no longer defines are removed.
  - "I" and "mine" in record notes now read "we" and "our".
  - The three unshown family records are no longer sent to the page.
- **Scanning marks in quotations.**
  - The reporter's line numbers in the vote transcripts are gone, as is a roll-call column read onto the reorganization quotes.
  - "toa" and "L LC" are mended.
  - The sources' own typos ("delated", "Changer Order", "To Commission Tucci") are kept and marked [sic].
  - The stored quotes still match the cached text word for word; only the page's display changes.
  - "Iaccullo" in our own text is corrected.
- **Links and file names.**
  - The 20 links with spaces are encoded.
  - The 21 records that are counts now say where to repeat the count.
  - The record panel no longer names working files a reader cannot open.

**New records, fetched and quoted word for word:**

- **S068, the Board's data-center FAQ (September 25, 2026).** It is now the Board's side in chapter 2: "several months of negotiations", court rulings against Nutley, a trucking terminal, legal fees. Chapter 2's headline "Settled in a day" overstated the record. It now reads "Approved the day after it arrived". This is logged in Corrections.
- **S069 and S070, the Township's release of June 18, 2025.**
  - Josh Zielinski, the O'Toole Scrivo lawyer who presented the settlement, called a Kingsland Street data center "a definite plus and benefit and bonus". His firm is confirmed by the June 3, 2025 minutes: "My name's Josh Zielinski. I'm from the law firm of O'Toole Scrivo."
  - Prism's principal thanked the commissioners for working "way past midnight on many, many nights" in the two weeks after the vote.
- **S071 and S072, the Township's posts of September 28 and October 1, 2026.** The Township's case for 777 is now in chapter 1's "their side": the school board's offices, 10 Pre-K classrooms, and no $70- to $80-million referendum.
- **OC34 and OC35, the Greco podcast and the firm's release.**
  - The Township's posts name a Thomas Greco as host of its "Inside Nutley" podcast, which features the commissioners.
  - The firm's release says its interns cover Township events.
  - Our earlier note that nothing linked them is corrected. The page also says no posted record shows whether the retainer pays for the podcast.
- **S067, N.J.S.A. 19:44A-20.26.** Before any no-bid contract over $17,500, a firm must give the Township a list of its political contributions.
  - The list is now among the records to ask for.
  - Chapter 3's option now asks the Board to post it.
  - Card P2 no longer says the partners' shares are "not in the Township's records"; they are in no posted record.
- **FT02e, the $200 vehicle sale.** Both steps sat in Commissioner Tucci's own agenda section: the call for bids (Resolution 26-26, February 3, 2026) and the award to Gerard Tucci (Resolution 43-26, March 3, 2026). The March 3 minutes are not posted.

**Not adopted:**

- **The 2018 Supreme Court decision in Kean (233 N.J. 566).** Its existence and date are confirmed, but its full text could not be reached (Justia 403, the courts' site blocks automated access, Leagle shows only the caption). The quotes the review attributes to it are not used. AR39's note flags it for the lawyer.
- **The school district's forensic audit.** The source is a newsletter (B), and the school district is not the Board of Commissioners.
- **eCode360 for the old zone's rules.** The site blocks automated reading. DA29 stays labeled "Not an official record" until someone checks it by hand.
- **The legal readings.** These are the change-order rules, the 30-year lock under the redevelopment law, and the online-auction rule. They remain questions for a lawyer.
- **"Move the head tags."** The artifact host supplies the document's head by design. The page language is now set from the script instead.
- **A per-claim "response" field.** It waits for the right-of-reply letters.

**Checks:**

- The build reports no problems, and every new quote verifies against its cached source.
- All eight views load cleanly, with no sideways scroll at any text size.
- All 346 source buttons and all 12 chart targets open.
- With D3 blocked, the page still loads.
- The pronoun scan is clean, and every block reads at or below grade 11.
- 249 of the 278 cited links are now fingerprinted.

## Twelfth pass: one layout for every reader, their words beside the record (Version 41, November 2, 2026)

**Four readers, read through:**

- **A young reader on a phone, skimming.**
  - Wants: the story in a minute, a reason to care, something to do.
  - Found: the short version worked, but the action steps sat near the end of the page, and the theme the user named was nowhere stated: the Board points elsewhere, yet it makes the rules.
- **A middle-aged homeowner near Kingsland Street.**
  - Wants: what the data center means for the street, who decides, and when to show up.
  - Found:
    - Their side and the record were two paragraphs that read alike.
    - Several options said what to do but not how.
    - The Mayor's "we can't dictate" was buried in chapter 2.
- **A renter.**
  - Wants: to know whether any of this is theirs to act on.
  - Found: nothing said renters can use the same tools.
- **A retiree on a fixed income, not at ease with technology.**
  - Wants: big text, read aloud, a phone number, a meeting time, nothing hidden.
  - Found:
    - The text-size button sat below several boxes.
    - "Colors: automatic" meant nothing.
    - Phone numbers broke across lines.
    - The exact-record dropdown sat between the plain words and the numbers.

**The layout that serves all four:**

1. **Top of the page.** The reading tools ("Text size", "Light or dark") come right under the headline.
2. **The short version.** It gains a sixth line, "Pointing elsewhere", linked to the new section, and is followed by three large buttons: Speak at a Board meeting, Ask the Clerk for a record, File an ethics complaint, "renters included".
3. **Each chapter, in one order.** Headline, plain words and why it matters, three numbers, their side beside the record (two boxes side by side on a wide screen, stacked on a phone), our judgment, the proof, then what can be done. The exact-record paragraph moves into "The detail behind this chapter".
4. **Every option says who, what, why and how.** "You can" options come first, each with a How line: the Clerk's phone and hours, the Local Finance Board, the Comptroller's hotline, meeting times, the Legislature's district list, the Government Records Council. Each How line rests on an official record. Phone numbers no longer break across lines.
5. **New section, "What they say, and what the record shows".** Ten statements, each beside the record. There are two groups:
   - when Board members say a decision is someone else's (the State, the developer's sign, the Planning Board, the law);
   - when their words and the record disagree (the recusal statement, "abstained on every payment", the $1.5 million savings no one can check, the flood report "within a month", "committed to transparency").

   The page does not call anyone a liar: the record can show a statement was wrong, not that the speaker knew it.
6. **"What you can do" comes before "What should happen".** It says plainly that renters can do every step.

**A fairness correction found while building the section.** The page had presented the January 2024 repeal of Nutley's stricter gift rule as the Board's choice ("gave up the stricter local rule"). The State's own notice (S048) says the 2023 law ended local authority and told towns to repeal such rules as housekeeping. The repeal is now described that way and no longer counts against the Board. Chapter 3's third number is now the $359,000 Greco retainer, and the correction is logged on the page.

**New records, quoted word for word:**

- **S073 to S076:** the Township's June 2025 release and the Board's September 2026 FAQ.
- **RF63:** the Comptroller's hotline.
- **RF64:** the Government Records Council's complaint page.
- **RF65:** the Legislature's district list.

**Clean-up for the final version:**

- 135 style rules for parts no longer on the page are removed, and 7 shared rules trimmed. The stylesheet is 14% smaller, and a section-by-section comparison shows the same layout before and after.
- Unused data no longer ships: the old proof tiles, the money loop and the card kinds.

**Checks:**

- All eight views load cleanly, with no sideways scroll at any text size.
- All 374 source buttons and all 12 chart targets open.
- The pronoun scan is clean, and every block reads at or below grade 11.
- Every quotation in the new section matches its record.

## Thirteenth pass: more useful quotes (Version 42, November 2, 2026)

Searched the cached minutes for statements that show the pattern, and checked each word for word against its source.

**Four new records, now in "What they say, and what the record shows" (the section grows from 10 rows to 13):**

- **S077, Commissioner Evans, October 15, 2024.** To a resident who knew three commissioners well and had asked them to act on a matter: "You are putting them in a position where, on this matter, because of relationship, they must recuse themselves from this matter."
  - It shows the standard the Board states in public.
  - It was about friendships with a resident, not a brother. The page says so, and leaves whether a brother's stake required recusal to a lawyer or the Local Finance Board.
- **S078, Commissioner Evans, May 6, 2025.** Asked by a resident whether there was a "triple bid" on the 777 renovation, Commissioner Evans said bidding was something "we're not required to do because it's a capital purchase."
  - Not being required to bid is not a reason the work could not be bid.
  - No bid, estimate or second price is posted (AR33).
- **S079 and S080, the Board's planner, July 7, 2026.** Asked who decides on a data center, the Board's planning expert, Fran Reiner of FAR Planning, said:
  - "That redevelopment plan does allow the use of a data center."
  - Allowing it "was a board of commissioners' responsibility in terms of the ordinance side of it."

  This was the same meeting where Mayor Kelly said limits were not something the Board could dictate (DC08). The Board's own planner contradicts the deflection.

**Searched and not used:**

- Exchanges between officials and a resident who is suing the Township. A pending lawsuit is not our case, and the resident is a private person.
- A resident's own speculation about the settlement. It is not an official's statement.
- An official telling a resident in 2022 that he "can't answer for Mayor Tucci". It is an ordinary answer, not evasion.

**Also noted for the lawyer:** the Planning Board's members and counsel disclose and step aside from conflicts openly in their minutes (for example, May 21, 2025), which is a local example that recusal can be done in plain view. It is not added to the page, because the contrast needs a closer look at each case.

**Checks:** all quotes verify against the cached minutes. All eight views load cleanly, with no sideways scroll at any text size. All 380 source buttons and 12 chart targets open. The pronoun scan is clean (two pronouns found and removed).

## Fourteenth pass: sources expanded and re-verified (Version 43, November 10, 2026)

**Re-verified.** Every quotation the page rests on was checked again against the cached documents: 629 passages across 19 research tables, 0 missing. The refreshed campaign-finance pull for the five commissioners' committees (all 7 entities, 394 rows) found no contribution newer than June 2, 2026, so the gift tables are current to November 10.

**What changed in the world since October 31, and what the page now says:**

- **The Township replaced its meeting portal.** The old address (nutleynj.org/agendas/691/) returns 404; /agendas now redirects to a meeting dashboard that loads each board's year from /meetings/year_events/. The page's "where to check" links and the records AR01, AR02, AR22, AR29, AR30 and AR31 now point at the dashboard.
- **Minutes: 7 of 22.** The dashboard list and all 29 Board event pages for 2026 were read on November 10. The Board met on November 5 (a Thursday; Election Day was November 3). No new minutes have been posted since October 31: still January 6, January 20, February 3, February 18, March 17, June 16 and July 7. None of the eight meetings since July 7 has minutes. November 17 is listed as cancelled. New record AR42; the headline, short version, "their words" row and records request now say 7 of 22 and 15 meetings without minutes.
- **Still no deed to the Township.** The State posted a new sales file on November 5, 2026 (YTDSR1A2027.zip) covering deeds recorded July 1 to October 20, 2026: 158 Nutley sales and none for Block 2304. New record TL40. The chapter 1 option, the "build through the seller" card and the timeline chart's marker now say "through October 20, 2026" instead of June.
- **Six more no-bid awards, November 5, 2026.** The agenda and the posted resolution packet carry 2027 contracts, each labelled a non-fair and open contract with the usual certification:
  - O'Toole Scrivo: tax counsel $42,000 (294-26) and employment counsel $25,000 (306-26), both introduced by Commissioner Evans; ON3 counsel $35,000 (307-26), introduced by Mayor Kelly along with the Board. $102,000 in one evening.
  - Antonelli, Kantor and Rivera: labor counsel $75,000 (295-26), introduced by Commissioner Petracco, the fifth yearly award in the series.
  - Inglesino & Taylor: OPRA and OPMA counsel $75,000 (297-26), the contract that grew to $182,800 in 2025, and affordable housing $15,000 (308-26).

  New records S081 to S084; rows added to the actions and award-windows tables so the firm timelines show them. No gift from these firms' people appears in the twelve months before the awards, so the count of nine contracts is unchanged. The minutes are not posted, so the votes cannot be read. The October 20 and November 5 bill lists carry no payment to 777 Nutley, LLC; payment sums on the page still run through October 6, and the About section says so.
- **The cut-off date is now November 10, 2026.**

**Checks:** build clean; every new quotation verified; 258 of 284 cited links fingerprinted; all eight views load with no sideways scroll at any text size; all chart targets open; pronoun scan clean.

## Fifteenth pass: the Planning Board, the 2027 schedule, and a collision repaired (Version 44, November 12, 2026)

**New records, each quoted word for word from its source:**

- **RF66, the 2027 meeting schedule** (Resolution 318-26, November 5, 2026): first and third Tuesday of every month, 7:00 p.m., third-floor Commission Chambers, 1 Kennedy Drive, with Thursday, November 4, 2027 and a possible December 30 year-end meeting as the exceptions. The "Go to a Board meeting" tool and the chapter 2 how-line now say so.
- **DA44, no Kingsland Street application yet.** The Planning Board's 2026 agendas and minutes were read through November 4 (the three scanned agendas were machine-read; two of them timed out and their minutes were used instead). No site plan for the Kingsland parcels has reached the board. The only ON3 item is a sewer-metering notice for the Innovation Center, noted October 21, 2026. The November 4 hearing concerned 437-441 Franklin Avenue. Chapter 2's record now says so, and that this is why the redevelopment agreement is the moment for limits.
- **DA46, the definitions still pending.** Since February 5, 2025 the Planning Board's agendas have carried "Review Status of Prohibited Uses and Definitions Submitted to the Board of Commissioners" as old business; on November 4, 2026 it was still there, and the October minutes record "Old Business: None".
- **DA45, Ordinance 3608** (adopted April 7, 2026, introduced by Commissioner Evans): the warehouse part of that package. It added warehouse, cold-storage and truck-terminal definitions and put those uses on the townwide prohibited list, fourteen months after the Planning Board sent them. It does not mention data centers.
- **S085, the Mayor at the Planning Board, May 21, 2025.** Asked about the package, the Mayor said (as the minutes record) that the list "was sent to Paul Ricci and Mr. Bruno, Township Attorney, who will address the recommendations with the Commissioners." A new "their words" row sets this beside the record: the Commissioners adopted the warehouse part eleven months later; the data-center definition the Zoning Board has asked for three years running is still not in the code.

**Also checked:** the Zoning Board's October 19 and November 16, 2026 agendas (machine-read) carry nothing on data centers. The October 20 and November 5 bill lists carry no payment to 777 Nutley, LLC.

**A mistake made and repaired in this pass.** The id DA43 was already taken, by the April 2026 warehouse-ban reading. My new record was written under the same id, which left the table reading DA43 with the old quotation and a wrong grade for one build. The original DA43 row is restored exactly as it was; the new record is DA46; the page's references were repointed; and the table parses cleanly again. Nothing wrong was published: the build's own grade check caught it ("stated grade A is stronger than its weakest source") before the page went out.

**Checks:** build clean; pronoun scan clean; 46 quotations in the data-center table verified, 85 in the statements table, 54 in the resident-facts table; 263 of 289 cited links fingerprinted; all eight views load with no sideways scroll at any text size; all 386 source buttons and 12 chart targets open.

## Sixteenth pass: how the money moves, the award notices, and the 777 debt cost (Version 45, November 12, 2026)

**Asked.** "Expand research and continue", then "Determine how money has an effect on our politics."

**Research applied.**
- The Clerk's notices of contracts awarded for October 20 and November 5, 2026 were read in full. The November 5 notice lists 23 contracts and confirms five of the six no-bid professional awards on that agenda (O'Toole Scrivo 294-26 and 306-26; Antonelli, Kantor and Rivera 295-26; Inglesino & Taylor 297-26 and 308-26) [S086, S087]. It does not list Resolution 307-26, O'Toole Scrivo's $35,000 ON3 counsel contract; with no minutes posted, whether it passed cannot be read [OC37]. The page now says "awarded" where the notice confirms it and "took up" for 307-26. The notice also shows the Board hiring Ricci Planning for 2027 as "planning expert for zoning Ordinance revisions" [DA47], and the October 20 notice confirms the Greco renewal [OC36].
- The Township's 2026 adopted budget and budget presentation: $340,104 of interest on notes and a $250,000 note principal payment, both new lines in 2026, which the presentation assigns to the 777 building ($7.75 million in short-term notes, to transfer to the school district in 2032), against $220,000 of lease revenue from the district [BF72 to BF76]. The lease covers 65 percent of the interest and 37 percent of the year's debt service. The Board was told in January 2025 that the lease would cover the first interest payment and "won't affect the municipal budget" [ON13]; the row is now in "Their words beside the record", and the 777 chapter's record column carries it.
- The district's own bill list (September 28, 2026) still pays $15,027.50 a month for its old offices at 371 Franklin Avenue [ON34]; a records request for both leases was added.
- The 2026 budget anticipates $2,562,000 in PILOT revenue [BF77].

**The money determination (chapter 3).** A "How the money moves" box, seven lines, each graded and sourced [AR43 to AR47 and existing records]: $440,503 of named campaign gifts over every cycle, mostly from individuals; $23,875 from 15 names the Township pays about $2.06 million; no-bid awards by resolution with a signed promise; four firms, nine contracts, gifts of $200 to $1,000 against contracts of $25,000 to $75,000 a year; a printer shared by the campaigns and the Township that no Board document names; $59,920 from the campaigns to 129 local groups; and the Board's own money ($9.8 million for 777, $2.56 million a year in PILOTs, $370,104 of uncovered 777 debt cost). The judgment line now reads: the checks are small and the contracts are not; what money buys is a place in the circle, and the Board chooses the no-bid route every time.

**Build and checks.** `budget-facts.csv` is now part of the evidence index (it was read for the tax tables but its rows could not be cited). Five lines that rested on our arithmetic or reading were regraded from A to C when the build flagged them. 629 + 18 quotations verified (0 missing); eight views clean, no sideways scroll at any text size, 12 chart marks open, pronoun scan clean, console clean; every block at or under grade 11. Two ELEC search links that now return 404 were pointed at the search site's front page.

## Seventeenth pass: full re-verification and the December update (Version 46, December 14, 2026)

**Asked.** "Review previously collected information. Verify and add if necessary or helpful."

**Re-verification.** The working caches had been wiped, so every cited source was downloaded again: 354 documents, 45 of them scanned and read again with tesseract, plus 88 State campaign records rechecked one by one against the State's record endpoint (all 88 match). Quotes from transcripts are matched against two text extractions of each PDF, because one extractor reorders the transcript columns.
- **Quotes.** 902 quoted records in 25 tables; 897 match their source today. The five that cannot be rechecked are sources that went offline or do not answer this environment: the Library's trustee page (the Township's own page carries the same list, FT01k), a 2016 trade-press page on the Greco firm (OC26), the Essex News Daily caption naming the Tucci siblings (the paper moved and the article is gone; O009), and Pennoni's ownership page (O012). Each record now carries a dated note.
- **Changed sources.** The Township's IT page added a credential and reordered its staff, so two quotes (F07a, F07b) were updated to the current text. The Planning Board record AR03 pointed at the retired agenda portal and now cites the meeting dashboard.
- **Fingerprints.** `research/source-recheck.csv` covers 489 links: 231 are byte-for-byte the files fingerprinted in November, 226 changed but still contain every quoted passage, 16 State campaign records match, 2 changed with nothing quoted from them, 8 have no earlier fingerprint, and 6 do not resolve from here. `research/source-manifest.csv` now fingerprints 282 of the page's 299 links.
- **Pronouns.** 26 descriptions and notes on evidence records (shown when a reader opens a source) used he or his for named people; all now use names or titles. The only remaining instances are inside verbatim quotations.

**Added, each with a checked quotation.**
- The December 1 meeting: the replacement agenda posted three hours before it (MT39); the Clerk's award notice, which again omits the ON3 counsel contract (MT40, OC38); the awards to the Banker Group, Millennium, Friend and Wenzel ($15,000), the Searle risk manager (paid by the Joint Insurance Fund), F. Basso Jr.'s recycling collection, and a one-year term for Integrity Recycling (MT41 to MT44, MT26).
- A $15,000 payment to 777 Nutley, LLC on the December 1 bill list, with no description. It is the first payment to the group since a $1,750 fee refund in February, and there is still no deed on record (F055, TL41, MT45). The deal timeline now shows it as a dated event, and its no-deed band ends at the State file's October 20 date instead of a stale June 30.
- The salary ordinance as introduced December 1: the IT Technician 3 maximum stays at $145,000 (MT46).
- Water and sewer from 2027: water minimum $22.97 to $35; sewer base for one- to four-family homes $30 to $45; per-unit sewer base for condominiums and apartments (RF67 to RF69, MT47).
- From the newly posted October minutes: the Mayor on the development committee meeting with the developer and on Reckitt (S088, S092); the Mayor's "Possibly" on whether publicity could prejudice the settlement (S089); Commissioner Tucci on the diesel spill (S090); the Mayor on the Greco retainer's split across departments (S091); the September minutes approved October 20 and still unposted (AR49).
- Minutes now posted for 9 of 25 meetings this year (AR48); the grid in `research/minutes-posting.csv` adds November 5 to December 3. A records-chapter line that still said "7 of the 21" was corrected with the rest.
- The Planning Board through December 2: no Kingsland Street application (DA48).
- The December 1 meeting table (`research/meeting-2026-12-01.csv`) joins the evidence index so the page can cite it.

**Checked and not used.** A local newsletter written by AI from the meeting video reports the ON3 contract was tabled after Commissioner Evans raised concerns, and that Commissioner Evans voted no on the Banker Group; it also misreports two items the Clerk's notice settles, so neither claim is used. YouTube blocks this environment, so the meeting videos could not be read here. The State's newest deed file is unchanged since November 5. A fresh pull of the commissioners' 17 campaign committees shows nothing after June 2, 2026.

**Build and checks.** The build reports no problems; every block reads at or below grade 11; the page renders its five chapters with no console errors and no sideways scroll at 360, 390 and 1280 pixels in light and dark, including both larger text sizes on phones; all 328 records the page cites resolve; chart marks open their sources.
