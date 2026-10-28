# site/ — the draft resident-facing page

Status: **draft for review, not published.** Built October 24, 2026; the “18 families” chart check and the One Nutley section were added October 25, 2026; the department cards (with “Who decides what”) and the records scorecard (“What the Township posts”) were added October 26, 2026 from `analysis/area-by-area-review.md` (`data/departments.json`, `data/records.json`). The same day an opinion section, “Our view”, was added between “Not found” and “What you can do” (`data/our_view.json`; long form `analysis/our-view.md`). It is the only part of the page that draws a conclusion. On October 27 it was rebuilt around seven tactic cards (method in `analysis/tactics.md`), with two charts computed from the research tables at build time: the values the record puts on 777 Bloomfield, and the no-bid contracts that grew through change orders. `build_graph.py` checks the section separately: every statement must cite records; a standard's quotation must appear word for word in a record it cites; a part marked as shown must rest on grade A or B records and a part marked as our reading on grade C; every card must say what the record does not show; no stated grade may be stronger than its sources; the change-order totals in the cards must match the table; the thesis must keep its sentence saying what the record cannot show; and words that allege a crime are refused. Later on October 27 each card gained a one-line judgment in the publisher's voice, and a panel, "All five commissioners are on these records", shows what each commissioner introduced, seconded or voted for; the build refuses the section if a card lacks a judgment, if a commissioner is missing from the panel, or if a panel line is graded stronger than the weakest record it cites.

| Path | What it is |
|---|---|
| `dist/nutley-civic-map-draft.html` | The whole page in one file (about 820 KB). It needs no network and makes no third-party requests, so it opens from a file, an e-mail attachment or any static host. |
| `dist/nutley-civic-map-artifact.html` | The same page as a claude.ai Artifact fragment (about 540 KB): no document tags, and D3 loaded from cdnjs at the same pinned version (byte-identical to `vendor/`). Published privately from the session; republish the same file to update it. |
| `data/site-data.json` | The data bundle behind it: the start-here panel, six headline numbers, the household tax-bill figures, the money split, the five committees, the five featured cases (gifts, awards, payments), the family section (including the “18 families” chart check, counted from `research/family-file-claims.csv`), the One Nutley section (from `data/one_nutley.json` and `research/one-nutley-facts.csv`), the 19 cards (plain line, why it matters and exact wording) with their verified quotations, the glossary and what-you-can-do steps, the department cards and records scorecard, the “Our view” opinion section, and the tie network. Made by `scripts/build_graph.py`; every number comes from `research/*.csv`. |
| `src/` | `index.template.html`, `style.css` and `app.js` (D3 v7, plain JavaScript). |
| `vendor/d3.v7.9.0.min.js` | D3, ISC licence, kept with its header. |

## Rebuild

```
python3 -I scripts/build_graph.py     # reads research/ and data/cards.json, cases.json, family.json, one_nutley.json, plain.json, network.json; writes site/data/site-data.json and build/report.md; exits 1 if a check fails
python3 -I scripts/readability.py     # approximate reading level of each block of resident-facing wording
python3 -I scripts/build_site.py      # writes both site/dist/nutley-civic-map-draft.html (D3 inlined) and site/dist/nutley-civic-map-artifact.html (D3 from cdnjs)
```

`build_graph.py` checks that every evidence ID a card cites resolves to a verified row, that the page's own wording avoids the words it does not use about named parties, that each case's monthly payments add up to the vendor ledger, that the gifts-before and gifts-inside counts recomputed from the gift list agree with `research/elec-award-windows.csv`, that the money split adds up to the ledger total, that the four parts of the average tax bill add to its total and the eleven municipal-tax lines to the municipal tax, that every family statement cites a record and does not claim a stronger grade than its weakest source, and that the plain-language text avoids the banned words.

## What the page is not yet

- Not reviewed by the named firms and officials (each card says so), not read by a lawyer, and not through a privacy pass. Plan section 8 lists the steps before anything is public.
- Individual donors appear only in counts. The tie explorer leaves out a rank-and-file employee, a deceased relative and a county candidate for privacy (`EXCLUDE_ENTITIES` in `build_graph.py`); it now draws documented relatives who hold a board seat or an office elsewhere, and grade B links.
- No short mode, no translations, and no screen-reader pass yet (`analysis/plain-language-guide.md`).

## How the charts are formatted

Every chart on the page follows the same five rules, so a reader who learns one can read them all. A key near the top of the page ("How to read the charts") says this in two sentences.

1. **The headline states the finding**, in plain words and with the numbers in it ("A year after the group paid $1.8 million, the Township agreed to pay $9.8 million"), not a label ("Values of 777"). A short line under it says what is being compared. Headlines that quote a number are computed from the research tables at build time, so they cannot drift from the data.
2. **One color means one thing everywhere.** Where one bar or box is the point, it is orange; everything else is gray, for scale. Blue is money or action of the Township itself. Categorical charts (the five committees' donors) keep their own legend.
3. **The comparison is written on the chart**, next to the bars it compares ("↑ $1.0 million more than the group paid a year earlier"), so no one has to subtract.
4. **Values are labeled directly**, with no axis to decode; every chart opens as a table, and every number links to the record behind it.
5. **Relationships are drawn as a few boxes and arrows** ("Follow the money"), each arrow a sourced, graded sentence. The full tie network stays at the end of the page, for exploring.

## The connections map

"Explore the documented ties" opens on a guided case (`data/web_cases.json`): a row of seven cases, each showing only its own boxes and the links among them, with a short summary, "What to note when checking this part of the web" and "What would settle it". Notes cite evidence rows or map links; a dashed tag opens the link itself. "The whole web" shows everything. `build_graph.py` refuses a case whose boxes are not drawn, which has fewer than three links, or which cites a record that does not resolve. The review behind the cases is `analysis/connections-review.md`.
