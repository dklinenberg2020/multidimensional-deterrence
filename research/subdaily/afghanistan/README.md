# Afghan War Diary matched-window screen

The [Helmand consecutive-window pilot](helmand-july-pilot.md) adds an all-category inventory, the remaining 176 excerpt dispositions, and selected clocked attack observations.

The July–September 2009 windows in Helmand and Kunar were selected before reading the sampled narratives. The first is a southern province and the second an eastern province. The screen assigns source report coordinates to simplified 2007 administrative boundaries and retains the original report type. A source coordinate may represent a reporting location. The regional assignment is a sampling definition. [War Diary archive](https://archive.org/details/WikileaksWarDiaryCsv) · [geoBoundaries metadata](https://www.geoboundaries.org/api/current/gbOpen/AFG/ADM1/)

| Province | Opposing-labeled reports | Coalition-labeled reports | Opposing / coalition narrow attack-category reports | Sampled reports |
| --- | ---: | ---: | ---: | ---: |
| Helmand | 1,402 | 540 | 1,295 / 60 | 100 |
| Kunar | 717 | 61 | 648 / 10 | 100 |

The reproducible sample has 50 reports per source label in each province. The intended allocation was 25 narrow attack reports and 25 other reports per label. Kunar has ten coalition-labeled narrow attack reports. The sample includes all ten and draws 40 from the remaining coalition reports there. Any rate estimate must account for these unequal sampling fractions. The coverage audit counts distinct calendar days with reports, including 44 with coalition-labeled reports in Kunar. It does not identify the observer's areas or periods of nonresponse. [Sample CSV](matched-window-sample.csv) · [Stratum counts and checksums](matched-window-audit.json)

All 200 sampled rows had a structured clock outside midnight, and 181 narratives had at least one clock-like string. A pass across all 200 tagged 14 reports with at least one action-clock cue, 134 with a reporting or status cue, and 131 with an unresolved cue. These counts overlap. The parser looks for action verbs near a line-leading clock. It also recognizes report, assessment, and closure language. It misses genuine occurrence clocks in other formats and can misread shorthand. These are screening counts. [Clock screen and review status](matched-window-clock-screen.csv)

The context review now covers 24 reports. The first 16 follow the preselected draw order, and eight further examples were chosen to examine clock and outcome contrasts. In one Kunar report, a timed impact precedes separately timed coalition fire-mission entries. The report gives an initial absence of injuries and describes a fuel fire and exposed vehicles, but it leaves the final quantities lost unresolved. A Helmand report gives an unclocked initial exchange and a subsequent, separately clocked show of force. The automated screen misses the latter clock because it uses a period between the hour and minute. Other manual reviews distinguish warning fire, stops, and detention from receipt, update, or closure. [Context checks](matched-window-context-check.csv)

**Decision.** Keep Afghanistan in validation. The 2,720 source reports across both provinces have yet to establish 2,000 distinct qualifying actions in a common region or 500 on each side. An excerpt triage covers the other 176 sampled reports. Full occurrence and outcome coding remains outstanding for those excerpts. Duplicate reconciliation and an independent assessment of harm or observation coverage are also needed before estimating yield.

### UNAMA source check

We retrieved the 43-page UNAMA annual report for 2009 from the Security Council Report mirror after the official PDF endpoint returned HTTP 403. UNAMA describes a January 2009 case database and cross-checking through multiple sources. The published report aggregates much of the data by month, region or broad actor group. It includes selected narratives and describes investigation limits. [Official PDF, page 6](https://unama.unmissions.org/sites/default/files/protection_of_civilian_2009_report_english_1.pdf#page=6) · [Downloaded copy and provenance](unama-2009-source.csv)

One likely overlap falls within the Helmand window and outside the 200-report sample. UNAMA gives a September 9 attack near Camp Bastion and reports civilian casualty totals across this attack and a second one in Kabul. War Diary source row 65978 describes a corresponding September 9 event near Camp Bastion. Its source type is Explosive Hazard, outside the two report-type strata used to build the matched-window sample. This suggests a separate check of omitted report types would matter for constructing a full incident inventory. UNAMA supplies a date and location here. The public report does not independently establish an occurrence clock or event-specific casualty count. [UNAMA report, page 17 of the PDF](https://unama.unmissions.org/sites/default/files/protection_of_civilian_2009_report_english_1.pdf#page=17)

## Reproduce

```sh
python scripts/sample_afghan_matched_windows.py \
  /path/to/afg-war-diary.csv \
  /path/to/AFG-ADM1-simplified.geojson \
  research/subdaily/afghanistan
```

The boundary file is the [pinned simplified geoJSON](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/AFG/ADM1/geoBoundaries-AFG-ADM1_simplified.geojson).

```sh
python scripts/audit_afghan_narrative_clocks.py \
  /path/to/afg-war-diary.csv \
  research/subdaily/afghanistan/matched-window-sample.csv \
  research/subdaily/afghanistan/matched-window-context-check.csv \
  research/subdaily/afghanistan/matched-window-clock-screen.csv
```
