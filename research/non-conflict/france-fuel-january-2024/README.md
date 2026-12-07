# French retail fuel pilot, January 2024

**The records support a study of local price adjustment.** The pilot identifies 2,173 provisional station turns across 113 local pairs, including 1,409 turns in which both diesel and E10 prices changed. Station ownership, common wholesale shocks, and reporting coverage still need to be established for a strategic response-curve estimate.

## What the month contains

We downloaded the French government's 2023 and 2024 annual archives. December 2023 provides starting prices, and the analysis uses January 1–31, 2024. The government's Open Licence applies to the historical files. [Government archive and terms](https://www.prix-carburants.gouv.fr/rubrique/opendata/) · [2023 ZIP](https://donnees.roulez-eco.fr/opendata/annee/2023) · [2024 ZIP](https://donnees.roulez-eco.fr/opendata/annee/2024)

| Unit | Count |
| --- | ---: |
| January source price rows | 384,605 |
| Stations with usable January price postings | 8,988 |
| Verified changes relative to the previous reported price for that grade | 185,533 |
| Unchanged price posts | 197,572 |
| Station-and-time batches with at least one grade changing | 105,512 |
| Batches changing multiple grades | 52,414 |
| Geographically selected pairs | 113 |
| Selected-pair grade-level changes, all grades | 7,818 |
| Selected-pair station batches, all grades | 3,947 |
| Selected-pair stockout intervals, all grades | 526 |
| Provisional diesel/E10 station turns | 2,173 |

The script groups identical station–grade–timestamp records and treats conflicts in same-timestamp values as unresolved. There are 384,599 distinct usable posting slots, including six conflicting slots and 1,488 first or unanchored postings. A different price after an unresolved slot needs a new anchor. All positive source price values are retained. Large changes warrant a sensitivity check before estimating price effects. All national counts refer to the archive as acquired, with pair selection restricted to coordinates within the approximate metropolitan bounds. [Audit and checksums](audit.json)

## Local pairs and turns

Pairs are mutual nearest neighbours among January stations with usable locations and posts. They sit 0.3–3 km apart in straight-line distance. A third observed station must be at least 1 km farther from each endpoint than its partner. Each endpoint has at least ten distinct posted days in both diesel and E10. This makes the study sample more likely to have repeat observations. It also selects on reporting activity and omits stations with incomplete metadata.

A station batch groups all changes at that station's exact reported clock. A provisional turn joins consecutive batches from the same station in the local diesel/E10 sequence, with a 24-hour inter-batch cap and any opposite-station batch ending the run. Simultaneous pair clocks break a turn and stay in the source tables. The 24-hour cap is a data-construction convention. It provides no evidence of a period with no response. Changes use euro per litre. Clock values retain the archive’s local-date format and are rendered to seconds without adding a timezone. For a focal grade, a zero net price change can reflect either no posted change or offsetting price changes, so use the grade-specific change counts to distinguish those outcomes. The 2,173 turns are pooled across 113 geographically distinct pairs. Station A and B are ID-based positions, with 1,104 and 1,069 turns respectively. They do not represent two firms observed across all markets.

## Timing check

For each diesel/E10 station batch with a complete 24-hour follow-up inside January, we looked for the first focal-grade change batch posted later by its partner. The screen excludes same-clock pairs from the ordering denominator, leaving 2,826 of 3,294 trigger batches. Of the 2,826, **403 (14.3%)** have a neighbouring batch within two hours. Among these 403 follow-ups, 182 followed a trigger that changed only one focal grade and included a change in the other focal grade at the neighbour. Among 364 untied diesel cuts that left E10 unchanged, 63 had a neighbouring batch within two hours and 23 had a neighbouring E10 cut at that first batch. These are chronological co-movements. The first neighbouring batch can be separated from the trigger by a later change at the originating station.

For a calendar comparison, 1,900 triggers and their one-week-forward reference times have full follow-up within the month and no same-clock partner updates. The week shift keeps the local weekday and time fixed. It does not control for shared costs or changing market conditions.

| Window | After observed trigger | Same weekday and time one week later |
| --- | ---: | ---: |
| 30 minutes | 147 / 1,900 (7.7%) | 80 / 1,900 (4.2%) |
| Two hours | 277 / 1,900 (14.6%) | 219 / 1,900 (11.5%) |
| Six hours | 406 / 1,900 (21.4%) | 338 / 1,900 (17.8%) |
| 24 hours | 975 / 1,900 (51.3%) | 997 / 1,900 (52.5%) |

A **December 2026** station-name reference is a sensitivity check. It matches by official station ID and corroborates the coordinates within 250 m. Eighteen pairs have the same normalized label, 52 have different labels and 43 are unresolved. At two hours the same-label group gives **45/118** after the trigger and **23/118** under the calendar comparison. The different-label group gives **111/993** and **91/993**, respectively. The excess is larger among the same-labelled pairs, which makes simultaneous or coordinated pricing within a business an important alternative explanation. The reference gives normalized display names from a later date. It does not establish corporate control or pricing autonomy in January 2024. The joined names are kept out of the pilot CSVs. [Station names and brands from Chiffrex, based on OpenStreetMap © OpenStreetMap contributors](https://www.data.gouv.fr/datasets/referentiel-des-noms-et-enseignes-de-stations-service-enrichi-par-openstreetmap) · [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/)

## Files

| File | Unit |
| --- | --- |
| [station-pairs.csv](station-pairs.csv) | One geographically selected pair, with distance, postcodes, and the count of reported days by grade and endpoint. |
| [pilot-price-changes.csv](pilot-price-changes.csv) | One grade-level posted price change, with previous posted price and its clock. |
| [pilot-station-batches.csv](pilot-station-batches.csv) | One station and exact clock with any grade changing, with diesel and E10 price changes and an all-grade count. |
| [pilot-stockouts.csv](pilot-stockouts.csv) | One reported grade-specific stockout interval overlapping January. Blank end means the source did not provide an endpoint. |
| [pilot-station-turns.csv](pilot-station-turns.csv) | One provisional diesel/E10 turn. Counts indicate how often each grade changed. Net changes retain their sign. |
| [pilot-station-turn-links.csv](pilot-station-turn-links.csv) | One retained focal-grade station batch linked to its provisional turn. |
| [pilot-neighbour-sequences.csv](pilot-neighbour-sequences.csv) | One focal-grade trigger batch, with a tie flag, first later neighbouring batch and calendar comparison fields. Neighbour deltas are populated only for the first later batch within 24 hours and for the respective changed grades. |
| [audit.json](audit.json) | Counts, threshold checks, and SHA-256 sums for the input archives and optional station-name reference. |

The government file records posted prices and stockout declarations. Sales, margins, customer diversion, and whether a rival saw a change remain unobserved. Even a station that posts throughout the month may have an unobserved period or a missed update. Estimate a strategic response only after verifying contemporaneous control, modelling common shocks and opening or observation windows, and deciding whether the outcomes of interest are price vectors or independently measured market effects.

## Reproduce

The pinned archives and 2026 reference are stored in the cloud workspace under `deterrence-follow-up/non-conflict/france-fuel`. The script uses the standard Python library.

```sh
python scripts/pilot_france_fuel.py \
  /path/to/france-fuel-2023.zip \
  /path/to/france-fuel-2024.zip \
  /path/to/output \
  --brand-reference /path/to/france-stations-osm-2026-12-06.csv
```
