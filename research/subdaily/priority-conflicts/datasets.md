# Data and measurement for the Vietnam, Colombia and Sri Lanka pilots

This page describes the original pilots. The [analysis builds](analysis-datasets.md) extend their coverage and provide updated counts.

We assembled one research table per conflict from archival releases and source-cited case transcriptions. Vietnam's table preserves the incident-level military release and its linked measurements. The Colombian and Sri Lankan tables use the source observation as their unit. An observation can be an account of an action, an outcome, or a report about an event. Accounts of the same historical event can appear more than once, and timing disagreements remain visible. We preserve the reported role of the clock and retain unresolved attribution. We use neither proximity in time nor the order in which records are printed to infer a response.

| Dataset | Unit | Rows | Current use |
| --- | --- | ---: | --- |
| Vietnam VNDBA, 1969 | Distinct master incident record | 2,477 | Two-sided ordering and damage pilot. The source action counter is one on 2,443 linked rows, including 1,513 Enemy and 930 Friendly. |
| Colombia reviewed observations | Source observation | 88 | Selected within-day histories, cross-source hand checks and documented lower-frequency observations. |
| Sri Lanka reviewed observations | Source observation | 13 | Human and physical harm examples and reconstruction of selected naval episodes. |

## Vietnam

The data come from the combined VietnamWarData ground-combat release and the detailed Vietnam Data Base (VNDBA) component. We retain 1969 records from province-days with distinct recorded clocks for both initiating sides and exclude time ties at the source–province–day level. Of 2,477 retained master records, **2,475** join uniquely to the component on its source serial and start date. All matched records agree on reported start minute and side. The file preserves the source labels `Friendly` and `Enemy`, start and completion fields, the same-day action counter, casualty counts, and material-loss fields. The two unresolved component joins remain flagged and leave component fields blank.

Clock bunching, recording gaps and the prevalence of equal start and completion minutes limit interpretation of duration. The clock match validates the processing link between two related releases. It does not independently confirm the time of the historical event. **15** records report positive structure loss; **36** report positive structure, vehicle, food or fuel loss. The volume and side counts support proceeding with a timing pilot. The data still need validation for estimating sustained multidimensional response curves and assessing periods of inactivity. [Vietnam timing and damage audit](../../vietnam-ordering-review.md) · [1969 linkage audit](../../audits/vndba-1969-pilot-audit.json) · [Comparison of start and completion clocks](acquisition-progress.md#checks-for-the-next-extraction-pass)

## Colombia

The reviewed table combines CINEP online and printed case accounts, tripartite MM&V public reports, Defensoría reports, and official or commission reconstructions from Bojayá and Mitú. It contains **88 source observations**. **59** give occurrence clocks or intervals, **10** give a reported daypart or a qualitative part of the day, and **two** supply an upper bound or end clock. The remaining observations document relative order, day-level information or communications. Eight records explicitly point to a second observation for comparison. Those links preserve the different reported clocks for the Bojayá church explosion. They are not a comprehensive event deduplication.

The underlying **94,450 CNMH cases** offer date-level coverage and multiple damage measures. The CINEP 2002–03 collection provides **6,824 exported case rows**, including **2,416** with timing language to check. The text screen can pick up report times and clocks for a different action than the one named in the heading. Those bulk files are available separately for auditing, linkage and further transcription. The 88-row file does not add the bulk records to its timed sample. [CNMH holdings](../../conflict-data-review.md#colombia) · [CINEP acquisition and two-sided coverage](acquisition-progress.md#colombia)

## Sri Lanka

The reviewed file comprises **10 observations** from two public Sri Lanka Monitoring Mission investigations and **three observations** from University Teachers for Human Rights (Jaffna) reports. Nine rows have an occurrence clock or interval. Two are message receipts, one is a communication, and one gives only relative order. The naval reports preserve whose account supplied each clock and where attribution of an explosion or sinking is unknown. The independent bulletins add clocked allegations of fatal attacks. The source reports are selected cases, so the file cannot characterize continuous opposing-side coverage. The underlying Incident Management System and earlier district registers remain outstanding. [SLMM and UTHR acquisitions](acquisition-progress.md#sri-lanka) · [SLMM final report](https://tamilgenocide.s3.us-east-2.amazonaws.com/wp-content/uploads/2022/07/30040447/slmm_final_report.pdf)

## Reading the files

The Vietnam CSV is a byte-for-byte copy of the linked 1969 pilot. For Colombia and Sri Lanka, `date_as_reported` and `date_basis` describe the source's date. `clock_start` and `clock_end` preserve the role of clocks or bounds, without converting the source time zone. `daypart_as_reported` retains qualitative language, including night and dawn. A qualitative description does not by itself establish that the observation lies within AM or PM. `time_role` groups the source timing labels for filtering. `order_within_case` reflects explicitly recorded order. `comparison_observation_id` points to possible or known corroboration within the table. `source_url` and `source_locator` provide provenance, including page and row where available. Blank means unknown or unrecorded. A source-reported zero is preserved.

## Reproduction

Run from the repository root after generating the VNDBA 1969 pilot as specified in the [acquisition notes](acquisition-progress.md#reproduce-the-acquisitions-and-join). The build writes the three CSVs and a JSON manifest to the cloud workspace.

```sh
python scripts/build_priority_datasets.py \
  ../deterrence-subdaily-sources/vietnam/clock-review/vndba-1969-action-pilot.csv \
  ../deterrence-subdaily-sources/priority-datasets
```

The three files support a data and methods write-up and documented pilot analysis now. Only Vietnam currently clears the preliminary 2,000-row and per-side volume screen. None of the three is a validated continuous, multidimensional response-curve panel. [Decision rules](README.md#when-to-keep-going-or-switch)
