# Campaign-Finance Data Needed from NJ ELEC

**Why this is a manual step:** NJ ELEC's search site (`elec.nj.gov/ELECReport/…`) is behind bot protection (Imperva/Incapsula). Every automated request returns a 212-byte JavaScript challenge page instead of data. That is also why the "Form L-2" link in the source files shows a placeholder. These are public records, so a person using a normal browser can export them; this environment should not try to get around the protection.

**What I need:** CSV or Excel exports from ELEC's public search. Either save them to `data/elec/` in this repo or attach them in chat. Once they arrive, layer 6 (campaign finance ↔ contracts) gets donation lines next to the contract lines it already shows.

---

## 1. Contributions *from* the Township's vendors (Contributor search)

ELEC → Reports → *Search Contributions* → Contributor name. Date range **2019-01-01 to today**. Export all results for each name below, including the firm name and principals where listed.

| Vendor (confirmed Township contract) | Contract evidence in this repo | Also search |
|---|---|---|
| Inglesino Taylor, LLC (formerly Inglesino, Webster, Wyciskala & Taylor) | G33: Res. 361-25 (≤$95,000), Res. 300-25, change orders | John P. Inglesino |
| Pennoni Associates, Inc. | G34: Res. 95-26 (≤$165,000) | — |
| Dassa-Haines Architectural Group, LLC | M08: Res. 265-25, 54-26, 123-26, 131-26, 245-26 | Joseph L. Haines |
| Gabriele Roofing & Siding, Inc. | M06: Res. 58-26 (≤$395,000, emergency) | — |
| Millennium Strategies, LLC | M09: Res. 1443 (≤$43,200) | Ed Farmer |
| The Law Firm of Bruno and Ferraro | M10: Res. 283-25 (≤$15,000) | — |
| FAR Planning LLC | Res. 360-25 (≤$75,000, ON3 planning), Dec 17, 2025 contract notice | Francis Reiner |

## 2. Contributions *to* Nutley candidates (Candidate search)

ELEC → Candidate / Committee search → Office: *Commissioner*, Location: *Nutley Township, Essex*, elections **May 12, 2020** and **May 14, 2024**. For each candidate, export the contribution reports (R-1). If a candidate filed only Form A-1 (a sworn statement that they will not raise or spend over the threshold), note that; it means no itemized contributions exist.

- John V. Kelly III · Thomas J. Evans · Alphonse Petracco · Joseph P. Scarpelli · Mauro G. Tucci
- For context: Maria Hamlin · Lorenzo (Larry) Marchese Jr.

## 3. Party-committee receipts, 2023–2026

ELEC → Committee search → export receipts for:

- Essex County Democratic Committee
- Essex County Republican Committee
- Nutley Democratic Municipal Committee (InsiderNJ lists Comm. Evans as Nutley Democratic Chair)
- Nutley Republican Municipal Committee

These matter because Nutley's Ord. 3539 (adopted 2024) repealed the local rule that disqualified vendors who gave to municipal and county parties above set thresholds (R10).

## 4. Business Entity Annual Disclosures (Form BE)

ELEC → *Business Entity* search, for each vendor in section 1, years **2023–2025**. Vendors with ≥ $50,000 in public contracts must file these, listing their political contributions.

---

**How the exports will be used:** each donation becomes a `donates_to` relationship (donor → committee, amount, date, ELEC report ID), graded A (an official filing). The map places it next to the same vendor's Township contracts and dates. Timing will be shown without any claim of a quid pro quo.
