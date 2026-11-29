# Vietnam attack incidents under the Berman et al. unit of observation

For data preparation and analysis with all rows retained, use the [complete tidy files](vietnam-full-tidy.md). This page documents the earlier filtered research extract.

This file treats a discrete reported violent incident as an attack. It follows the distinction in Berman, Khadka, Klinenberg and Klor between a recorded attack, which can include a barrage or multiple munitions, and an action, which groups attacks by the same side before an opponent attack. The Vietnam file stops at incident-level reporting. It adapts the unit to two source systems with different reporting rules and is not an exact reconstruction of the Gaza data. [Berman et al., Sections 3–5 and Table 3](https://eklor.huji.ac.il/publications/deterrence-through-response-curves-empirical-analysis-gaza-israel-conflict)

## Source and inclusion rules

**VNDBA ground reports.** Start with 82,635 uniquely linked timed incident records. Require the source's count of one and a specific source incident type that describes a violent act. In addition to the four nonaggregate types in the strict `Attacks` extract, this includes harassment explicitly described as fire, `Fired On`, `Bombed`, `Detonated Explosives`, `Threw Grenade At`, `Murdered`, and explosive sabotage. Generic harassment, mine or booby-trap records without a clear detonation time, aggregate rows, and broad operations remain outside the file. In particular, a friendly operation clock and an enemy casualty count do not identify the time or initiating side of a firing incident. Keep the VNDBA attack clock as reported because its time zone has not been established for this comparison. [VNDBA guide](https://gl-smith.github.io/VietnamWarData/guides/vndba-guide.pdf) · [Linked VNDBA build](subdaily/priority-conflicts/analysis-datasets.md#vietnam)

**CONGA allied naval gunfire.** Use the cleaned release of the U.S. Navy's OPREP-5 reports, restricted to the South Vietnam operation code and 1966–69, the overlapping years in the VNDBA file. The original field guide defines the start as when firing began, in Zulu time. Group rows by the full documented control key of mission date, firing start and end day and clock, firing ship unit identifier and OPREP series number. The release repeats a key for ordnance and loss detail rows. This procedure yields one row per qualifying reported firing mission, retaining the ordnance types and quantities inside that row. A mission can contain several rounds or fire bursts. The source does not support separating bursts within a control key.

The screen requires an interpretable start day and clock and a nonnegative recorded start-to-end interval of at most **60 minutes**. It excludes the boundary and patterned start clocks 00:00, 00:01, and 16:01 UTC as a conservative screen, without asserting that they are erroneous. The mission must have a non-conflicting target type and a usable target province or coordinates. Province-only records tagged Unknown or DMZ are excluded. Records with coordinates outside the broad 8.2–17.2° N, 104–110° E screen are also excluded. These are screening bounds, not a historical boundary polygon. A qualifying mission must report a positive expended quantity of at least one explicitly destructive ordnance code used here, `HE`, `HEPD`, `HECVT`, `AP`, `RAP`, or `ICM`. Missions with only illumination, ambiguous weapons codes, or conflicting records for an ordnance subset stay out. Other ordnance reported alongside qualifying ordnance remains in the detail field. The interval limit is an analytical choice to avoid treating prolonged operations as individual attacks. An identical start and end does not establish the mission's true duration.

The naval file adds firing by an allied service rather than assigning attack status to the broad VNDBA operations. Naval observations need not be retaliation, and the file excludes allied aerial and land attacks without a separately timed source. [National Archives CONGA series](https://catalog.archives.gov/id/572874) · [Technical guide, control fields](https://gl-smith.github.io/VietnamWarData/guides/conga-guide.pdf) · [Parsed CONGA release](https://github.com/gl-smith/VietnamWarData/releases/download/v1.0.0/vietwar_conga.rds)

## Coverage

| Year | VNDBA ground incidents | CONGA allied naval firing missions |
| --- | ---: | ---: |
| 1963 | 3,722 | 0 |
| 1964 | 9,536 | 0 |
| 1965 | 6 | 0 |
| 1966 | 7 | 2,554 |
| 1967 | 3 | 4,968 |
| 1968 | 5 | 1,430 |
| 1969 | 17,013 | 674 |
| **Total** | **30,292** | **9,626** |

The ground extract adds 22,330 incidents outside the earlier strict archive category, including 19,452 explicitly coded as harassing fire. Use the attack-type field to test sensitivity to that category. The full period contains 8,460 naval missions with published coordinates. The 674 naval missions in 1969 have province-level locations, while 1966–67 remain thin on the ground side. In 1969, 649 naval missions and 7,920 ground incidents are in 20 provinces that appear in both sources, counting exact reported province labels. This measures province-year overlap. Fine spatial matching and recurring common reporting windows remain unresolved.

## Fields and research use

- `attack_id` identifies the source record or the firing mission control key. Sources are retained separately by `source_series`. `source_id`, `source_master_event_id`, `source_first_release_row`, and `source_row_count` give provenance where applicable.
- `start_clock_as_reported` is the source occurrence clock, and `source_clock_basis` distinguishes UTC from an unspecified basis. The naval `local_date_derived` and `local_clock_derived` use the historical `Asia/Ho_Chi_Minh` time zone. They are provided for inspection. Use of a common cross-source clock requires confirming the VNDBA convention. This file has no cross-source pair assignments.
- `target_as_reported` preserves the target or objective description and can name a place, structure, or a category. Coordinates refer to the VNDBA incident or the CONGA target. Provincial data are at a coarser resolution than coordinates. The within-source tie count groups CONGA by recorded target location and firing clock. VNDBA retains the full incident file's province-day clock tie count.
- `rounds_of_qualifying_ordnance` counts the destructive codes used for selection. `conga_ordnance_details` preserves the full ordinal entries as JSON inside the CSV, once per unique ordnance entry. `conga_reported_enemy_loss_details` preserves loss entries without summing enemy personnel figures that may overlap. The separate ship casualty columns concern ship personnel. VNDBA incident casualty and material counts retain their source scope. The sources do not give an equivalent munition profile for each ground incident or a consistently ascertained outcome for each firing mission.
- Blank fields represent unavailable data. The file preserves source-reported zeros. Neither apparent inactivity nor proximity establishes a response. The same historical firing could be mentioned in more than one source without a verified link.

## Reproduce

Run from the repository root after building the linked Vietnam action input. Preserve the downloaded CONGA release and guide outside the repository.

```sh
python scripts/build_vietnam_incident_attacks.py \
  ../deterrence-subdaily-sources/analysis-datasets/vietnam-vndba-actions.csv.gz \
  ../deterrence-source-files/vietnam/vietwar_conga.rds \
  ../deterrence-dataset-handoff/vietnam-incidents-berman.csv
```

[Audit and counts](audits/vietnam-incident-attacks.json)
