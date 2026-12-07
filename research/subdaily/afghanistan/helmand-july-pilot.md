# Helmand War Diary pilot under the DRC action rule

**Decision.** Keep Afghanistan in validation. The available evidence supports selected subdaily attack observations, including reported incoming and return fire. It does not establish a two-sided series of 2,000 distinct active actions with at least 500 from each side. There is insufficient evidence for a reliable yield estimate. [DRC coding rule and gate](../../drc-action-readiness.md)

## Matched-window sample

All 200 sampled reports now have a review disposition. The first 24 have contextual notes. For the remaining 176, a manual triage read the narrative opening and up to four clock contexts. The triage found 18 occurrence candidates, 74 with header or template clocks, 54 with status or reporting contexts, 17 with ambiguous or mixed roles, and 13 with no relevant clock visible in the excerpt. These mutually exclusive triage results describe the material read. They do not measure the full narrative occurrence-clock rate, recover all later timeline entries, or support a weighted yield estimate. Several header times need a check against the narrative clock convention. [Full-context notes](matched-window-context-check.csv) · [Excerpt review](matched-window-excerpt-review.csv)

Two spot checks found overlapping narratives under different structured clocks and opposite report labels. One pair has a 99.12% match by normalized token sequence, and the other 95.71%. These pairs require a crosswalk at the event level. They do not imply that the report IDs can be used to count independent attacks by party. [Overlap checks](matched-window-overlap-checks.csv)

## Consecutive Helmand window, July 1–7, 2009

The window is the first seven consecutive **structured report dates** in the prespecified July–September sample period. We included every report type with coordinates assigned to Helmand by the same simplified boundary used for the earlier sample. A coordinate may refer to the reporter or to one phase of a multiarea encounter. A report stamped within the window can describe an occurrence outside it, and delayed reports stamped later can concern this window. There were reports on each date, but no records of observer effort by hour and area.

- The inventory has **312 reports**, including 141 labelled Enemy Action, 44 Friendly Action, 125 Explosive Hazard, one Friendly Fire, and one Suspicious Incident. The narrow attack-category screen finds 131 Enemy Action and seven Friendly Action records. In the full July–September Helmand inventory there are 3,285 reports including 1,308 Explosive Hazard and 409 IED Explosion reports.
- We read all **30** July 1 narratives. Seventeen contained attack evidence, nine of them under Explosive Hazard. The other 13 described four warning-fire reports and nine hazard-only reports. Six attack reports described fire by both sides. Seven reported positive physical damage, commonly to vehicles. Outcome assessments sometimes revised initial statements about casualties and damage.
- Of the 17 first-day attack reports, two had explicit clock contexts that might date an occurrence embedded in an update. Twelve had later status clocks, two lacked a separate opening clock, and one explicitly flagged delayed reporting. None allowed both sides' onset times to be independently placed within the same exchange on the first day.
- Across the week, a separate screen highlighted 13 reports with action-clock cues. We reviewed those contexts and transcribed **18 clock observations**, including **16** that describe occurrence times. Fourteen of the 16 were attributed to the opposing side, one to coalition forces, and one was unresolved. The other two observations record a time bound or a notification. This is a selected transcription with conservative clock criteria, so the 14-to-1 contrast describes what the selected passages identify. It is not an estimate of the actual balance of fire.
- The week had no repeated nonblank tracking numbers or exact normalized narratives. One report explicitly includes a previously combined account. The spot checks in the matched-window sample show why identifier and exact-text checks leave duplication unresolved.

[First-day context review](helmand-july-01-context.csv) · [Clocked attack observations](helmand-clocked-attack-observations.csv) · [Week and sample audit](helmand-july-pilot.json)

## What can enter an action build

The CSV preserves reported occurrence clocks, clock suffixes, broad actor attribution, and reported outcome status with a source-row locator back to the unchanged original release. The period includes distinct reports of warning fire, road stops, and cordons. A cordon preceding a timed attack can be ordered within one report even when its own onset cannot be dated. The pilot also identifies positive damage reports that still need to be linked to specific attacks.

Three problems still prevent a defensible DRC grouping. Coalition return fire is often stated without its own clock. The same encounter can be repeated or combined across records. And consecutive report dates do not show that the observer would have seen an intervening opposing attack. The two-hour cross-area window and the 48-hour lull are therefore pending those checks. The pilot outputs carry no coded no-response rows or estimated response curves.

Finish contextual review of the rest of the week, including records whose cues are intervention or status labels and candidate Explosive Hazard parent reports. Use narrated event locations and date-time conventions to reconcile parallel views before counting distinct actions. The public UNAMA report can validate selected incidents at day level. [UNAMA source check](README.md#unama-source-check)

## Reproduce

```sh
python scripts/audit_afghan_helmand_pilot.py \
  /path/to/afg-war-diary.csv \
  /path/to/AFG-ADM1-simplified.geojson \
  research/subdaily/afghanistan/helmand-july-01-context.csv \
  research/subdaily/afghanistan/helmand-july-pilot.json
```
