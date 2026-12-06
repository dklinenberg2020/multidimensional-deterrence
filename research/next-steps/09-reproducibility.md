# 9. Reproducibility hardening

1. **Tests.** Add `tests/` with pytest checks that re-run each audit script whose inputs are committed and compare the output with the committed JSON. For example, `audit_el_salvador_cedoc.py` on the committed CSVs reproduced `el-salvador/audit.json` exactly on December 6, 2026. Add schema checks for the hand-coded CSVs: required columns, date and clock formats, controlled values.
2. **CI.** Add a GitHub Actions workflow that runs those tests and `build_external_manifest.py`, and fails if `external-files.csv` changes without being committed.
3. **Single entry point.** Add a `Makefile` or `scripts/rebuild_all.sh` that runs acquisition, standardization, tidy and analysis builds in order from a `DATA_ROOT`.
4. **Environment.** Pin a lock file and record the Python version. Note any system tools used: curl, `pdftotext`, Tesseract, 7z.
5. **Link checks.** Check periodically that the URLs in `external-files.csv` are still live, and archive at-risk pages with the Internet Archive or Perma.cc.
