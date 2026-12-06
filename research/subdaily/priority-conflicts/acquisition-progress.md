# Priority conflict acquisitions and extracts

## November 29, 2026

### Vietnam

Built the 1969 VNDBA action pilot from the existing pinned releases. It has **2,477** distinct master IDs on source–province–days with untied clocks from both recorded sides. Joined the master to the separate VNDBA component by unique source serial and incident start date. All **2,475** matches agree on the reported start minute and initiating side. Two master rows remain in the table with an unresolved component join. The source's same-day action counter is one on **2,443** linked rows, including 1,513 Enemy and 930 Friendly, greater than one on 32 rows, and unavailable on the two unresolved rows. This clears the project's preliminary volume and timing floor on a one-counter subset. It still requires historical validation of the source clock, coverage and meaning of the counter.

The joined table retains source clocks, completion fields, both sides' killed and wounded fields, and materials lost. **15** rows report positive structure loss and **36** report at least one positive structure, vehicle, food or fuel loss. Including weapons yields **396** positive material-loss rows. These counts describe reported losses. Sparse physical damage and reporting coverage constrain estimation. [Field audit](../../audits/vndba-1969-pilot-audit.json) · [Original VNDBA technical guide](https://gl-smith.github.io/VietnamWarData/guides/vndba-guide.pdf)

The 1969 CSV is in the cloud workspace at `deterrence-subdaily-sources/vietnam/clock-review/vndba-1969-action-pilot.csv`. At the time, the separate original 1973–75 INCDA files and codebook remained outstanding. They have since been acquired; see [INCDA data and methods](../../vietnam-incda.md). [NARA series](https://catalog.archives.gov/id/601815)

### Colombia

Retrieved and verified **353 paginated case result pages** from CINEP's public SIVeL, covering every month of **2002 and 2003**. The saved query pages, checksums and review queues are in `deterrence-subdaily-sources/colombia/sivel/`. A distinct export payload is determined from displayed date, place, alleged party, classification and narrative. It is a source row identifier for review. There can still be multiple cases or reports about one historical action.

| Year | Distinct exported case rows | Rows with clock or daypart language |
| --- | ---: | ---: |
| 2002 | 3,588 | 1,181 |
| 2003 | 3,236 | 1,235 |
| Total | 6,824 | 2,416 |

For the first occurrence review, drew 200 cases across all months of 2002. Within month, ranked payload digests by SHA-256 of the string `review-v1:` plus the digest, taking 17 per month from January through August and 16 from September through December. The text screen flagged 71. Manually transcribed **29** clearly attributed timed actions or episode starts from those flagged rows, **27 with a clock and two with a daypart**. Four are attributed to state forces, seven to FARC-EP, five to ELN and the remainder to other groups. These are conservative counts from a subset screened with a regex. The unaccepted flags and screen negatives can contain additional usable reports. The result does not estimate the final archive yield because those observations still need review. Example rows include an electricity substation attack, a road blockade and reported damage to homes during an engagement. The sample preserves source actor language, date, clocks, and case provenance. [CINEP public results](https://base.nocheyniebla.org/casos) · [Reviewed sample](colombia-sivel-2002-reviewed-sample.csv)

The 2,416 flagged case rows do not yet satisfy the 2,000-action rule. Both unique timing and actor overlap require verification. The original tripartite MM&V annex remains outstanding. [Timing and switch rules](README.md#when-to-keep-going-or-switch)

### Sri Lanka

Acquired five archived University Teachers for Human Rights (Jaffna) bulletin files that cover incidents in 2005–06. Added three independently published timestamped LTTE-attributed incidents to the pilot. Other portions illustrate reporting pitfalls such as disputed checkpoint clocks and timestamps attached to a civilian's presence before an alleged attack. The three extracted observations add civilian or police harm examples. They do not establish balanced reporting of routine actions. [UTHR bulletin archive](https://gunasekare.github.io/mirrors/uthr.org/Bulletin.htm) · [Curated observations](sri-lanka-uthr-reviewed.csv)

Verified the catalogue record for the SLMM weekly situation report of August 21–27, 2006. Its ReliefWeb legacy address returned an empty body. A Dutch government country report preserves citations to additional weekly SLMM reports from January and February 2007. Those are source pointers. The requested weekly originals, as well as the longer Incident Management System and its field dictionary, are still outstanding. TamilNet and SATP source requests in this pass returned HTTP 403. [Weekly report catalogue](https://www.ecoi.net/en/document/1278384.html) · [Dutch country report](https://zoek.officielebekendmakingen.nl/kst-19637-1166-b1.pdf)

### Reproduce the acquisitions and join

Run from the repository root with the project requirements and `lxml` installed. The SIVeL downloader follows public pagination, checks month and case table layout, and records hashes for every page.

```sh
python scripts/acquire_cinep_sivel.py ../deterrence-subdaily-sources/colombia/sivel 2002 1 2 3 4 5 6 7 8 9 10 11 12
python scripts/acquire_cinep_sivel.py ../deterrence-subdaily-sources/colombia/sivel 2003 1 2 3 4 5 6 7 8 9 10 11 12
python scripts/extract_vndba_pilot.py ../deterrence-tidy/vietnam-tidy-incidents.csv.gz ../deterrence-source-files/vietnam ../deterrence-subdaily-sources/vietnam/clock-review/vndba-1969-action-pilot.csv
```

The complete case review queues and VNDBA pilot CSV remain in the cloud workspace. The repository holds the script, aggregate audit and manually reviewed source-cited observations. [Prepared requests for original archival data](archive-request-drafts.md)

## Checks for the next extraction pass

- **Vietnam.** Among the 27 VNDBA 1969 pairs already screened at 30 minutes and 5 km, 26 later starts fall after the earlier reported completion and one overlaps. Every one of those 26 earlier actions has its completion recorded at the same minute as its start. Across the 2,477 pilot rows, 2,472 have a parseable completion at or after start, including 2,273 with identical clocks. Retain separate start and completion tests. Validate what zero recorded duration means before treating a gap as a response opportunity.
- **Colombia.** Of the 2,416 timing candidates, 400 display at least one Colombian state-body label and 390 display FARC-EP. The counts overlap on 82 rows. State-body labels include military, police and other state institutions. Their presence does not establish which actor performed the timed action. The review should prioritize the state-labelled cases and look for additional government-side observations in periods and places shared with specific opposing actors. These two years alone have fewer than 500 flagged state-labelled cases under this screen.
- **Sri Lanka and post-ceasefire Vietnam.** For incoming archival material, check the field dictionary and a continuous sample first. The switch rule's 30-day window begins on actual submission. The draft authorization and compose links do not verify submission.

The [timing audit](../../audits/priority-timing-audit.json) records the checks. Reproduce with the prior [timing screen command](README.md#reproduce-the-timing-screen), adding `--vndba-ordering` with the 1969 pilot CSV followed by the Vietnam candidate-pairs CSV, and `--sivel-party-queues` with the two SIVeL annual review queues.
