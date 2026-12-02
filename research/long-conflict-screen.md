# Longer conflicts with within-day records

## Afghanistan, 2004–2009

Acquired the original public release of the Afghan War Diary as a 7z archive, verified the publisher's SHA-1 `d6b82f955a7beb9589f92e9487c74669d1912a34`, and parsed the headerless CSV. The archive's SHA-256 is `3d0655b173ea99ccb90c56aff8c344e0336d851101f3068d011344b193737402`. There are **76,911 unique report keys** with dates from January 1, 2004 through December 31, 2009 and records on 2,185 distinct dates. Reporting intensity changes substantially across years. Raw sources are preserved outside Git. [Release and checksum](https://wikileaks.org/wiki/Afghan_War_Diary,_2004-2010) · [Archive copy](https://archive.org/details/WikileaksWarDiaryCsv)

| Source label | Report rows | Rows outside the 00:00 minute | Narrow attack-category rows outside the 00:00 minute | Rows with a positive structured killed or wounded count |
| --- | ---: | ---: | ---: | ---: |
| Enemy Action | 27,078 | 26,449 | 24,011 | 4,931 |
| Friendly Action | 13,734 | 13,238 | 1,779 | 2,895 |

These are report counts. The narrow screen includes the original categories Attack, Ambush, Direct Fire and Indirect Fire, case-insensitively. It excludes possible attack-bearing categories such as air support and explosive hazards at this stage. Broad categories also contain medical evacuation, weapons-cache responses, patrols and other actions. Unique report keys do not establish unique events. A single narrative may contain both parties' actions, multiple phases of one event, or a preliminary description later revised. Coalition reporting captures actions by opposing forces and is likely to miss events outside coalition observation.

A reproducible exploratory read selected four non-midnight, narrow-category reports per source label and year for 2007–2009 using Python's `random.Random(1202)`, with the source's row order within each stratum and Enemy Action first each year. For example, CSV record 44,071 on October 5, 2008 gives **12:13Z incoming fire and 12:16Z return fire**, while the structured date is 12:18:37. In another example, record 55,285 gives 04:11Z as event opening and 04:12Z for incoming fire. The structured field alone therefore cannot order all actions. A number of structured times agree with narrative clocks for reports or contact, and some narratives switch between clock conventions. Preserve original time notation, identify the function of each clock, and establish the event date and time zone before comparing timestamps. A midnight minute or difference from a year embedded in a tracking number is a review flag. Neither establishes that a timestamp is wrong. Earlier years show especially frequent tracking-prefix disagreements.

The numeric human-damage fields can serve as starting points for validation. Narratives include selected physical damage and nonlethal actions. The 2008 UNAMA report describes independent recording of civilian casualties, infrastructure damage and humanitarian access, and says a new electronic database was introduced in January 2009. Whether an incident-level export with dates and places can be obtained remains open. Systematic mobility and economic-damage measurement also remains open. [UNAMA reports and methods](https://unama.unmissions.org/en/reports-on-the-protection-of-civilians-in-armed-conflict)

Run the [audit script](../scripts/audit_afghan_war_diary.py) on the unpacked CSV. It reports only aggregates, with [results by year](audits/afghan-war-diary-screen.json).

## El Salvador, Civil War

Acquired eight original Spanish-language CEDOC bulletins from the FPL/FMLN for campaigns between late 1983 and March 1984, totaling 152 PDF pages. This is a party source. Its reports cover both sides' actions but their claims and coverage need corroboration. The issue numbers with scans acquired are [1](https://cedema.org/digital_items/8062), [2](https://cedema.org/digital_items/8406), [3](https://cedema.org/digital_items/9397), [4](https://cedema.org/digital_items/8805), [5](https://cedema.org/digital_items/8473), [6](https://cedema.org/digital_items/8517), [7](https://cedema.org/digital_items/9910) and [9](https://cedema.org/digital_items/8549). The acquisition gaps and span outside these months remain unverified.

- Issue 4, PDF page 16, reports FMLN seizure of a stretch of road at **05:00** on November 15, 1983, arrival of a government patrol and fighting at **07:00**, and arrival of additional government troops at **09:00**. It also reports continued road control, casualties, and a later government movement.
- Issue 4, PDF page 9, reports damage to a substation and railway bridge and sabotage of five transformers on October 30. Its reported attack and helicopter clocks require close review before imposing a reaction order.
- Issue 9, PDF pages 12–13, lists government air and ground actions with date, place, outcome and source columns. The government-action table uses dates, with separate hour fields absent. Event narratives and tables should be audited separately.

The [U.S. government document collection](https://nsarchive2.gwu.edu/nsa/publications/elsalvador/elsalvador.html) gives a potential independent source in the same period. The [UN truth commission report](https://www.trialinternational.org/wp-content/uploads/2016/09/Truth-Commission-Report.pdf#page=201) describes important gaps in the government records it requested. The documented time span of the acquired bulletins is much shorter than the civil war.

## Korea, 1950–1953

Reviewed digitized text of the 1st Battalion, 5th Marines diaries. The March 1951 diary supplies within-day combat clocks alongside training, orders and patrol movements. Public copies of consecutive monthly diaries for one battalion establish a narrow window. At broader scale, an Army Heritage bibliography lists Far East Command G-3 Operations Reports **No. 205–921**, January 1951–December 1952, and joint daily situation reports through August 1953. The underlying full run remains outstanding. The sample has yet to show routinely separated opposing-fire times or systematic civilian mobility and damage. [March diary](https://thekwe.org/topics/reports/historical/historymar51.pdf) · [Army Heritage bibliography, p. 8](https://www.armyheritage.org/wp-content/uploads/ref-bibs/subjects/Korean%20War/Korean%20War%20Overview.pdf#page=8) · [Korean military archive example](https://archives.imhc.mil.kr/search/detail?archvSeq=1000004828)

## Decision

Afghanistan is the first candidate to validate in depth because the primary release already has multi-year scale and some separately timed actions by both sides within the same engagement. Audit comparable districts and seasons to find recurring occurrence clocks for both sides, independently measured damage and checks on reporting asymmetry. El Salvador is the strongest new archival lead for infrastructure and road access. Give priority to establishing a longer series of timestamped issue narratives and a source that can independently check their claims. Korea remains a candidate if a sustained run of journals becomes accessible. Cyprus remains useful as a short comparison case with a common observer.
