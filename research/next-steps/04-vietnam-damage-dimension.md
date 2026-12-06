# 4. Vietnam second damage dimension and a damage gate

**Why.** Vietnam passes a preliminary row-count screen, with 81,650 timed rows overall and 2,477 in the VNDBA 1969 pilot. The count of distinct eligible actions and observation coverage still require validation. The second damage dimension is also sparse. Only 15 rows in the 1969 pilot report structure loss, and 36 report any structure, vehicle, food or fuel loss ([pilot audit](../audits/vndba-1969-pilot-audit.json)). The four-week journal test found that infrastructure and movement restrictions are recorded too unevenly to form a recurring measure ([journal test](../subdaily/vietnam-1969/four-week/README.md)).

**Proposed amendment to the switching rules.** Add a fifth rule: *Before bulk collection or estimation, at least 20% of qualifying actions on each side, or 300 actions per side, whichever is smaller, must carry a non-missing measure on a second damage or coercion dimension. That measure must come from the same record or from a linked record verified at the action level.* The thresholds are a starting proposal for the project lead to set.

**Progress.** Completed the field-level counts, weapons sensitivity, and TIRSA proximity screen for the close-pair sample. The broadest linkage window produced no candidates. Vietnam remains a candidate for chronology, with a second credible damage measure and reporting coverage still to be established. [Results and reproducible audit](../vietnam-sarajevo-follow-up.md#tirsa-proximity-and-weapons-loss-sensitivity)

**Tasks**

1. **Measure coverage.** For VNDBA 1964 and 1969, tabulate how often each loss field is non-missing and positive among actions in adjacent opposing pairs, not across all rows. Report zero and missing separately.
2. **Test TIRSA as the civilian-impact dimension.** Link TIRSA terrorist-incident records to VNDBA by province, date and grid within a stated distance and time window. Report how many paired actions gain a civilian harm or property measure, and the false-match rate from a 50-pair manual check.
3. **Test weapons losses as a proxy.** Counting weapons, the 1969 pilot has 396 rows with a positive material loss, against 36 without weapons. Decide whether weapons lost is a meaningful damage dimension for the theory or only a by-product of the fighting, and keep it apart from damage to civilian infrastructure.
4. **Use INCDA for validation only.** Its damage table records bridge and house losses for 183 and 15 incidents. Use it to check whether VNDBA's 1969 material-loss rates are plausible, not as a two-sided series.
5. Record the outcome in [`dataset-priorities.md`](../dataset-priorities.md).
