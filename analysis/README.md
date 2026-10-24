# Analysis

| File | What it is |
|---|---|
| [nutley-connection-map.md](nutley-connection-map.md) | **Start here.** Overview diagram and summary of power, reporting lines and money. |
| [maps/](maps/) | One Mermaid diagram per layer (governance, money, property, regional, family, pay-to-play, timeline), each with a table of every relationship, its grade and its source. PNG previews are in `maps/png/`. |
| [explorer.html](explorer.html) | Interactive version: filter by layer and evidence grade, click any line to see its source. Open in a browser. |
| [government-web.html](government-web.html) | A web of every current area of Nutley government: the five departments and what sits in each, the Mayor's portfolio, boards, appointed professionals and outside bodies, with 2026 budget lines. Built by `scripts/build_web.py` from `data/government-web.json`; every quote is matched word for word against its cached source. |
| [case-777-bloomfield.md](case-777-bloomfield.md) | Case file on the $9.8 million purchase of 777–789 Bloomfield Avenue and 413 Kingsland Street: price, financing, payments, the sellers, and the recorded votes. |
| [vendors-and-owners.md](vendors-and-owners.md) | Where the supplier money goes by department and vendor, how work was awarded (checked against the Clerk's published contract notices), who owns the businesses (what the record establishes and what it does not). |
| [areas-of-concern.md](areas-of-concern.md) | Twelve areas where the record is thin or inconsistent (the 777 purchase, redevelopment deals including Diamond Spring, audit gaps, dual roles, salary ordinances, Medicare refunds, finance turnover, Township and school entanglement, unnamed payees, governing-body pay and benefits, documents that disagree), each with grade, what is missing and what to ask. |
| [opra-requests.md](opra-requests.md) | Ready-to-adapt public records requests that would settle the open questions. |
| [verification-report.md](verification-report.md) | How the source links were checked, and the 30 claims that did not hold up. |
| [campaign-finance-request.md](campaign-finance-request.md) | The NJ ELEC exports needed for donation data (ELEC blocks automated access). |
| [mapping-plan.md](mapping-plan.md) | The plan this work followed. |

## Data and scripts

- `data/entities.csv`, `data/relationships.csv`, `data/conflicts.csv`, `data/events.csv` hold the curated, graded dataset. These files are the source of truth for every map.
- `data/id-crosswalk.csv` maps Word-document record numbers to spreadsheet record numbers.
- `data/network.json` is the dataset bundled for the explorer.
- `scripts/fetch_sources.py` downloads and text-extracts every cited source. `scripts/check_evidence.py` shows the passages that support each relationship.
- `scripts/build_maps.py` regenerates the maps, `network.json` and the verification report from `data/`. `scripts/crosswalk.py` builds the ID crosswalk.

To rebuild after editing the CSVs:

```
python3 scripts/build_maps.py . path/to/cache/index.json
```

The cache index is optional; it adds the source-check counts to the report.
