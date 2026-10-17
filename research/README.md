# research/ — staging area

Everything here is **staged research for the planning stage**. It is not on the maps yet. Files fall into three groups:

- catalogs parsed from Township records by scripts
- review results from independent checking agents
- new ties waiting to be accepted into `data/`

## Catalogs parsed from Township meeting files (2019–2026)

| File | What it is | Made by |
|---|---|---|
| `actions.csv` | Every Board of Commissioners resolution and ordinance stage, 2021–2026: number, meeting date, sponsor and department, keyword category, amount, title and document link | `scripts/parse_actions.py` |
| `payments.csv` | Every bill-list line, 2021–2026: PO, vendor, bill-list section, amount, and whether that bill list's parsed totals matched its printed totals | same |
| `vendor_totals.csv` | Bill-list totals per payee (names normalized) by year and section. Includes pass-through money (school and county taxes, pensions, health benefits) | same |
| `abstentions.csv` | Every "abstain"/"recuse" remark in the Board's verbatim minutes, with the preceding transcript | same |
| `board_files.csv` | Planning, Zoning, Historic Preservation, Rent Leveling and Shade Tree files, with block/lot numbers, addresses, applicants and attorneys mentioned | same |

Category labels in `actions.csv` are keyword guesses. Titles and amounts are the Township's own words.

## Review results

| File | What it is |
|---|---|
| `corrections-review.csv` | Two independent re-checks of the 30 corrections in `data/conflicts.csv` (Oct 17, 2026). Applied to `data/`. |
| `relationships-review.csv` | Re-check of the 88 mapped relationships. Applied to `data/` (25 fixed, 2 added). |
| `record-verification.csv`, `record-claims.csv` | Claim-by-claim verification of the 550 spreadsheet records. **In progress.** |

## New ties found by the research sweeps

`new-ties.csv` holds ties proposed by the research sweeps. Each was checked by a separate agent (`verdict`: confirmed, modified or rejected). For "modified" ties, the `fixes` column says what must change before the tie is accepted. Residential addresses are replaced with "[residential address]". A tie with a `privacy` note stays off the maps.

`patterns.md` summarizes patterns and coverage gaps reported by each sweep, with links to the documents.

Sweeps done so far, and where their verification stands:
- abstentions and recusals: verified
- professional appointments and contracts: verified
- vendor payments: verification running
- Planning Board: verification running
- redevelopment and PILOTs: verification running
- board appointments: not yet verified

Rows marked `not verified` must be verified before they are used.

Still to run:
- regional bodies
- Zoning Board
- documented kinship

The organization plan for the finished site is `analysis/site-plan.md`.
