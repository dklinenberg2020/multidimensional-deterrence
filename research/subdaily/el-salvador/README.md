# El Salvador incident transcription

The [observation CSV](observations.csv) contains 188 page-linked records across 51 reported start dates, September 22, 1983 to March 13, 1984. It includes the operational narrative sections of CEDOC issue 4 (PDF pages 8–19), the March government-action table in issue 9 (pages 12–13), and selected event entries from other issues. The [source register](source-register.csv) lists preserved PDFs and checksums. CEDOC is the FPL/FMLN's contemporaneous publisher. Both sides appear in its reporting, which remains subject to the publisher's observation and selection. No record count here measures conflict-wide coverage.

## Observations and attack candidates

| Measure | Count |
| --- | ---: |
| All transcribed observations | 188 |
| Observations with an occurrence clock in the source | 64 |
| Occurrence clocks attributed to the FMLN | 42 |
| Occurrence clocks attributed to the Salvadoran armed forces | 17 |
| Reported attacks, ambushes, bombardments, counterfire and killings | 80 |
| Attack candidates with an occurrence clock | 24 |
| Place-days with separately clocked actions by both main parties, excluding flagged clocks | 4 |
| Place-days with separately clocked attack candidates by both main parties, excluding flagged clocks | 0 |

The [attack candidate CSV](attack-candidates.csv) uses the reported violent incident as its unit, following the project distinction between an attack and an action that can group multiple attacks. Some source records describe several locations or multiple incidents together. They remain linked to their source row and are unverified as discrete attacks. The screen excludes generic clashes, movements, air support without an explicit strike, and sabotage without a specified violent incident. Those observations remain in the main file. The files do not assign response pairs.

The four place-days are Nuevo Edén de San Juan on September 23, San Francisco Javier on November 15, Cruzadilla de San Juan on November 16, and Tierra Blanca on November 30. At Cruzadilla, the bulletin records an FMLN attack at 09:00, a government advance and combat at 14:00, and another FMLN assault at 14:30. The government clock marks the advance. The source does not separately date government fire. At Tierra Blanca the FMLN took the highway at 06:00 and reported traffic stopped. Government troops arrived at 08:00 and reinforcements at 12:00. These are local sequences in one reporting chain. [CEDOC issue 1, PDF p. 21](https://cedema.org/digital_items/8062) · [Issue 4, PDF pp. 16–19](https://cedema.org/digital_items/8805)

## Source checks

- **Anamorós, November 20, 1983.** CEDOC issue 4, PDF p. 18, places the start at 04:00, control of positions at 14:00, and reports 135 prisoners. A contemporaneous Salvadoran university account reports about 130 surrendered and a Colombian newspaper describes the assault beginning at dawn. A later UN report cites international press reporting of 135 surrendered soldiers being handed over to the ICRC. The sources support the event and the broad timing or surrender figures. The exact clocks still come from CEDOC. The press and UN accounts may share underlying reporting. [CEDOC issue 4](https://cedema.org/digital_items/8805) · [UCA account, PDF p. 1](https://www.uca.edu.sv/centro-documentacion-virtual/wp-content/uploads/2015/03/C10-c13-02-.pdf) · [UN report, PDF p. 43](https://digitallibrary.un.org/record/65139/files/E_CN.4_1984_25-ES.pdf#page=43) · [El Heraldo, PDF p. 11](https://biblioarchivo.bogota.gov.co/opac-tmpl/IMG_CINEP1/BB03-1983-4T-5.pdf#page=11)
- **Jucuapa and Nuevo Edén de San Juan, October 1983.** An October 4 UPI dispatch also reports attacks in these locations, drawing on military and civilian sources. It reports an attack on Jucuapa beginning late on October 3. CEDOC issue 2 places the takeover on October 4. The date descriptions concern potentially different phases and the records remain separate. [CEDOC issue 2, PDF p. 10](https://cedema.org/digital_items/8406) · [UPI, October 4](https://www.upi.com/Archives/1983/10/04/Leftist-guerrillas-stormed-six-towns-in-eastern-El-Salvador/8863434088000/)
- **Copapayo and surrounding villages, November 1983.** The bulletin gives November 3 and reports over 200 victims. A contemporaneous UPI report cites a November 4 date and several differing counts or scopes. A later restorative justice report dates the Copapayo events November 4–5. The transcription keeps CEDOC's stated date and description with a cross-source warning. [CEDOC issue 4, PDF p. 9](https://cedema.org/digital_items/8805) · [UPI, November 17](https://www.upi.com/Archives/1983/11/17/Six-foreign-journalists-said-Thursday-they-had-confirmed-a/6062437893200/) · [Restorative justice report, PDF p. 8](https://fundacionporlajusticia.org/wp-content/uploads/2022/02/100410-SENTENCIA-II-TRIBUNAL-Suchitoto.pdf#page=8)

## Data dictionary and reproduction

- `observation_id`, `source_id` and `pdf_pages` identify the manually transcribed source passage. PDF page numbers are one-based. IDs preserve the transcription order within an issue. Sort on date and clock only where those fields support ordering.
- `date_start` and `date_end` record source dates for actions or for multi-day observations. An empty end means no separate end date was assigned.
- `clock_start` and `clock_end` transcribe stated clocks without time zone conversion. `clock_role` distinguishes occurrence, observation of a state or damage, a boundary, a part of the day, and no clock. `clock_flag` marks an approximate clock and three clocks from the San Rafael Cedros narrative that require checking apparent ordering. Do not infer an overnight transition to resolve that sequence.
- `actor`, `recipient_or_target` and `place` retain the source-level attribution and geographic detail, with broad actor labels standardized for the principal parties. A semicolon can indicate multiple parties or targets. Some place fields name multiple locations. Exact place strings are used for the overlap audit. Empty fields represent unknowns.
- `dimension` marks reported human, physical, economic, access or coercion information. It can include harms reported for the wider engagement. The Spanish paraphrase `summary_es` retains such qualifiers and keeps unquantified effects unknown. Rows without a dimension cannot be treated as zero damage.
- `source_cited_by_cedoc` retains the government-action table's original press and broadcast references. These are citations inside a CEDOC compilation. The underlying news dispatches have yet to be retrieved for that table.

The source register gives the catalogue links for the scans. Read the page images alongside OCR and correct critical dates and clocks against the scan. OCR was used for discovery and the CSV is the reviewed transcription. To regenerate the attack candidates and aggregate counts from the repository root, run:

```sh
python scripts/audit_el_salvador_cedoc.py \
  research/subdaily/el-salvador/observations.csv \
  research/subdaily/el-salvador/attack-candidates.csv \
  > research/subdaily/el-salvador/audit.json
```

## Extending coverage

Preserved five additional FPL *Boletín Informativo Farabundo Martí* PDFs dated January 2–30, 1984 (44 pages), two Spanish-language UN reports covering 1983 and 1984, and the November 1983 UCA *Realidad Nacional* account. The weekly bulletins add a reporting stream from the same party, with overlapping events that will require linkage. The UN scans supply comparison material, including a competing government account of the September 1983 Tenancingo bombing. No national incident or hour-by-hour monitoring log has been acquired.

The most concrete later-war series is UCA's *Crónica del mes*. Three issues were acquired and spot-checked. The November–December 1989 issue juxtaposes COPREFA and Radio Venceremos claims on PDF pp. 5–6. The November–December 1990 issue gives a 22:20 attack start on November 28 on PDF p. 6, with many neighboring entries using dates, parts of the day or relative times. This establishes late-war availability of some explicit clocks. The full series and consistency of within-engagement timing have yet to be assessed. The UN Truth Commission recorded that COPREFA reported having press releases since January 1988. The FBIS *Daily Report: Latin America* covers 1974–1996 and is a route to original broadcasts, communiqués and news transmissions. It is available through some institutional libraries. The Museo de la Palabra y la Imagen and UT Austin also list 432 digitized Radio Venceremos audio files. The underlying times and surviving dates of any continuous run still need to be checked. The current data support several within-engagement reconstructions and fall short of the project’s multi-year scale and measurement targets. [UCA chronology, 1989](https://revistas.uca.edu.sv/eca/article/view/8238) · [UCA chronology, 1990](https://revistas.uca.edu.sv/index.php/eca/article/download/7520/7598/20835#page=6) · [UN Truth Commission, PDF p. 201](https://www.trialinternational.org/wp-content/uploads/2016/09/Truth-Commission-Report.pdf#page=201) · [FBIS collection guide](https://guides.lib.uw.edu/research/govpubs-quick-links/FBIS) · [Radio Venceremos archive](https://archives.lib.utexas.edu/repositories/5/resources/263)
