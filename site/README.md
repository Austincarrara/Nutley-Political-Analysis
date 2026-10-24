# site/ — the draft resident-facing page

Status: **draft for review, not published.** Built October 24, 2026 from `analysis/connections-map-plan.md`.

| Path | What it is |
|---|---|
| `dist/nutley-civic-map-draft.html` | The whole page in one file (about 570 KB). It needs no network and makes no third-party requests, so it opens from a file, an e-mail attachment or any static host. |
| `dist/nutley-civic-map-artifact.html` | The same page as a claude.ai Artifact fragment (about 290 KB): no document tags, and D3 loaded from cdnjs at the same pinned version (byte-identical to `vendor/`). Published privately from the session; republish the same file to update it. |
| `data/site-data.json` | The data bundle behind it: six headline numbers, the money split, the five committees, the five featured cases (gifts, awards, payments), the 19 cards with their verified quotations, and the tie network. Made by `scripts/build_graph.py`; every number comes from `research/*.csv`. |
| `src/` | `index.template.html`, `style.css` and `app.js` (D3 v7, plain JavaScript). |
| `vendor/d3.v7.9.0.min.js` | D3, ISC licence, kept with its header. |

## Rebuild

```
python3 -I scripts/build_graph.py     # reads research/ and data/cards.json, data/cases.json, data/network.json; writes site/data/site-data.json and build/report.md; exits 1 if a check fails
python3 -I scripts/build_site.py      # writes both site/dist/nutley-civic-map-draft.html (D3 inlined) and site/dist/nutley-civic-map-artifact.html (D3 from cdnjs)
```

`build_graph.py` checks that every evidence ID a card cites resolves to a verified row, that the page's own wording avoids the words it does not use about named parties, that each case's monthly payments add up to the vendor ledger, that the gifts-before and gifts-inside counts recomputed from the gift list agree with `research/elec-award-windows.csv`, and that the money split adds up to the ledger total.

## What the page is not yet

- Not reviewed by the named firms and officials (each card says so), not read by a lawyer, and not through a privacy pass. Plan section 8 lists the steps before anything is public.
- The branches map ("roof and five pillars") from `analysis/site-plan.md` is not drawn yet; the page has the schematic and the five seats instead.
- Individual donors appear only in counts. The tie explorer leaves out a few people for privacy (`EXCLUDE_ENTITIES` in `build_graph.py`).
