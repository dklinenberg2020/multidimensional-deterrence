# 1. Preserve the out-of-repository workspace

**Problem.** Raw publisher files, archival scans, OCR queues and the main analysis tables live only in an earlier cloud workspace (`/workspace/deterrence-source-files`, `deterrence-incidents`, `deterrence-tidy`, `deterrence-subdaily-sources`). That workspace was not reachable from the December 6, 2026 session. Cloud containers are temporary. Checksums let you verify a copy but cannot bring back a lost file. Hand-made intermediate outputs, such as OCR review queues and saved SIVeL HTML pages, cannot be rebuilt by script.

**Done on December 6, 2026**

- [`external-files.csv`](../external-files.csv) lists all 111 raw files that have a committed SHA-256 checksum. It merges the scattered registers, the INCDA build hashes and the Afghan War Diary hash. Rebuild it with `python scripts/build_external_manifest.py`.
- `scripts/verify_external_files.py ROOT` finds manifest files anywhere under `ROOT` by checksum. `--download` re-fetches missing files from the recorded URLs and keeps a file only if its checksum still matches. `--report out.csv` writes the status of each file.
- A restore test from an empty directory ran in this session. 80 of 111 files were restored with matching checksums. **CNMH has replaced all eight Colombia workbooks**, so the Colombia snapshot behind every Colombia count here exists only in the earlier workspace or a backup. Recovering it is the most urgent item. See [restore-test-2026-12-06.md](restore-test-2026-12-06.md).

**To do (project lead)**

1. If the earlier workspace still exists, copy all four `deterrence-*` directories to durable private storage, such as a cloud bucket, a university drive or Google Drive. Then run `python scripts/verify_external_files.py <copy>` and commit the report.
2. If the workspace is gone, run the verifier with `--download` into the new store. Then rebuild the derived tables with the documented commands: `standardize.py`, `tidy.py`, `build_vietnam_full_tidy.py`, `build_priority_datasets.py` and `build_vietnam_incda.py`. Compare the rebuilt row counts with the committed audit JSON files.
3. Files that cannot be re-downloaded are lost unless a copy turns up. The restore report lists them. Note each one in its source register.
4. Add these items, which currently have no checksum: saved CINEP SIVeL pages (2002–2005), CINEP PDFs, Cyprus and Yemen UN PDFs, the Bojayá, Mitú and Defensoría PDFs, the Mwatana pages, the Sarajevo UN chronology HTML and the Afghan War Diary archive file name. List them in a register and rebuild the manifest. The `archive-requests/SHA256SUMS` file mentioned in `subdaily/yemen-colombia/archive-acquisition.md` can be appended directly.
5. Record the durable storage location (not credentials) in `research/conflict-data-review.md`, replacing the `/workspace` paths.
