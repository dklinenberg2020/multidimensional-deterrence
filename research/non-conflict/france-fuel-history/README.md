# French retail fuel, full historical archive

This release covers all 20 annual files available from the French government's fuel price service, from January 1, 2007 through **December 6, 2026 at 23:59** as reported. The 2026 file is a partial-year snapshot. The government lists the data under its Open Licence. The raw ZIPs are preserved with their download URLs and SHA-256 checksums. [Government download page](https://www.prix-carburants.gouv.fr/rubrique/opendata/) · [Annual archive inventory](annual-coverage.json)

| Unit | Count |
| --- | ---: |
| Original price records | 64,836,657 |
| Station IDs across the annual metadata | 19,522 |
| Distinct normalized station–grade–clock slots | 64,759,509 |
| Grade-level changes against the previous unambiguous posting | 37,179,677 |
| Station-and-time batches with at least one grade changing | 23,254,535 |
| Batches changing multiple grades | 9,273,289 |
| Raw stockout and closure records | 1,307,967 |

## Contents

| Path in the archive | Description |
| --- | --- |
| `raw/` | All 20 original government ZIPs. |
| `source-tables/postings-YYYY.parquet` | Every original price record. Raw clock, value and grade text are preserved. The source archive year, station record ordinal and child ordinal locate the original XML element. |
| `source-tables/stations-YYYY.parquet` | Annual station metadata, coordinates in original units, address, postcode and municipality. Annual metadata do not establish daily opening hours or pricing control. |
| `source-tables/availability-YYYY.parquet` | Original stockout and closure fields, including blanks or incomplete intervals. |
| `source-tables/metadata-YYYY.parquet` | Other station children, including hours and services, in XML with an ordinal. |
| `normalized/price-ledger-YYYY.parquet` | One station, grade and occurrence-clock slot. Includes original row count, price, previous reported clock and price, gap in seconds and status. Filtering `posting_status='changed'` gives the grade-level change table. |
| `normalized/station-price-batches-YYYY.parquet` | One station at one timestamp with a posted price change. Separate delta fields for all six grades, in euros per litre. Blank means the respective grade had no eligible price change in that batch. |
| `normalized/availability.parquet` | All raw stockout and closure rows with parsed bounds and an interval-quality flag. A blank end does not establish that an interval is still in effect. Similar declarations across archives can overlap. |
| `local-pairs/*.csv.gz` | Yearly geographic-pair records, provisional station turns, turn-to-batch crosswalks and ordered neighbour sequences. Key each pair and turn by `month` plus its ID. |
| `audit.json`, `local-pairs/audit.json` | Per-year and per-month counts, including incomplete and unmatched records. |
| `files.csv` | Paths, byte counts and SHA-256 sums for the package data and audits. |

## Normalization and action construction

The price field is recorded mainly as integer thousandths of a euro through 2021 and as decimal euros from 2022. The build keeps the input and recognizes both forms using their magnitude and integer pattern. Values outside the supported scales remain in the source table with an unresolved flag. The numeric identifiers map to Gazole (1), SP95 (2), E85 (3), GPLc (4), E10 (5), and SP98 (6). Parsed clocks retain fractional seconds where provided and are kept as reported local wall time. The build leaves timezone and daylight-saving ambiguities unresolved.

The price ledger resolves identical postings to one slot. Conflicting prices leave that slot and the following comparison without an unambiguous baseline. The ledger contains 27,505,935 unchanged slots, 67,203 first or unanchored slots, 6,489 conflicting slots, and 205 slots with unresolved prices. A further 53,754 source rows lack a usable clock or station/grade key and remain in the source tables. The previous posting is carried across year boundaries when available. Long gaps are retained so they can be filtered explicitly. The national January 2024 ledger yields 186,749 changes. It can refer farther back than the pilot's December-only starting window and uses the full archive's price validation. [January pilot](../france-fuel-january-2024/README.md)

Station batches measure recorded repricing at the premises. Multiple locations may share a pricing decision-maker. The archive gives prices and availability declarations. It does not measure transaction quantities, profits, customer diversion, or rival visibility.

## Nearby-station results

The geographic comparison repeats the pilot rule by month. It selects mutual nearest neighbours among stations with valid coordinates and monthly postings. The pair must be 0.3–3 km apart, with a third station at least 1 km farther from each endpoint than its partner. We require posts on at least ten dates in both diesel and E10 at each endpoint. Ties break station turns. A 24-hour cap separates runs for grouping and remains distinct from the neighbourhood follow-up windows. Historical ownership has yet to be recovered.

The archive yields **884 distinct pairs**, **15,763 pair-months** and **358,264 provisional diesel/E10 turns** in 212 months. Months without eligible pairs, including the incomplete December 2026 snapshot, remain in the audit. The two-hour screen finds a later neighbour change for 60,961 of 490,760 untied triggers with full follow-up inside their month. Among 375,431 triggers that also support the same-weekday, same-time reference one week later, **12.60%** have a two-hour follow-up versus **10.15%** at the shifted reference time. This comparison is descriptive. Common wholesale costs, coordinated chain moves and varying observation coverage can all generate that difference.

## Reproduce

The build takes the source ZIPs named `france-fuel-YYYY.zip`. Check the published URLs and hashes in the inventory, especially the rolling current-year endpoint. Install DuckDB 1.4.4 and lxml in your environment.

```sh
python scripts/build_france_fuel_history.py /path/to/raw /path/to/full
python scripts/screen_france_fuel_history.py /path/to/full /path/to/full/local-pairs
```

For example, query a year of normalized postings in DuckDB.

```sql
SELECT station_id, fuel_id, local_clock, change_eur_per_litre
FROM read_parquet('normalized/price-ledger-2024.parquet')
WHERE posting_status = 'changed'
  AND local_clock >= TIMESTAMP '2024-01-01'
  AND local_clock < TIMESTAMP '2024-02-01';
```
