# Vietnam 1969 battalion journal pilot

The [four-week follow-up](four-week/README.md) audits consecutive days, captures additional infrastructure and movement records, and tests the scale decision.

The 1st Battalion, 35th Infantry Regiment journals add timed U.S. actions, opposing fire as reported by the battalion, and some explicit observations of quiet or decisions to withhold fire. They support local historical chronology. The available pilot gives no basis for a Vietnam-wide response curve or a separate estimate of how infrastructure damage changes deterrence.

## Acquired records and hand transcription

The public collection yielded **34 PDFs and 3,012 scanned or transcribed pages**. Twenty-four files are daily journal parts whose filenames span January–July and September 1969. Seven are monthly summaries for January–July and three are separate attachments. The page total includes overlapping accounts and repeated pages. The raw files are held in the cloud workspace. The register gives direct downloads, page counts, sizes and checksums. [Journal index](https://cacti35th.com/daily_journals_index.html) · [Source register](source-register.csv)

Of **2,592** pages in the daily journal parts, **1,139** returned at least 35 letter tokens of three or more characters through embedded text extraction. The other **1,453** need OCR or direct review. A four-page Tesseract spot check at 220 dpi on page 6 of the May 1–10, June 11–20, July 21–31, and September 11–20 PDFs recovered some legible clocks from each. It also misread digits and placed some clocks in the wrong text order. Use OCR to route pages for review and verify clocks against the scan. [Daily journal source register](source-register.csv)

We transcribed **16 selected observations** from January 17 and 21 to test what the records can establish. The sample targets informative episodes and cannot estimate event density in the full corpus. A row may record an action, a position, a decision or a status update. The clock basis distinguishes the entry time, ongoing events, recalled occurrence times, a summarized occurrence time, and relative order. A link between rows indicates that the source places the accounts in the same immediate context. Counts by actor would require resolving repeated reports and retaining attribution uncertainty. All page numbers are one-based PDF pages. [Reviewed observations](journal-observations.csv)

- On January 17 at **12:50**, the journal calls the landing zone cold. At **14:30**, it reports ground-to-air fire, and at **14:55** it reports gunships working in the same area. The landing-zone observation covers that location and report. It cannot be extended to aircraft throughout the day. [Daily journal, PDF pp. 75–77](https://cacti35th.com/daily_journals/1-35-69/69-01-11-20.pdf#page=75)
- On January 21 at **14:20**, brigade requested artillery and the battalion commander declined. At **18:03**, A and D Companies reported receiving mortar fire. At **18:16**, the journal says a supporting aircraft was putting in a strike. The summary describes gunships firing at **18:30** and leaves their relationship to the 18:16 strike unresolved. The clock discrepancies in the earlier mortar reports are retained in the transcription. [January summary, PDF pp. 33–37](https://cacti35th.com/daily_journals/1-35-69/S_01_69.pdf#page=33) · [Original staff journal](https://cacti35th.com/daily_journals/1-35-69/69-01-21-31.pdf)

## Comparison with computerized records

For January 21, the native VNDBA extract contains one row in the same 100 km grid square and within **10 km** of D Company's reported 13:30 position, YA937683, restricting records to starts on or record intervals spanning that date. The row is an **04:20** report 2.9 km away. The scan uses six-digit native grid references and includes all native event types. This targeted check leaves open entries with missing, imprecise or differently coded locations, and events recorded only elsewhere. It establishes that the native extract cannot reproduce this day's journal sequence using the available local coordinates. [Machine-readable audit](audit.json)

The full-year comparison starts with **758** adjacent, opposite-side starts selected within the same province-day. The time and distance thresholds describe the starts of retained records and do not imply linked attacks or action after the prior attack's completion. We joined the endpoints to the separate incident-based attack table using the VNDBA master event ID. Its 1969 rows consist of **17,013 VNDBA attacks labelled Enemy** and **674 CONGA naval gunfire attacks labelled Friendly**. This composition reflects the source fields and current attack definition. The retained VNDBA action table includes broader records from both sides.

| Start-to-start screen | Pairs | Dates | Earlier action with positive recorded human damage | Earlier action with positive recorded material damage | Both endpoints in attack table |
| --- | ---: | ---: | ---: | ---: | ---: |
| 5 km and 60 min | 39 | 31 | 21 | 0 | 0 |
| 5 km and 30 min | 27 | 22 | 16 | 0 | 0 |
| 1 km and 60 min | 16 | 13 | 13 | 0 | 0 |

None in these samples had a positive recorded duration ending before the later start. The field audit uses incident-level casualty and material totals, so even positive totals alone would not show when damage became known. [Prior pair audit](../../vietnam-sarajevo-follow-up.md) · [Attack definitions](../../vietnam-incident-attacks.md) · [Machine-readable audit](audit.json)

## What a larger panel would require

Sample consecutive journal days across different months and reserve a block that includes quiet days. Read the original journals alongside any summaries, enumerate covered unit-days, and preserve clock and source roles. Count deduplicated attacks by side and occurrence precision and tabulate explicit no-fire decisions, recorded interruptions of contact, and uncertainty in observation coverage. Assess separately whether another source records infrastructure damage or mobility restrictions in the same places and windows. Apply the project threshold of at least 2,000 timed actions, including 500 on each side, before treating the conflict as a candidate for full estimation. The 16-row pilot supplies no defensible extrapolation to that threshold.

## Reproduction

The archived journal files can be retrieved using the URLs in the register. Put the URLs in register order in a `urls.txt` file beside the downloaded PDFs. Use the [existing action audit](../../vietnam-sarajevo-follow-up.md#reproduction), the [incident attack build](../../vietnam-incident-attacks.md), and the [full VNDBA build](../../vietnam-full-tidy.md) to obtain the three analysis inputs. The audit requires Python 3.11 or later and Poppler's `pdfinfo` and `pdftotext`. Run from the repository in the research workspace.

```sh
python scripts/audit_vietnam_1969_journals.py \
  ../deterrence-subdaily-sources/vietnam/journals-1969 \
  ../deterrence-follow-up/vietnam-adjacent-pairs.csv \
  ../deterrence-dataset-handoff/vietnam-incidents-berman.csv \
  ../deterrence-dataset-handoff/vietnam-full-tidy/vietnam-vndba-all-rows.csv \
  research/subdaily/vietnam-1969
```
