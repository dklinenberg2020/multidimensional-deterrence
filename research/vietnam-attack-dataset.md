# Vietnam VNDBA attack records

This older extract uses the archival category. For the later incident-based adaptation of Berman et al., see the [Vietnam attack incident catalog](vietnam-incident-attacks.md).

The attack extract contains **7,962 individually reported, minute-stamped attacks** from the 82,635-row linked VNDBA action file. It applies the source release's broad `Attacks` category and requires a populated, nonaggregate incident type and a source same-day action count of one. Three source-classified attacks are explicitly labelled `Aggregate Armed Attacks` and are excluded. Source labels retain their original spelling. [VNDBA data and construction](subdaily/priority-conflicts/analysis-datasets.md#vietnam) · [Technical guide](https://gl-smith.github.io/VietnamWarData/guides/vndba-guide.pdf)

| Source incident type | Records |
| --- | ---: |
| Attacked | 5,007 |
| Ambused | 1,243 |
| Assaulted | 1,070 |
| Assassinated | 642 |
| **Total** | **7,962** |

Every record is labelled `Enemy` by the release. Its 40,167 `Friendly` action records carry the broader `Friendly Operation, Size Unspecified` label. The original component does not supply a comparable field that identifies a discrete allied-initiated attack for those records. Casualties and material losses inside an operation cannot establish who initiated an engagement. The extract excludes records outside the source attack category, including separately coded harassment, mining, and sabotage. Its counts describe the strict source category and can understate violent acts under a broader definition. The largest retained counts are 2,789 in 1963, 1,769 in 1964, and 3,397 in 1969. The handful of records in 1965–67 and absence in 1968 reflect the selected release records. They cannot establish the frequency of attacks during those years.

Each row carries the input's `master_event_id` and source serial `record_id`, reported start and completion fields, location, initiating side, original incident type and objective, casualty fields, and material losses. The objective is populated on 7,948 records. It is a source description that may name a person category, unit, place, or structure. It is not necessarily a recipient identifier. The extract contains incident-level start clocks and damage totals. It supports attack timing and damage summaries, with no inferred projectile-level counts or timing of damage within an attack.

`same_province_start_clock_rows` counts ties against the full action dataset, while `same_province_start_clock_attack_rows` counts them among selected attack rows. There are 750 selected records tied in the full action file and 244 tied within the attack extract. The extract preserves those ties and retains source-coded zeros separately from blanks. It has 5,949 rows with a positive casualty count, 194 with positive structure loss, and 252 with positive nonweapon material loss. [Build audit](audits/vndba-attacks.json)

## Reproduce the CSV

Run from the repository root. The input is the linked VNDBA action file produced by `build_vndba_actions.py`. The generated attack CSV is in the cloud handoff directory.

```sh
python scripts/build_vndba_attacks.py \
  ../deterrence-subdaily-sources/analysis-datasets/vietnam-vndba-actions.csv.gz \
  ../deterrence-dataset-handoff/vietnam-vndba-attacks.csv
```
