# Restore test, December 6, 2026

From an empty directory, `scripts/verify_external_files.py --download` tried to re-fetch every file in [`external-files.csv`](../external-files.csv) from its recorded URL and kept a file only if its SHA-256 checksum matched. The status of each file is in [restore-test-2026-12-06.csv](restore-test-2026-12-06.csv).

| Outcome | Files | What it means |
| --- | ---: | --- |
| Restored with matching checksum | 80 | 19 of 29 files in `sources.csv` (all VietnamWarData releases and guides, Iraq and Yemen); all 37 Vietnam 1969 journal and division PDFs; 6 of 19 El Salvador comparison sources from UN and UCA; 18 of 21 Sarajevo files |
| Publisher file has changed | 12 | **All eight CNMH Colombia case and victim workbooks** (for example, `casos-acciones-belicas.xlsx` is now 6,358,110 bytes against 6,313,750 pinned), the CNMH methodology page, the NARA finding-aid page, and two Sarajevo web files |
| No direct file URL recorded | 18 | 13 El Salvador CEDOC and CEDEMA PDFs, whose register records CEDEMA item pages; the 4 INCDA tables, recorded against the NARA series page; and the Afghan War Diary archive |
| Download refused | 1 | `sarajevo-serbian-studies.download` returned HTTP 403 |

## Consequences

- The eight publisher downloads in this run differed from the pinned CNMH files. A separate check located all eight original workbooks in the current workspace and matched their hashes. Use those copies to reproduce the existing Colombia results.
- The original drill lacked direct URLs for the El Salvador PDFs and INCDA tables. The current manifest adds the direct INCDA table URLs. El Salvador item pages remain documented in the source register.
- The changed HTML pages are documentation. Their content should be re-checked, but nothing is built from them.
- The current manifest adds the exact Afghan War Diary filename and download URL.

Downloads used the session's network proxy. A file that failed from here may work from another network.
