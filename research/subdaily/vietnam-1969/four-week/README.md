# Vietnam four-week journal feasibility test

**Decision.** Use the 1/35 journals for verified local chronology. The two blocks do not support scaling this battalion's available series to the full multidimensional response-curve study. The records establish real infrastructure loss and village restrictions in particular episodes. Location, duration and severity are recorded too unevenly for a recurring second measure.

## Coverage and counts

The two 14-day blocks are January 1–14 and February 1–14, 1969. They were chosen as consecutive early-month windows with available monthly digests and original journal parts. A battalion digest is present for 27 of 28 days. February 9 has an attached B Company report only in the reviewed digest. We reviewed the dated digest sections and accompanying message extracts in order and screened original journal text for omitted damage and movement entries. Nineteen observations carry original-page cross-references. Four others were transcribed directly from the original PDFs. Original-page checks are targeted and OCR quality varies. The table does not enumerate every original journal message or every action that took place. [Daily coverage](day-coverage.csv) · [Observation CSV](observations.csv) · [Journal inventory](../source-register.csv)

| Window | Reviewed observations | Fire episodes with occurrence or ongoing clock, allied / opposing | Fire episodes including report bounds, allied / opposing | Days with both sides, occurrence or ongoing clock |
| --- | ---: | ---: | ---: | ---: |
| Jan 1–14 | 30 | 2 / 2 | 5 / 3 | 1 |
| Feb 1–14 | 79 | 9 / 9 | 21 / 21 | 4 |
| Total | 109 | 11 / 11 | 26 / 24 | 5 |

An episode count collapses multiple messages on the same day carrying the same episode and side, even if separate supporting weapons were reported. One episode can have a row for each side. The active flag requires an occurrence clock or a report of ongoing fire. Most such clocks leave onset unknown. The inclusive column also counts bounded reports, including completed discharge and actions ordered relative to a clocked movement or sighting. Several inclusive observations could describe the same larger engagement. Unattributed fire and ambiguous contact are retained in the CSV and excluded from the side counts. The counts measure firing episodes under the audit rule. Berman-style attack adjudication and causal linkage would require additional work. [Audit and date breakdown](audit.json)

Eleven summaries say there was no significant activity. Six of those days have a reviewed message about fire or contact. Nine observations report localized quiet and one states that a sighting led to no action. There were 12 days with no reviewed side-attributed fire even under the inclusive rule. None establishes a whole-day observation window covering all actions on both sides. [Observation CSV](observations.csv)

The daily PDF filenames span 242 nominal calendar days. At the combined sample rate, this span would yield about 95 clocked firing episodes per side, or about 225 allied and 207 opposing episodes including bounds. Extending the higher February rate alone across all 242 days would yield about 363 episodes per side including bounds. These are rate comparisons. They do not adjust for changes in units, seasons or observation areas, or additional events that might appear in a complete original-journal transcription. The project requires at least 2,000 timed actions and at least 500 per side. The audit gives no basis for expecting that scale from a full transcription of this one battalion's available run.

## Infrastructure damage and movement

| Date | Evidence | What the clock establishes |
| --- | --- | --- |
| Jan 8 | Company C reported bridge construction and five detentions. The original log records demolition of the 30-meter bridge. Civilian Striking Force personnel later give a civilian fishing explanation. | Permission to demolish at 12:10 and destruction reported by 15:05. Actual demolition time, traffic lost and duration of disruption are unavailable. [Original, PDF pp. 116–120](https://cacti35th.com/daily_journals/1-35-69/69-01-1-10.pdf#page=116) |
| Feb 4–6 | Reports describe a village cordon on Feb 4 and activity around Plei Deu Tung on Feb 5 and 6. | Encirclement reported by 05:05 on Feb 4 and by 06:10 on Feb 5. Starting to surround the village was reported at 05:10 on Feb 6. The relationship between the Feb 5 and Feb 6 entries remains unclear. No civilian traffic totals. [Original, PDF p. 36](https://cacti35th.com/daily_journals/1-35-69/69-02-01-10.pdf#page=36) · [Digest, PDF pp. 10–12](https://cacti35th.com/daily_journals/1-35-69/S_02_69.pdf#page=10) |
| Feb 12 | Recon and engineers demolished a bunker complex. | Completion reported by 14:47. Number or value of demolished structures and exact damage time unavailable. [Original, PDF p. 18](https://cacti35th.com/daily_journals/1-35-69/69-02-11-20.pdf#page=18) |
| Feb 14 | D Company encircled Plei Dung and tightened the cordon. | The digest and two original pages use 06:40 for the operation start or the exchange. Original p. 36 types 08:40 on the message reporting encirclement, followed by a 06:50 report of people attempting to flee. Another entry reports the search ending at 14:00. No explicit lifting time for the cordon. [Original, PDF pp. 36–47](https://cacti35th.com/daily_journals/1-35-69/69-02-11-20.pdf#page=36) |

Three downloaded U.S. division and artillery reports provide context. The January report documents bridge and pipeline disruption in the last seven days of January, outside the sample. Findings in the February–April reports on highway interdiction and dispensary repair cannot be joined to these journal episodes at subdaily resolution. Province-level TIRSA screening gives 34 rows in Pleiku and Kontum across the two blocks, including 31 with a clock between 00:00 and 23:59. A single row codes something as damaged or destroyed. It records a damaged private vehicle in Pleiku on February 5 at 13:45 with a nearest-settlement grid in a different square from the journal cordon. TIRSA supplies no independent match for the bridge, bunkers or cordons. The screen includes both available action-code fields. Coded confiscation or terrorism alone does not establish physical damage. [Download links, hashes and coverage](supplementary-sources.csv) · [NARA guide to the electronic series](https://www.archives.gov/research/military/vietnam-war/electronic-data-files)

The next cross-conflict validation candidate is the Afghan War Diary paired with UNAMA. The available Afghan report counts justify a matched-window audit. UNAMA has yet to yield a linked incident-level measure of physical loss or mobility. El Salvador remains a separate lead for documented road restrictions and infrastructure damage. [Comparative source audit](../../../long-conflict-screen.md)

## Reproduction

Run from the repository root with the project Python dependencies and the VietnamWarData TIRSA file in the research workspace.

```sh
python scripts/audit_vietnam_four_week_journals.py \
  research/subdaily/vietnam-1969/four-week \
  ../deterrence-source-files/vietnam/vietwar_tirsa.rds
```

The underlying division scans are stored in deterrence-subdaily-sources/vietnam/division-1969 in the cloud workspace. The source inventory provides URLs and SHA-256 hashes. The project repository contains derived observations and aggregates.
