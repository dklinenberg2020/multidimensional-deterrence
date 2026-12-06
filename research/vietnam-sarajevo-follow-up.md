# Vietnam damage coverage and Sarajevo source audit

**Decision.** Use Vietnam 1964 to study recorded local chronology, with 1969 as a separate comparison. The local sample has too few positive material-loss observations to support a credible two-dimensional response-curve estimate. Keep Sarajevo as an archival candidate. The February 1994 public chronology is useful for source checks and selected episodes. A scale decision depends on obtaining a run of original observer reports.

## Vietnam

The baseline includes adjacent opposite-side starts in the retained VNDBA action table within the same recorded province and calendar day. Both clocks must be unique among the retained records in that province-day. We computed great-circle distance between recorded coordinates. The distance and time cutoffs below are sensitivity checks. They apply after selecting baseline pairs. The procedure does not look for a replacement neighbor when a pair fails a cutoff, and it can omit nearby actions across administrative or midnight boundaries. A pair measures proximity and order here. It carries no causal or tactical linkage.

| Cutoff | 1964 pairs | 1969 pairs | Earlier action with positive human and material loss |
| --- | ---: | ---: | ---: |
| Same province-day | 2,046 | 758 | 60 |
| Within 25 km, same day | 1,260 | 506 | 33 |
| Within 10 km, same day | 502 | 187 | 13 |
| Within 5 km, same day | 259 | 85 | 4 |
| Within 5 km and 60 minutes | 107 | 39 | 2 |
| Within 5 km and 30 minutes | 80 | 27 | 2 |
| Within 1 km and 60 minutes | 62 | 16 | 0 |

The 5 km and 60 minute sample has 146 pairs. Both endpoints have populated numeric fields for the four casualty counts and eight nonweapon material-loss fields in every pair. The earlier action has positive recorded casualties in 91 pairs, material loss in three, and both in two. Only one earlier action has a positive structure loss, and it has no positive recorded casualties. The two earlier actions with both dimensions are in 1964 and both carry the source label Enemy. The positive structure-loss record and both dual-damage records have nonzero coordinate separation.

Forty-three of the 146 pairs have identical recorded coordinates. Matching coordinates could indicate a shared location or a location-coding convention. Removing those pairs leaves 103 and retains the same two dual-damage examples. For six of the 146 pairs, the earlier action's reported completion falls on or after the later start. No pair in that subset has a positive recorded duration ending strictly before the later start. The audit therefore measures **start order**. Material losses are incident totals and may have been realized after the later start. Populated source-coded zeros and reporting omissions remain a measurement issue. [Vietnam action build and source definitions](subdaily/priority-conflicts/analysis-datasets.md#vietnam) · [Pair coverage table](audits/vndba-pair-coverage.csv)

### TIRSA proximity and weapons-loss sensitivity

Of 10,515 TIRSA rows dated 1969, 7,269 have a province, parseable numeric clock, grid and mapped coordinates. Same-province-day matching against the 39 close VNDBA pairs yielded 20 combinations across 14 of 78 endpoints. Among combinations within two hours, the minimum separation was 15.568 km. Zero combinations fall within 10 km and two hours, including the narrower 5 km and 60 minute screen. We included grids flagged as nearest population centers and repeated the screen with referenced hamlets only. Grid precision can exceed incident-location accuracy. The match uses the recorded calendar day and province, so it may miss records that disagree on those fields. The audit yields no verified links or candidates for a manual false-match assessment. [Proximity table](audits/vndba-tirsa-proximity.csv) · [Match diagnostics](audits/vndba-tirsa-proximity-diagnostics.json)

| Earlier action | Paired actions | Positive nonweapon material loss | Positive weapons loss |
| --- | ---: | ---: | ---: |
| 1964 Enemy | 61 | 3 | 22 |
| 1964 Friendly | 46 | 0 | 24 |
| 1969 Enemy | 20 | 0 | 3 |
| 1969 Friendly | 19 | 0 | 4 |

Weapons losses appear more often and measure military equipment. Their relevance as a separate response dimension would require a specifically military-capacity interpretation. The field-level audit includes both endpoints and splits missing, zero, positive, and negative codes by side and year. A source-coded zero may include reporting omissions. [Field counts](audits/vndba-pair-damage-fields.csv)

## Sarajevo

We screened all 224 numbered paragraphs under the 28 February 1994 date headings of the UN Commission of Experts' retrospective chronology. The text screen flagged 40 paragraphs with clock or daypart language. We reviewed those contexts and checked the unnumbered military summaries for additional timing and duplicate accounts. We also checked reports of utility damage and aid access. The screening unit is a chronology paragraph. The 224 paragraphs do not constitute a sample of 200 original reports or 224 distinct actions. [UN chronology](https://phdn.org/archives/www.ess.uwe.ac.uk/comexpert/ANX/VI-10.htm#II.W)

The reviewed table contains 38 source observations, including 10 occurrence clock observations and seven dayparts. One of the seven dayparts describes a joint exchange with no initiator. Multiple source observations refer to the same event. With a strict rule that requires an occurrence clock or daypart, a focal side, and no source dispute or unconfirmed detection, the reviewed table offers **one ARBiH and two VRS examples**. One of the VRS examples is a tank movement. This is a conservative count of source-attributed examples and does not imply independent verification. Three additional radar detections and three clock-bearing observations with unclear occurrence dates are flagged separately. [Reviewed observations](subdaily/sarajevo/february-1994-reviewed-observations.csv)

- On February 10, 23:00 describes reported shell impacts downtown. The 23:30 and 23:40 clocks date reports of firing. They do not independently establish the firing times. [February 10](https://phdn.org/archives/www.ess.uwe.ac.uk/comexpert/ANX/VI-10.htm#II.W.10)
- On February 26, the chronology attributes a 03:30 radar detection to ARBiH positions and a 09:45 detection to VRS positions. UN officers differed over confirmation, and the reports separated the observations geographically. [February 26](https://phdn.org/archives/www.ess.uwe.ac.uk/comexpert/ANX/VI-10.htm#II.W.26)
- An electricity interruption on February 8 and a blocked UNHCR three-truck convoy on February 14 document distinct harm and access dimensions. The onset or obstruction time remains day-level. The February 24 access agreement is evidence of an agreement. It does not date the proposed reopening or utility repairs. [February 8](https://phdn.org/archives/www.ess.uwe.ac.uk/comexpert/ANX/VI-10.htm#II.W.8) · [February 14](https://phdn.org/archives/www.ess.uwe.ac.uk/comexpert/ANX/VI-10.htm#II.W.14) · [February 24](https://phdn.org/archives/www.ess.uwe.ac.uk/comexpert/ANX/VI-10.htm#II.W.24)

We downloaded and preserved four original Markale exhibits and one UNPROFOR exhibit packet. Markale gives an example of conflicting clocks. The forensic exhibit P01973 puts the impact at around 12:20 and the scene examination at 13:25–16:00. Exhibit P2365's cover puts the impact at 12:30 and gives a different casualty count. These are source accounts of one event. In the UNPROFOR packet, an annex dated February 27, **1995** distinguishes a 09:50A occurrence clock from area assessments and records a shooting followed by suspension of tram service. It demonstrates event-level clocks and a mobility outcome in the original report family, a year later than the study window. [Exhibit inventory and source links](subdaily/sarajevo/exhibit-manifest.csv)

The original February 1994 series remains outstanding. Canada's Volume 5 and Volume 6 listing pages were located, but download requests did not return the documents. UN Archives identifies the daily report folder **S-1838-0169-0005** for February 17–April 9, 1994 as scanned and labelled Confidential. The February pilot provides no evidence of a viable path to the project threshold of 2,000 timed actions including 500 from each focal side. The original-report audit of 200 records remains pending access to a recurring series. [Canada Declassified Volume 5](https://declassified.library.utoronto.ca/exhibits/show/unprofor-intelligence-reports/volume-5--1994-01-16-to-1994-0) · [Volume 6](https://declassified.library.utoronto.ca/exhibits/show/unprofor-intelligence-reports/volume-6--1994-02-16-to-1994-0) · [UN Archives finding aid](https://search.archives.un.org/downloads/united-nations-protection-force-unprofor-1992-1995-united-nations-peace-forces-unpf-1995-1996.pdf)

## Reproduction

Run from the repository root in the cloud workspace.

```sh
python scripts/audit_vndba_pair_coverage.py \
  ../deterrence-subdaily-sources/analysis-datasets/vietnam-vndba-actions.csv.gz \
  ../deterrence-follow-up
python scripts/audit_vietnam_damage_linkage.py \
  ../deterrence-subdaily-sources/analysis-datasets/vietnam-vndba-actions.csv.gz \
  ../deterrence-source-files/vietnam/vietwar_tirsa.rds \
  research/audits
python scripts/screen_sarajevo_chronology.py \
  ../deterrence-subdaily-sources/bosnia/un-chronology/VI-10.htm \
  ../deterrence-follow-up/sarajevo-chronology-screen.csv
```

The pair-level output and downloaded exhibit PDFs are in the cloud workspace. The repository holds aggregate Vietnam counts, hand-transcribed Sarajevo observations, and the original exhibit inventory.
