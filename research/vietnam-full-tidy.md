# Vietnam tidy files with all source rows

| CSV | Rows | Unit |
| --- | ---: | --- |
| `vietnam-all-records-tidy.csv` | 526,298 | One VNDBA reporting record or one CONGA reporting detail row with common column names |
| `vietnam-vndba-all-rows.csv` | 365,015 | Full VNDBA release, including all 108 original columns |
| `vietnam-conga-all-rows.csv` | 161,283 | Full CONGA release, including all 46 original columns |
| `vietnam-ground-master-all-rows.csv` | 638,760 | Full ground-combat master release, including all 43 original columns |

The combined CSV covers the full VNDBA and CONGA releases. It retains records with missing or ambiguous clocks, broad operations, aggregate reports, repeated mission keys, and all reported dates and regions. It applies no attack classifications or sample filters. The ground master is a separate table because it incorporates VNDBA and other ground reporting series. Stacking it onto the combined CSV would repeat some underlying observations.

`source_row_id` is unique within each release and is formed from the release name and the 1-based row position. Join the combined CSV to either complete source table on this key. `source_record_id` retains the ground report number or the naval mission control key, and can repeat. Naval rows may contain ordnance, aircraft, or loss detail for a shared mission. Keep the mission key when examining them, and avoid summing repeated mission-level counts across those rows. In the complete source exports, the only added columns are the row key and row position.

`reported_date` is the ground incident start date or the naval mission firing date, as indicated by `date_role`. The start and end clock strings are retained. The display clocks standardize time notation where the raw value can be parsed. The naval source's start and end day-of-month fields remain separate from the mission date. Clock standardization preserves UTC for naval firing and an unspecified clock basis for VNDBA. It does not align time zones or resolve mismatches. The source-specific CSVs preserve the original field names and allow inspection of details outside the combined view.

The combined view keeps the source's casualty counts with an explicit scope. On naval records, friendly casualty counts concern the firing ship, and opposing casualty counts may be attached to a loss detail. Treat blank values as missing and source-reported zeros as recorded zeros.

The files were built from VietnamWarData v1.0.0. The input SHA-256 hashes and exact row counts are in the [build audit](audits/vietnam-full-tidy.json). [VietnamWarData releases](https://github.com/gl-smith/VietnamWarData/releases/tag/v1.0.0)

```sh
python scripts/build_vietnam_full_tidy.py \
  ../deterrence-source-files/vietnam \
  ../deterrence-dataset-handoff/vietnam-full-tidy
```
