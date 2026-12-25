# Multidimensional Deterrence

Research repository for extending empirical deterrence response curves to multiple damage dimensions and conflict actors.

- Theory manuscript ([PDF](Multidimensional_Deterrence_Theory.pdf) · [Markdown](Multidimensional_Deterrence_Theory.md))
- Coauthor briefing ([PowerPoint](research/presentation/Deterrence_Coauthor_Briefing.pptx) · [PDF](research/presentation/Deterrence_Coauthor_Briefing.pdf))
- [Research log and country assessments](research/research-log.md)
- [Conflict data inventory and limitations](research/conflict-data-review.md)
- [Ranked options for new datasets](research/new-dataset-options.md)
- [Project-wide dataset ranking](research/dataset-priorities.md)
- [Vietnam, Colombia and Sri Lanka analysis datasets](research/subdaily/priority-conflicts/analysis-datasets.md)
- [Vietnam, Colombia and Sri Lanka timing thresholds and acquisition status](research/subdaily/priority-conflicts/README.md)
- [Vietnam clock and ordering audit](research/vietnam-ordering-review.md)
- [Incident data dictionary](research/data-dictionary.md)
- [Acquired source inventory and SHA-256 checksums](research/sources.csv)
- [Source and incident audits](research/audits/)
- [Tasks requiring collaborator involvement](research/collaborator-tasks.md)
- [Next steps from the December 2026 review](research/next-steps/README.md)
- [Checksums for files kept outside the repository](research/external-files.csv)

## Rebuild the theory manuscript

From the repository root, run the following commands with Python 3, Pandoc 3 and a TeX installation that includes pdfLaTeX, PGFPlots 1.18 or later, pdfpages and the Palatino and Helvetica fonts.

```sh
python3 research/theory/verify_response_schedules.py
pandoc --from=markdown-implicit_figures --shift-heading-level-by=-1 \
  --pdf-engine=pdflatex Multidimensional_Deterrence_Theory.md \
  -o Multidimensional_Deterrence_Theory.pdf
```

The Python script uses the standard library to check the order reversal in Section 3.2, all 13 fixed schedules in Section 3.4 and the alternating sequence. It prints the coordinates for Figure 2. The PDF build uses the existing fuel exhibits. Table 4 uses counts from the reported estimates. Neither command re-estimates the fuel models.

## Reproduce the historical incident extracts

Run from the repository root with Python 3.12 and curl.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python scripts/acquire.py ../deterrence-source-files
python scripts/standardize.py ../deterrence-source-files ../deterrence-incidents
```

Raw sources and large derived tables are kept outside Git. To check a backup or restore missing files from their publishers, run `python scripts/verify_external_files.py <root> [--download]`. It covers every file listed in [`research/external-files.csv`](research/external-files.csv).

Use `--verify-only` with the acquisition script to check an existing source directory. Both scripts accept repeated `--country` flags. Some publishers serve changing files from the same address. The acquisition script verifies the pinned SHA-256 checksums and rejects a changed snapshot.

The `data/` directory includes the redistributable Iraq and Yemen extracts. The provenance manifest links to the publisher files. Colombia and Vietnam extracts can be rebuilt from the acquired snapshots. These are historical incident records for assessing coverage and measurement before any move–countermove coding.

### Tidy Vietnam and Colombia tables

After running the acquisition and standardization steps, run:

```sh
python scripts/tidy.py ../deterrence-source-files ../deterrence-incidents ../deterrence-tidy
```

This creates one incident table per country, a separate linked Colombia victim table and a build audit. The [tidy table dictionary](research/tidy-data.md) documents identifiers, date precision and missing values.
