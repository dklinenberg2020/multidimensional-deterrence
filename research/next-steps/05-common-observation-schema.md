# 5. Common observation schema

**Problem.** The 25 or so hand-coded CSVs use different names for the same concepts: `clock`, `clock_start`, `reported_clock`, `time_as_reported`, `occurrence_time_reported`; `actor`, `reported_actor`, `attributed_actor`, `actor_as_listed`; and so on. Nothing can be pooled or counted toward the 2,000/500 gate without manual work.

**Proposed long-format schema** (`research/observations/schema.md` plus one file per conflict):

| Field | Content |
| --- | --- |
| `conflict`, `source_table`, `source_row_id` | Provenance back to the original hand-coded row. Never drop the original table. |
| `source_id`, `source_locator`, `source_url` | Document and page |
| `date_start`, `date_end`, `date_precision` | ISO dates; `day`, `month` or `range` |
| `clock_start`, `clock_end`, `clock_precision`, `clock_role` | HH:MM as reported; `minute`, `approx_minute`, `hour`, `daypart` or `none`. Role is `occurrence`, `ongoing`, `report_receipt`, `report_send`, `bound` or `other` |
| `time_zone` | As stated or `unstated` |
| `actor_reported`, `actor_side` | Source wording; `A`, `B`, `third`, `joint` or `unresolved` |
| `target_reported`, `target_side` | As above |
| `action_type` | Controlled list: attack, ambush, indirect fire, air strike, demolition, cordon or closure, detention, other |
| `is_attack_candidate` | Project attack rule (one violent incident) |
| `harm_human_killed`, `harm_human_injured` | Integers, or blank if not reported; keep reported zero distinct from blank |
| `damage_physical`, `restriction_movement` | `reported`, `not_reported` or `explicit_none`, with free-text detail |
| `episode_id` | Groups observations of one engagement |
| `attribution_status`, `qualification`, `coder`, `coded_on` | Review metadata |

**Tasks**

1. Commit the schema and a controlled vocabulary file.
2. Write `scripts/harmonize_observations.py` with an explicit column map per existing table. It produces the long files and fails loudly on unmapped values.
3. Write `scripts/gate_report.py` to count, per conflict, region and period, the distinct qualifying actions by side and precision under rules 1–2 and the proposed damage rule. Commit its output as `research/audits/gate-report.json`.
4. Code all new transcription directly in the schema.
