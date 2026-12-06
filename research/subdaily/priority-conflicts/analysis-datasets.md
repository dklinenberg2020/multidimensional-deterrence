# Analysis datasets for Vietnam, Colombia and Sri Lanka

| File | Rows | Analysis supported |
| --- | ---: | --- |
| `vietnam-vndba-actions.csv.gz` | 82,635 action records | Within-day chronology for both sides in 1964 and 1969, with recorded casualties and material losses |
| `colombia-cnmh-dated-military-cases.csv.gz` | 37,699 military cases | Daily frequency and geography of cases by reported initiative category |
| `colombia-reviewed-observations.csv` | 138 source observations | Selected within-day histories, including 104 with occurrence clocks or intervals and 15 with reported parts of day |
| [`sri-lanka-ucdp-dated-fatal-events.csv.gz`](../../../data/sri-lanka-ucdp-dated-fatal-events.csv.gz) | 4,159 fatal events | Daily frequency, geography and fatality outcomes by dyad and violence type |
| `sri-lanka-reviewed-observations.csv` | 26 source observations | Selected within-day histories, including 22 with occurrence clocks or intervals |

The analysis files are in `/workspace/deterrence-subdaily-sources/analysis-datasets` on the cloud workspace. That workspace is not durable and was unavailable on December 6, 2026. Rebuild the files with the steps below, then follow [next-steps/01-preserve-workspace.md](../../next-steps/01-preserve-workspace.md). The repository contains the Sri Lanka daily extract, the new hand-coded observations, the builders and the [audit](../../audits/priority-analysis-datasets.json). Consult the [pilot write-up](datasets.md) for earlier snapshots and the original field conventions for the narrative tables.

## Vietnam

The [incident-based attack catalog](../../vietnam-incident-attacks.md) combines eligible ground reports with separately timed allied naval firing missions. The earlier [strict attack extract](../../vietnam-attack-dataset.md) follows the narrower source attack category.

The build uses the VietnamWarData 1.0.0 ground-combat master and detailed VNDBA component. It retains records in South Vietnam with a source-coded initiating side, a locatable province and coordinates, a usable whole-minute start, and an unambiguous serial–date join. The component must match the master's start and side and record one action in its native same-day count. Serial–date matches validate linkage between two parts of the release. Historical corroboration requires another source. The sample excludes encoded midnight, whose interpretation needs independent verification. [VietnamWarData release](https://github.com/gl-smith/VietnamWarData/releases/tag/v1.0.0) · [NARA publication guide](https://www.archives.gov/research/military/vietnam-war/electronic-data-files)

| Year | Enemy | Friendly | Adjacent opposite-side starts on the same province-day, both at unique reported clocks |
| --- | ---: | ---: | ---: |
| 1963 | 5,327 | 0 | 0 |
| 1964 | 15,538 | 3,853 | 2,046 |
| 1965 | 16 | 6,013 | 4 |
| 1966 | 12 | 11,619 | 9 |
| 1967 | 15 | 16,015 | 5 |
| 1968 | 7 | 724 | 2 |
| 1969 | 21,553 | 1,943 | 758 |

In 1964 and 1969 nearly all retained records are in provinces that recorded starts on both sides in the same year. The extraction keeps one-sided and tied province-days. Selecting only days that exhibit both sides would condition the sample on the outcome a response model seeks to explain. The adjacent-pair count uses consecutive retained records within the same province-day and requires distinct, untied clocks at both endpoints. The count measures available chronology. Province-level proximity and temporal precedence alone do not establish a response.

`master_event_id` identifies the release record, and `record_id` plus `date` identify the source serial and date. Keep `reported_start` at its original minute resolution. The seconds printed in the CSV are always zero. `same_province_start_clock_rows` records unresolved ties among retained rows. Thirty minutes on a clock face and thirty minutes of verified exposure are different measurements when the source rounds times. Use the completion fields and `duration_status` together. In 75,348 records the two reported clocks coincide. The file provides a positive duration only when the completion fields imply one. It carries original casualty and loss fields, including structures, vehicles, food, fuel and weapons. There are 2,122 positive structure-loss reports and 3,096 positive nonweapon-loss reports in the full file. Preserve blank and reported-zero values distinctly. Days with zero recorded incidents have unknown observation coverage.

## Colombia

The CNMH daily extract includes dated cases from `casos-acciones-belicas.xlsx` with a municipality-level DANE code. `initiative_reported` keeps the workbook's Spanish `Iniciativa` labels, and `initiative_side` maps the two focal categories. The full extract includes 12,717 state cases, 11,992 organized-armed-group cases and 12,990 with no assignment to those two categories. The organized-armed-group label may combine organizations. The initiative label applies to the case, and a case can cover several people or actions. The file retains the stable source case ID, modality, reported victim count and related-case field. Counts are cases, with no inferred action clocks or new cross-workbook matches. [CNMH source and workbooks](https://micrositios.centrodememoriahistorica.gov.co/observatorio/portal-de-datos/base-de-datos/) · [Tidy fields](../../tidy-data.md)

The 2004 and 2005 CINEP SIVeL acquisitions add 4,726 saved case payloads, including 1,711 with language worth checking for occurrence timing. Across 2002–05 the inventories have 11,550 payloads and 4,127 timing-language candidates. The new [hand transcription](colombia-cinep-shared-case-actions.csv) comes from 82 reviewed 2002–03 cases selected for time language and both FARC and state actors in the case listings. We entered 50 observations from 47 cases and excluded three exact export-payload overlaps with the existing hand-coded sample. The expansion includes 42 nonstate observations, six joint clashes with initiation unresolved, and two state actions. Of the 50, 45 have a clock or interval and five have a reported part of day. Many clocks date an episode rather than separately dating each harm or the action of each side. The targeted review does not estimate yield for all CINEP cases.

The Páez record provides a FARC-EP attack at 09:30 and an Air Force bombing that afternoon. The Uribe case places an Army entry and alleged looting at about 10:00 after a 07:00 joint clash. In Venadillo and neighboring Santa Isabel the source places a blockade around 17:00 and a clash around 18:00, without identifying who initiated the clash. These are source-reported sequences. Similarities in date, place or case outcome are insufficient to merge the CINEP and CNMH tables. [SIVeL public case interface](https://base.nocheyniebla.org/casos)

## Sri Lanka

The daily extract filters UCDP GED 26.1 to Sri Lanka and requires the source code for an exact calendar day and identical start and end dates. It preserves 4,159 of 4,581 country records. Of these, 3,669 are state-based events in the Sri Lankan government–LTTE dyad. UCDP party positions define the dyad. In state-based fighting they do not identify the initiator. The fatalities include low, best and high estimates and recorded civilian deaths. `where_prec` describes location resolution. The period represented in the extract is January 1989 through April 2019. The release covers fatal organized violence and cannot measure nonfatal activity, mobility restriction or within-day order. [UCDP downloads and CC BY 4.0 terms](https://ucdp.uu.se/downloads/#ged_global) · [Codebook](https://ucdp.uu.se/downloads/ged/ged261.pdf)

Cite Davies, Shawn, Therése Pettersson and Magnus Öberg (2026), “Organized Violence 1989–2025, and Violent Political Protests,” *Journal of Peace Research*, and Sundberg, Ralph and Erik Melander (2013), “Introducing the UCDP Georeferenced Event Dataset,” *Journal of Peace Research* 50(4). The repository file is a filtered extract with adjacent date fields reduced to a calendar date and a subset of source columns. UCDP is part of and funded by DEMSCORE, Swedish Research Council grant 2021-00162. [Davies et al.](https://doi.org/10.1093/jopres/xjag046) · [Sundberg and Melander](https://doi.org/10.1177/0022343313484347)

Thirteen transcriptions from UTHR bulletins add independent source reports of LTTE, Karuna Group and Army actions, plus unknown and disputed attribution. This takes the clocked source-observation count to 22. These selected reports and UCDP are separate releases with no new cross-source event match. The SLMM incident register and earlier district office logs remain outstanding. [UTHR transcriptions](sri-lanka-uthr-reviewed.csv) · [SLMM archive route](README.md#sri-lanka)

## Rebuild in the cloud workspace

Run from the repository root. Generate the CNMH tidy input from the original workbooks using the [repository instructions](../../../README.md#tidy-vietnam-and-colombia-tables). The earlier linked 1969 Vietnam pilot is only a legacy input for the consolidated source-observation build.

```sh
sources=../deterrence-subdaily-sources
out="$sources/analysis-datasets"
python scripts/build_vndba_actions.py ../deterrence-source-files/vietnam "$out/vietnam-vndba-actions.csv.gz"
python scripts/build_daily_conflict_extracts.py \
  ../deterrence-tidy/colombia-tidy-incidents.csv.gz "$sources/sri-lanka/ucdp/ged261-csv.zip" "$out"
python scripts/build_priority_datasets.py "$sources/vietnam/clock-review/vndba-1969-action-pilot.csv" "$out"
```

The SIVeL public snapshots and acquisition manifests are in `$sources/colombia/sivel`. The filenames referenced in the audit use monthly filters. To refresh a year run `python scripts/acquire_cinep_sivel.py "$sources/colombia/sivel" 2004 1 2 3 4 5 6 7 8 9 10 11 12`. A live query can change its source pagination, so the saved export SHA-256 and manifests identify the curation snapshot. [Build audit and input hashes](../../audits/priority-analysis-datasets.json)
