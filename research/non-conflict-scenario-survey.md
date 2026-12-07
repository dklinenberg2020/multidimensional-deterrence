# Non-conflict settings for multidimensional response curves

The [complete French fuel archive](non-conflict/france-fuel-history/README.md) covers 2007 through the December 2026 snapshot.

The [January 2024 French fuel pilot](non-conflict/france-fuel-january-2024/README.md) now provides a month of posted changes and provisional station turns for 113 geographically selected pairs.

Retail fuel pricing is the strongest economic setting in this screen. France makes a historical test possible with data already downloaded. Germany documents a longer-established historical change feed and requires archive access through its provider. Electricity is the strongest alternative for jointly observed price and quantity choices, subject to whether the records establish when an offer first changed. Sports offer a useful check on how the estimators behave with a known action sequence.

## Evidence and tradeoffs

| Setting | Observable moves and dimensions | Main empirical limitation |
| --- | --- | --- |
| French retail fuel | Station-level posted prices by fuel, update timestamps, locations, and recorded stockout intervals. A price change for one grade can be followed by a change on another at a nearby competitor. Price and stockout can enter separately, or the vector can consist of grade-specific price changes. | A station ID does not identify the pricing decision-maker. Separate chains, shared ownership and simultaneous company-wide updates need checking. Posted prices and availability do not measure sales volumes, lost profits, or why a product became unavailable. |
| German retail fuel | Tankerkönig documents a historical CSV archive of changes since 2014. Its station fields include brand and location. Common product prices provide multiple observable dimensions of a pricing move. | The provider describes its current historical access process. We reviewed the documentation and have yet to inspect a current archive export. Retail margins and customer volumes would require separate data. |
| Texas wholesale electricity | ERCOT's 60-day SCED releases provide generation-resource and other data underlying real-time dispatch. An offer can be represented by a price–quantity schedule, with cleared or dispatched output as a separate consequence. | SCED records can describe the offer visible when the market engine ran. Check whether they reveal actual revision times and which resources share decision control. Common demand, outages and grid constraints can make independent firms move together. |
| Football or tennis | StatsBomb publishes event data for selected football competitions. The Match Charting Project records stroke-by-stroke sequences for charted tennis matches. Map moves to the team or player and separate the action chosen from a point, shot or change in field position. | Game rules govern many opportunities to respond and the available event logs describe the recorded matches. A point or possession boundary means something different from voluntary nonresponse in a market. |
| Online marketplace repricing | Published Amazon research demonstrates the setting. A full feed would distinguish the seller, item, time, posted price, delivery terms and featured-offer status. | A periodically scraped visible offer can miss repricings, transient offers or changes in seller availability. No complete seller-level archive with observation coverage was verified in this survey. |

[French government open data and historical files](https://www.prix-carburants.gouv.fr/rubrique/opendata/) · [Tankerkönig history and schema](https://creativecommons.tankerkoenig.de/) · [ERCOT 60-Day SCED Disclosure Reports](https://www.ercot.com/mp/data-products/data-product-details?id=NP3-965-ER) · [StatsBomb open data](https://github.com/hudl/open-data) · [Tennis Match Charting Project](https://github.com/JeffSackmann/tennis_MatchChartingProject) · [Amazon marketplace study](https://doi.org/10.1145/2872427.2883089)

## French archive check

We downloaded the 2024 government ZIP and parsed the XML price and stockout elements for January 1–7, using their dates as recorded. The week yielded 77,395 price rows across 7,184 stations and 29,826 station-timestamp combinations. Of those combinations, 20,700 contain updates for multiple fuel grades. There were 634 stockout entries with a start date during the week, across 354 stations. These are source rows and within-station groups. Changes in posted values, common pricing control, meaningful local competitors, and complete reporting are still to be checked.

The inspected archive has 27,395,110 bytes and SHA-256 `8849cbd5403f78d093c7092966414cc07ed61fec90f4bc896eeb46185044c347`. Price elements have a station ID on the parent and fuel, value and update time on the record. Stockout elements carry fuel, start and end fields. The source snapshot also includes station locations, opening hours and service fields. [2024 ZIP](https://donnees.roulez-eco.fr/opendata/annee/2024)

## First empirical test

Use one month in a set of small local markets with identified independent pricing decision-makers. Remove republications of unchanged prices and organize genuine same-station, same-clock changes into a vector. Detect synchronized chain-wide changes before counting rival actions. Preserve ties and use explicit opening and observed feed coverage to define eligible response opportunities.

Compare within-fuel and cross-fuel responses and check overlap with stockouts before treating availability as a response dimension. For a model of economic harm, establish a quantity or margin measure separately. Common wholesale, demand, and time-of-day shocks must be addressed before interpreting a sequence as strategic response. Use the observed frequency of repricing and the coverage diagnostics to select and test market-specific time windows. The conflict benchmark's two-hour rule can be a sensitivity check. It has no assumed economic interpretation here.

## Multilingual expansion

The original-language search produced a stronger economic candidate and a nonmarket setting with directly observable reversals.

### Iberian electricity orders

Downloaded OMIE's January 2024 continuous intraday order archive. The ZIP has 31 daily files and **1,110,804 submitted-order records**, 585,823 marked sale and 524,981 marked purchase. Every counted row has a contract, bidding zone, agent code, unit code, price, quantity, side, and submission time to the second. The month contains 111 distinct agent codes, 662 unit codes, and two bidding zones. The header also distinguishes the report issue time from the actual submission field.

Grouping by delivery contract, bidding zone and buy/sell side gives 3,043 groups. Of these, 608 have exactly two observed agent codes in the file. That count establishes a tractable set for auditing pairwise activity. The codes can share ownership, compete with agents in connected zones, and differ from the orders visible to traders at the time. There are 41,100 contract–zone–side–second groups containing more than one agent, so time ties matter. Sort by submission time and preserve ties. File order alone can invert chronology.

One research question is whether a cheaper rival offer elicits a price change, a quantity adjustment, or both. Rival suppliers compete on the same side of the book. Buy and sell orders can instead be paired to study bargaining around the spread, with a different interpretation. Before defining nonresponse, check which orders entered the visible book, cancellations, market opening and closing, execution terms, and who controls the codes. The public archive describes orders sent to XBID and does not establish complete book visibility. Scheduled delivery and common market shocks can generate parallel changes.

The ZIP has 8,894,463 bytes and SHA-256 `0a77bbd77ef7ae46ff5b059802d72efd2852f7e2eff829823b6a0cb668610780`. A local copy is at `deterrence-follow-up/non-conflict/omie-orders-2024-01.zip`. Counts use the date-bearing semicolon-delimited records following each file's header. [OMIE Spanish file directory](https://www.omie.es/es/file-access-list) · [January 2024 ZIP](https://www.omie.es/es/file-download?parents=orders&filename=orders_202401.zip)

### Wikipedia edit disputes

The same 2022 World Cup article was screened in nine languages from December 14–20, 2022. The revision API returned **1,020 visible revisions with timestamps**. Sixty-four returned to an earlier content hash within the window, excluding consecutive identical hashes. Those are exact-content restorations, which can also come from corrections, moderation, or self-reverts. They are not a count of disputes.

| Edition | Visible revisions | Exact-content restorations |
| --- | ---: | ---: |
| Arabic | 70 | 2 |
| Chinese | 160 | 10 |
| Indonesian | 41 | 2 |
| Japanese | 87 | 3 |
| Korean | 73 | 0 |
| Portuguese | 116 | 10 |
| Russian | 121 | 7 |
| Spanish | 283 | 24 |
| Turkish | 69 | 6 |

A research design could track reversals over specific claims or sections, measuring how much text or sourcing is restored and how long a version remains visible. Additions and removals of similar length require actual diffs. Treat page protections and administrative interventions separately. Editors can have multiple accounts or edit without an account, and time between edits does not establish that an opponent saw an edit or was available. Major public events also induce unrelated edits across editions. The comparison uses page-local UTC revision time and within-page content hashes. No account identifiers were retained. [MediaWiki revision API](https://www.mediawiki.org/wiki/API:Revisions) · [Arabic article history](https://ar.wikipedia.org/w/index.php?title=%D9%83%D8%A3%D8%B3_%D8%A7%D9%84%D8%B9%D8%A7%D9%84%D9%85_2022&action=history) · [Spanish article history](https://es.wikipedia.org/w/index.php?title=Copa_Mundial_de_F%C3%BAtbol_de_2022&action=history)

### Other source checks

- **Brazilian electronic reverse auctions.** A Portuguese-language Comprasnet search returned 71 Federal District electronic auction references for November 13–17, 2023. Five attempted minutes downloads led to human-verification prompts, so the bid sequences remain unverified. The open procurement API indexes tenders, items and award results. The inspected specification did not expose the successive bids. The candidate question is how bidders undercut and exit, or whether supplier concessions shift between price and other terms when the auction permits such changes. [Public minutes index](https://www.comprasnet.gov.br/livre/Pregao/ata0.asp) · [Brazilian procurement open-data API](https://dadosabertos.compras.gov.br/swagger-ui/index.html)
- **Japanese shogi.** Japanese tournament and game-record pages expose player identities and game records. Two professional game pages reported total clock use, and the record format supports per-move elapsed time. That timing field was not verified for a substantial game collection. Piece losses, board position and clock pressure give observable or computable outcomes. Turn order is imposed by the rules. [Shogi Association game-record guidelines](https://www.shogi.or.jp/kifuguideline/) · [Japanese shogi archive](https://shogidb2.com/) · [CSA record format](https://www.computer-shogi.org/protocol/record_v22.html)
- **Power-market alternatives.** Japanese JEPX, Korean KPX, the Polish TGE and the Italian GME public displays were checked in their original languages. The checks found spot-market series, bid-volume statistics, or market results. No comparable trader-coded revision history was acquired from these pages. [JEPX](https://www.jepx.jp/electricpower/market-data/spot/) · [KPX](https://epsis.kpx.or.kr/epsisnew/) · [TGE](https://tge.pl/energia-elektryczna-rdn) · [GME](https://www.mercatoelettrico.org/)
- **Chinese judicial auctions.** Checked the Mandarin Alibaba judicial-auction portal. The endpoint could not be reached from the workspace. Bid histories, timestamp availability and bidder continuity remain unverified. [Judicial auction portal](https://sf.taobao.com/)
