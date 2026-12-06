# Vietnam, Colombia and Sri Lanka acquisition priorities
[Latest acquisitions and data locations](acquisition-progress.md)
[Current analysis files, counts and methods](analysis-datasets.md) · [Original pilot write-up](datasets.md)

## When to keep going or switch

1. **Minimum usable sample.** Require at least **2,000 distinct actions** with a calendar date and a reported occurrence or occurrence interval that fits within AM or PM. Require **500 usable actions from each of the two focal sides** in a shared region and study period, with recurring coverage on both sides. The per-side minimum is a planning choice to prevent one large source from filling the sample. Repeated reports, aggregate counts, unidentified initiators, unverified OCR hits and receipt or publication timestamps do not count toward the gate. Keep disputed attribution and overlapping time bounds visible. Do not invent a clock or order observations tied within a half-day.
2. **Preferred analysis sample.** Aim for at least **2,000 of the qualifying actions at hour precision or finer**, with minute clocks preferred. Report how many pairs can actually be ordered given timestamp ties and time bounds. Before estimating response curves, inspect the overlap in reporting coverage, target identity, human harm and at least one other damage or coercion measure. A thin damage dimension or a lack of information about observation gaps is an estimation limitation even when the count and timing targets are met.
3. **Switch sources before switching conflicts.** For an untested archive, audit **200 representative records**, sampled over dates, localities and source categories, or the full relevant file if smaller. Log usable counts by side and precision, along with duplicates. Use the audited yield and the available inventory to judge whether accessible sources can produce 2,000 timed actions and 500 per side. If even an optimistic, evidence-based yield falls short, stop bulk transcription of that source and try the next source for the same conflict. Geography and timing must still overlap across any sources used together.
4. **Switch conflict slots when viable routes run out.** Switch active effort after two credible source routes have been tested and neither has a viable path to the minimum. If the only remaining route is an access request, give it **30 calendar days from submission** to produce a usable sample or a release commitment with a date. If neither arrives, move that active slot to **Sarajevo**, then **Cyprus**. Reopen the original conflict when records arrive. The clock starts when a request is actually submitted. Maintain dated counts and state the specific reason for each switch.

## Current status

### Vietnam

**Passes the preliminary volume and time screen.** Rechecked 1963–1972 using the tidy table. Excluded rows classified as friendly large-unit operations and rows tied on source, province, date and clock, including ties with unknown initiating sides. Kept rows on source–province–days with at least one untied clock for each side. This leaves **81,650 clocked rows** across **15,173 source–province–days**, with **48,389 Enemy** and **33,261 Friendly** labels. This is a record-based screen, using the published master IDs. Province-day overlap can include geographically separated actions. Source conventions, historical duplicates and differing observation processes still need validation.

Within VNDBA alone, **1969 yields 2,477** such rows (1,514 Enemy and 963 Friendly). The manual defines the field as an incident start clock. VNDBA is the best starting sample for checking occurrence and joining physical losses, while repeated operations and rounded clocks can still complicate exact ordering. The 1973–75 INCDA tables were later retrieved directly from NARA's public file units, so no archive request is needed. They give 12,057 screened attack candidates, but only 602 are friendly-initiated, and only one pair of consecutive, untied opposing starts falls within 30 minutes at the same coded coordinate. [INCDA data and methods](../../vietnam-incda.md). Two new Texas Tech historical PDF requests failed and did not yield records. [Detailed Vietnam audit](../../vietnam-ordering-review.md) · [NARA INCDA catalog](https://catalog.archives.gov/id/601815) · [NARA ordering process](https://www.archives.gov/research/order/electronic-records)

### Colombia

**Active, below the verified count.** Acquired all 17 public results pages for January 2002 from CINEP's SIVeL. There are **334 distinct export payloads**. **111** contain clock- or daypart-like text in the narrative. The user interface caps a public query at 2,000 records, and monthly date filters return paginated results. The public results inspected do not expose stable case IDs. Preserve query, page, row and source snapshot, and reconcile repeat cases across the online and PDF versions before counting actions. [CINEP case interface](https://base.nocheyniebla.org/casos)

The broader Spanish timing screen flags **1,055 of 4,045** fragments in the twelve monthly PDF sections for 2002. These are candidate narratives, not a count of unique actions or a validated yield. The expanded screen finds daypart expressions alongside clock notation and can match report times, unrelated numbers, or clocks of other actions mentioned in the case. January SIVeL and the 2002 PDFs can overlap. The reviewed [four SIVeL observations](colombia-sivel-reviewed.csv) include a 23:30 attack record with human and structural damage and an Army action with a reported 08:30–09:00 occurrence interval. These examples were chosen to verify field content and cannot estimate the extraction yield. [CINEP 2002 PDF review](../yemen-colombia/README.md#colombia)

The original [64-violation MM&V annex](../yemen-colombia/archive-acquisition.md) remains outstanding. Even if all 64 cases have occurrence times, reaching 2,000 actions would still require broader recurring logs or other records.

### Sri Lanka

**Active, dependent on access for scale.** The [SLMM final report](https://tamilgenocide.s3.us-east-2.amazonaws.com/wp-content/uploads/2022/07/30040447/slmm_final_report.pdf) documents 12,678 complaints and confirms deposit of the Incident Management System and earlier mission records in Norway. The complaints total establishes archive scale, with no verified count of timed actions or eligible actors. The protocol requires joint consideration by five countries, and the IMS and District Office data have not been retrieved. [Nordic archive protocol, paragraph 2](https://lagen.nu/so/2009%3A21)

Two recovered public SLMM investigations yielded [ten source observations](sri-lanka-slmm-reviewed.csv) across two naval cases. They distinguish the parties' reports of armed actions and vessel losses from communications and observer receipts. For example, the June 14, 2003 report gives 04:50 for Navy-reported warning shots and 06:23 for the mission chief receiving notice. They are different events. These public investigations can establish selected sequences and identify disagreements. A 44-link public statement index gave two acquired investigation pages and retries on the other links timed out or returned errors. The December 2002 aggregate statement had been acquired separately. [Mission statement index](https://peaceinsrilanka.lk/negotiations/monitoring-mission)

Retrieved the CMAP methodology and map interface. The public event feed returned HTTP 503 in two URL tests and yielded no records. The methodology describes a case-level date range and narrative details selected for their gravity. Even with access to that feed, occurrence times and representativeness would need checking. [CMAP map](https://ipisresearch.be/mapping/webmapping/piac/srilankamapping/) · [Methodology, sections III and V](https://ipisresearch.be/mapping/webmapping/lka/context_documents/CMAP_methodology.pdf)

## Requests ready for authorization

- **Sri Lanka, Norwegian Ministry of Foreign Affairs.** Request routing under paragraph 2(d) of the SLMM archive protocol. Ask for the IMS and pre-July 2006 District Office schemas and a de-identified extract or sample of incident and complaint records showing occurrence date/time, receipt date/time, actors, place, action type, harm, finding and observation status. Ask how to request permission to use and share an approved extract. [Ministry contact](https://www.regjeringen.no/en/dep/ud/contact/id841/) · [Protocol](https://lagen.nu/so/2009%3A21)
- **Colombia, Banco de Datos del CINEP, `bancodedatos@cinep.org.co`.** Request a research export of public case IDs, event dates, municipality, alleged responsible party, case category and redacted narrative fields for a common study window. Ask for metadata on duplicate and related cases and reuse terms. [CINEP case interface](https://base.nocheyniebla.org/casos)

**Status, December 6, 2026.** Neither request has been sent, so the 30-day clock in rule 4 has not started for Sri Lanka or Colombia. The NARA INCDA request is withdrawn because the files are publicly downloadable. Final texts are in [next-steps/02-access-requests.md](../../next-steps/02-access-requests.md). Both requests are separate from the earlier approved MM&V request.

## Reproduce the timing screen

The [aggregate audit](../../audits/priority-timing-audit.json) includes source counts and hashes. SIVeL screening uses `lxml` and the 17 saved HTML pages. Raw documents are in the cloud source directory.

```sh
python scripts/audit_priority_timing.py \
  ../deterrence-tidy/vietnam-tidy-incidents.csv.gz \
  ../deterrence-subdaily-sources/colombia \
  --sivel-january ../deterrence-subdaily-sources/colombia/sivel/jan-2002
```
