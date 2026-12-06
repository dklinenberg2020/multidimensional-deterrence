# 1. Preserve the out-of-repository workspace

The original files are available in the current cloud workspace. The publisher restore drill tested an empty directory separately. It recovered 80 of the 111 entries then tracked and returned different bytes for the eight Colombia workbooks. The current copies of all eight workbooks match their pinned hashes. [Publisher restore drill](restore-test-2026-12-06.md)

The expanded [checksum manifest](../external-files.csv) includes the original UNFICYP scan, NARA documentation and both INCDA file formats, and BAPP and UN archive PDFs. It tracks selected restoration inputs. Saved CINEP pages, several other original documents, and many derived tables require a separate inventory before a complete workspace backup can be verified.

Run `python scripts/verify_external_files.py ROOT` to find matching files under a workspace or backup root. `--download` restores only files with matching hashes and preserves occupied destinations. `--report out.csv` records each status. Rebuild the manifest with `python scripts/build_external_manifest.py`.

The eight original CNMH workbooks have been packaged with a checksum list for private backup. The project lead must identify a durable private destination for the bundle and the remaining workspace files.
