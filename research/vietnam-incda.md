# Vietnam post-ceasefire incidents, 1973–1975

Retrieved all four publicly posted NARA INCDA data tables in both fixed-length and comma-delimited form, the electronic record layout, the Technical Specifications Summary, and the 49-page documentation PDF available on the file-unit pages. NARA's reference finding aid lists 56 pages of technical documentation. The three online documentation objects include the layouts and code tables used here. The downloadable tables are NARA's ASCII conversions of the agency's NIPS data. [NARA series 601815](https://catalog.archives.gov/id/601815) · [Technical Specifications Summary](https://catalog.archives.gov/medialz/electronic-records/rg-218/INCDA/INCDA_TSS225.pdf) · [Documentation and original code tables](https://catalog.archives.gov/medialz/electronic-records/rg-218/INCDA/225.1DP.pdf) · [Electronic layout](https://catalog.archives.gov/medialz/electronic-records/rg-218/INCDA/INCDA.AR.LAY.HTML)

| NARA file unit | Source rows | Distinct linked incident IDs |
|---|---:|---:|
| [Incident information](https://catalog.archives.gov/id/2569432) | 21,489 | 21,489 |
| [Damage assessments](https://catalog.archives.gov/id/2569433) | 24,395 | 16,242 |
| [Friendly force identification and ammunition received](https://catalog.archives.gov/id/2569435) | 12,001 | 11,904 |
| [Source messages](https://catalog.archives.gov/id/2569436) | 21,394 | 21,334 |

The main table has at least one record on each of the 816 dates from January 26, 1973 through April 21, 1975. The underlying source is South Vietnamese commanders' field reporting transmitted through the U.S. Defense Attaché Office. NARA describes its use to track North Vietnamese and Viet Cong ceasefire violations. Daily record presence does not establish complete observation. The main table includes multi-incident reports, whose stated counts are preserved in `NOINC`. The periodic tables describe damage, participating forces and messages at a different level. The build joins by incident date and the original incident sequence, with no orphan records. The message date-time group remains separate from the incident start and termination.

## Timing and attack screen

`ITIME` is documented as incident initiation in HHMM form. The source clock is preserved without a time-zone conversion. The conservative screen flags `0000`, `0001`, `1201`, and `1601` as unusually common or boundary values, keeps `2400` as a boundary, and flags malformed and missing clocks. Those choices leave 13,183 main rows with a screened minute clock. Every row and every original clock value remains in the tidy tables. The screen does not infer that flagged values are all erroneous.

The attack candidate file requires `NOINC=1` and an explicit violent action code from the original ACTAB table. It includes attack, attack by fire, ambush, assassination, ground attack, air attack, ground-to-air attack and sapper attack. It contains 12,454 rows, of which 12,057 have screened minute clocks. The side counts below further require the initiator and attacked force to be coded on opposite sides. Enemy and Friendly are source labels. The analysis also groups identified allied government and security forces under Friendly. Unmapped codes retain their source values.

| Year | All main rows | Screened enemy-initiated attack candidates against the other side | Screened friendly-initiated attack candidates against the other side |
|---|---:|---:|---:|
| 1973 | 7,650 | 4,186 | 12 |
| 1974 | 10,577 | 5,529 | 390 |
| 1975 through April 21 | 3,262 | 1,668 | 200 |

Ten days at exact matching coded coordinates show qualifying attacks from both sides. One pair has consecutive, untied starts within 30 minutes at the same coded coordinate. This exact-coordinate check measures overlap under a strict location match. Nearby coordinates, causal response, and completeness remain untested. The strong reporting imbalance and patterned timings remain material limitations. [Build audit](audits/vietnam-incda.json)

## Damage and reproduction

Positive counts for personnel losses occur on 15,783 linked incident IDs. The original bridge and house codes yield 183 and 15 linked incident IDs, respectively. Counts refer to records with positive destroyed, damaged, or captured/missing values for those codes. They do not measure distinct structures or economy-wide damage. Missing damage records are left missing. The output preserves the loss code and all quantity fields, including original zeros and unrecognized codes. Decoding covers the incident category, action type, initiating and attacked force, and documented loss types. Remaining source codes are retained with their definitions available in the NARA documentation.

Both download formats were checked row by row. In the force table, 15 unescaped embedded commas produce extra CSV fields. The fixed-width files preserve those records and agree field for field with the remaining well-formed rows across all four tables. Source hashes for the four build inputs are in the audit. The tidy exports keep each table's original fields, raw file row number and incident ID. Periodic tables remain separate so joining multiple child tables cannot multiply records.

```sh
python scripts/build_vietnam_incda.py path/to/raw-incda path/to/tidy-output
```
