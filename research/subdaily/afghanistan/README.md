# Afghan War Diary matched-window screen

The July–September 2009 windows in Helmand and Kunar were selected before reading the sampled narratives. The first is a southern province and the second an eastern province. The screen assigns source report coordinates to simplified 2007 administrative boundaries and retains the original report type. A source coordinate may represent a reporting location. The regional assignment is a sampling definition. [War Diary archive](https://archive.org/details/WikileaksWarDiaryCsv) · [geoBoundaries metadata](https://www.geoboundaries.org/api/current/gbOpen/AFG/ADM1/)

| Province | Opposing-labeled reports | Coalition-labeled reports | Opposing / coalition narrow attack-category reports | Sampled reports |
| --- | ---: | ---: | ---: | ---: |
| Helmand | 1,402 | 540 | 1,295 / 60 | 100 |
| Kunar | 717 | 61 | 648 / 10 | 100 |

The reproducible sample has 50 reports per source label in each province. The intended allocation was 25 narrow attack reports and 25 other reports per label. Kunar has ten coalition-labeled narrow attack reports. The sample includes all ten and draws 40 from the remaining coalition reports there. Any rate estimate must account for these unequal sampling fractions. The coverage audit counts distinct calendar days with reports, including 44 with coalition-labeled reports in Kunar. It does not identify the observer's areas or periods of nonresponse. [Sample CSV](matched-window-sample.csv) · [Stratum counts and checksums](matched-window-audit.json)

All 200 sampled rows had a structured clock outside midnight. The parser found at least one clock-like string in 181 narratives. Sixteen reports, the first two draws in each stratum, were reviewed in context. They include a structured clock matching an observed occurrence, a structured clock following an explicitly dated action, and reports that give only later receipt, update or closure clocks. Several records document actions by a side different from their primary report label. A traffic stoppage, damage update or casualty claim needs its own time basis. No narratives are reproduced in the outputs. [Context check](matched-window-context-check.csv)

**Decision.** Keep Afghanistan in validation. The 2,720 records across both provinces are source reports. They do not establish the 2,000-action threshold in a common region or 500 independently timed actions per side. The remaining 184 sample narratives require full action-level review, duplicate reconciliation and an independent assessment of harm or observation coverage before a yield estimate.

## Reproduce

```sh
python scripts/sample_afghan_matched_windows.py \
  /path/to/afg-war-diary.csv \
  /path/to/AFG-ADM1-simplified.geojson \
  research/subdaily/afghanistan
```

The boundary file is the [pinned simplified geoJSON](https://www.geoboundaries.org/data/snapshots/1c423398df24ddf6e730b116567d2181c9782778d0459c3f3b76ca2f9f12b6bc/gbOpen/AFG/ADM1/geoBoundaries-AFG-ADM1_simplified.geojson).
