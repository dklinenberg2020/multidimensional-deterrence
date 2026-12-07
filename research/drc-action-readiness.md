# Dataset readiness under the DRC action rule

The two-hour cutoff applies to cross-area grouping in the hybrid specification. The current evidence supports incident and episode studies, but none of the holdings has established a recurring, two-sided DRC action series with a second damage measure.

## Coding rule

- Preserve every source record and retain a crosswalk from deduplicated attack IDs back to its supporting observations. An attack can include multiple rounds or projectiles within a single reported incident.
- Within the applicable conflict area and episode, combine successive attacks by the same side until an opposing attack intervenes. Use occurrence time, retain start and end bounds, and flag ties or unresolved intervening attacks.
- Under the hybrid rule, link across areas only for attacks by the same side using the same non-small-arms munition within **120 minutes**, including the boundary. This inclusive convention is recorded for reproducibility. Area, weapon, side, and time must be supported by the sources. Section 4.2 of the June 2026 manuscript specifies two hours, and Figure B1 of the July 2026 appendix illustrates the method with a 60-minute example. Use the figure's cutoff only for sensitivity. [June 2026 manuscript, Sections 4.1–4.3](https://eklor.huji.ac.il/publications/deterrence-through-response-curves-empirical-analysis-gaza-israel-conflict)
- A separate **48-hour lull** ends an episode when observation coverage supports the inference. For a linked multi-area episode, the lull applies across all affected areas. Preserve documented nonresponse, reported absence of casualties or damage, and unavailable observation coverage as distinct states. Keep model-coded response opportunities separate from observed attacks and active actions in the inventory.
- Apply the data-scale gate to **2,000 distinct active actions, including at least 500 per focal side in a shared study area and period**, timed to AM/PM or finer. A daypart can meet the preliminary timing gate, while implausibly wide or overlapping bounds can leave a two-hour link undecidable. Estimation also requires meaningful variation and coverage in a second damage or coercion measure. Aggregate reported outcomes when units are compatible and carry missing values and their provenance through the build. [Project gate](subdaily/priority-conflicts/README.md#when-to-keep-going-or-switch)

## Three active options

| Conflict | What the available data support | What blocks a DRC action build at scale |
| --- | --- | --- |
| Vietnam | Best available bulk chronology. The broader attack catalog gives 9,536 ground attacks and zero included naval missions in 1964. In 1969 it gives 17,013 ground attacks and 674 allied naval firing missions. Selected journals provide separately timed attacks and a few material or access outcomes. | The ground attack extract is one-sided. The allied naval catalog supplies a narrower and differently observed action type. For 1969, 750 ground attacks and 364 naval missions occur on the 205 province-days with records from both sources when the derived naval local date is compared to the reported ground date. Thus at most 364 allied active actions can be supported by the included missions in that restrictive overlap screen, before aggregation. Province-day coincidence does not establish shared observation or a common clock. The VNDBA attack extract lacks a comparable munition profile, and material losses remain sparse. The later INCDA release serves as a separate validation source. [Attack catalog](vietnam-incident-attacks.md) · [Damage audit](vietnam-sarajevo-follow-up.md) · [INCDA](vietnam-incda.md) |
| Afghanistan | Best available source to validate both sides within individual narratives. In July–September 2009, Helmand has 1,402 opposing-labelled and 540 coalition-labelled reports, including 1,295 and 60 in narrow attack categories. Kunar has 717 and 61, including 648 and 10 in narrow categories. | These are report labels. A report can include both sides or describe a duplicate, receipt, or closure. Of the 200 sampled records, 24 have a contextual review. Coverage, weapons, and actions still need coding before applying the two-hour rule or estimating an action yield. Public UNAMA reports can corroborate selected incidents at day level and give limited incident-level clocks and harm measures. [Matched-window audit](subdaily/afghanistan/README.md) |
| Sarajevo | Strong candidate for a common observer. The 38 reviewed February 1994 observations include 10 occurrence-clock observations and seven dayparts. The reported-actor screen yields one ARBiH attack observation and one VRS attack observation, both dayparts. | A previously counted VRS tank movement is a separate activity. The point-clock observations have unresolved or disputed attribution under this screen. These selected observations cannot establish a two-hour linkage or a 48-hour lull. Consecutive original logs could change that assessment, especially if they date access and infrastructure changes as well as fire. [Chronology and exhibits](vietnam-sarajevo-follow-up.md#sarajevo) · [Archive access](next-steps/10-sarajevo-logs.md) |

A reproducible Vietnam sensitivity check took adjacent CONGA missions in 1969, ordered on their original UTC start clock. It required unique starts, distinct recorded provinces and identical sets of recorded ordnance type and caliber with positive expenditure. The screen found **2 candidate adjacencies within 60 minutes and 6 within 120 minutes**. This narrow test counts possible links between naval missions. It leaves the intervening-opponent and shared-observation checks open, and it can omit candidate links separated by unrelated missions. The totals do not represent finalized aggregations or counts of responses. [Audit output](audits/drc-action-inputs.json)

The [consecutive Helmand pilot](subdaily/afghanistan/helmand-july-pilot.md) extends the Afghanistan checks to all report types. Six reports on the fully reviewed first day describe attacks by both sides. The archive sometimes describes coalition return fire without a separate occurrence clock. The 312-report weekly inventory has not established action-level coverage or yielded a defensible scale estimate.

## Other holdings and previously screened leads

This review uses the existing files and documented handoffs. New collection remains focused on the three options above.

| Holding | Assessment under the DRC rule |
| --- | --- |
| Colombia | The 94,450 CNMH cases and linked outcomes support property, casualty, and mobility analysis at their source precision. The bulk case files lack occurrence clocks, so they cannot adjudicate a two-hour link. CINEP and selected monitoring cases support episode reconstructions with variable timing and attribution. |
| Iraq | The 251,845 SIGACT records provide timestamps for descriptive work. Inconsistent initiator information and the absence of measured damage in the release block the two-sided grouping and outcome checks. |
| Yemen | The 25,054 coalition air raids and 2,744 minute-timed Hudaydah claims have asymmetric source coverage. A raid can contain multiple strikes. The claims concern a different action stream, and independent cases cannot fill the gaps or establish recurring observation of both sides. |
| Sri Lanka | The 4,159 exact-date fatal events support daily analysis. Selected monitoring investigations offer clocks and narrow episode checks. The complaint archive's time and actor fields remain unverified. |
| Cyprus | The 44-observation headquarters pilot supports selected sequences, with 21 occurrence clocks. The available run is too short and uneven to support a sustained comparison. |
| El Salvador | The 188 bulletin observations include 64 occurrence clocks and useful access or infrastructure evidence. A single party's bulletins provide no shared place-days with clocked attacks by both sides in the current extract. |
| Northern Ireland | The manuscript documents preliminary harm, search, and border measurements. The bulk measurements are too coarse to group attacks in two hours, and the original daily logs and standalone v0.2 table remain outstanding. |
| Lebanon and Syria | The reported Lebanon dispatch series is daily and the source table is outstanding. Syria lacks an acquired and validated subdaily action extract. |
| Falklands/Malvinas, Mindanao, and Korea | Selected military or observer records can test chronology and source disagreement. The acquired material does not establish sustained, common two-sided observation. |
| Kosovo, Guatemala, and Georgia/Abkhazia | The screened reports and archive references establish source leads or selected episodes. A suitable series of clocked two-sided action records is outstanding. |
| Multicountry tables | Source indexes and preliminary measurement tables can help locate observations. Different observation units and overlap preclude pooling their row counts as actions. |
| Israel–Gaza | DRC and its appendices supply the methodological benchmark. Underlying Gaza data are outside the analysis scope. |

[Conflict inventory](conflict-data-review.md) · [Source rankings](dataset-priorities.md) · [Colombia and Sri Lanka extracts](subdaily/priority-conflicts/analysis-datasets.md) · [Korea source check](long-conflict-screen.md#korea-19501953) · [Cyprus pilot](subdaily/cyprus-unficyp-acquisition.md) · [El Salvador pilot](subdaily/el-salvador/README.md)

## Reproduce

From the research repository root, using the attack catalog in the cloud handoff.

```sh
python scripts/audit_drc_action_inputs.py \
  ../deterrence-dataset-handoff/vietnam-incidents-berman.csv \
  research research/audits/drc-action-inputs.json
```
