# 3. Afghanistan matched-window audit

**Why.** The Afghan War Diary is the only newly screened source with multi-year scale on both sides. Of its reports, 26,449 Enemy Action and 13,238 Friendly Action reports carry a clock other than midnight ([screen](../long-conflict-screen.md), [audit](../audits/afghan-war-diary-screen.json)). The 24-report exploratory read found narrative clocks that differ from the structured timestamp and mixed clock conventions. Rule 3 calls for a 200-record representative audit before any bulk work.

**Progress.** Fixed the July–September 2009 Helmand and Kunar windows and drew 200 reports. Completed the clock-context screen, with full-context notes for 24 reports and excerpt dispositions for the other 176. The consecutive Helmand pilot covers 312 reports across all categories, with full context review of the first structured report day and 18 selected clock observations. The remaining occurrence adjudication, duplicate reconciliation and coverage gate are pending. [Matched-window screen](../subdaily/afghanistan/README.md) · [Consecutive pilot](../subdaily/afghanistan/helmand-july-pilot.md)

**Protocol**

1. **Choose two windows.** Pick two province–season windows in 2008–2009, when Friendly Action volume and attack-category reporting are highest. Use one in the south (Helmand or Kandahar) and one in the east (Kunar or Paktika). Fix the windows before reading any narrative.
2. **Sample 200 reports.** Stratify by side label × category (narrow attack / other) × window with a fixed seed. Write a sampler script and commit it next to `audit_afghan_war_diary.py`.
3. **Record for each report:**
   - every clock in the narrative and its role (occurrence of own action, occurrence of opposing action, report time, other)
   - whether the structured timestamp matches an occurrence clock
   - who acted and against whom
   - human harm, and physical damage or movement restriction in the text
   - duplicates of other reports
4. **Compute the yield.** Count distinct timed actions per side at minute and at hour precision, and the share of reports with a second damage measure. Extrapolate to the window inventory and to 2008–2009, with the range given explicitly.
5. **Decide using rules 1–3.** Continue if an evidence-based yield reaches 2,000 timed actions with 500 or more per side in a shared region. Otherwise record the reason and stop.
6. **Plan the UNAMA follow-up.** If the yield passes, request UNAMA's incident-level civilian casualty records for the same windows. Its January 2009 database is the candidate independent harm and access measure.

Use the [common schema](05-common-observation-schema.md) for the audit file so the counts feed the automated gate.
