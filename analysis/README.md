# Analysis

| File | What it is |
|---|---|
| [nutley-connection-map.md](nutley-connection-map.md) | **Start here.** Overview diagram and summary of power, reporting lines and money. |
| [maps/](maps/) | One Mermaid diagram per layer (governance, money, property, regional, family, pay-to-play, timeline), each with a table of every relationship, its grade and its source. PNG previews are in `maps/png/`. |
| [explorer.html](explorer.html) | Interactive version: filter by layer and evidence grade, click any line to see its source. Open in a browser. |
| [government-web.html](government-web.html) | A web of every current area of Nutley government: the five departments and what sits in each, the Mayor's portfolio, boards, appointed professionals and outside bodies, with 2026 budget lines. Built by `scripts/build_web.py` from `data/government-web.json`; every quote is matched word for word against its cached source. |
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
