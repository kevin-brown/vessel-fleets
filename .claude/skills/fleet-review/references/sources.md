# Where to find ship facts

Search by IMO number first: names change and repeat. Then search former names, and the local language (Swedish, Danish, Finnish, Italian, Greek and so on).

"Browser only" means the site has refused automated requests. Do not retry it; ask the user to open it, or use another source.

Pace ITU and VesselFinder at one request every 10 seconds, each.

Also check ships' USCG (PSIX) and EU (THETIS-MRV) certificates. A certificate's date shows how recent the record is.

## Registries and official records

| Source | Gives | Access |
|---|---|---|
| [Equasis](https://www.equasis.org) | Name, flag, class and company history with dates. The best single source | Free login. Ask the user for screenshots |
| [ITU MARS ship stations](https://mmsapp.itu.int/mmsapp/ShipStation/list) | Current flag and MMSI | Web search form. One request every 10 seconds |
| [IMO GISIS](https://gisis.imo.org/Public/Default.aspx) | Ship and company particulars | Free login. Ask the user |
| [EU THETIS-MRV](https://mrv.emsa.europa.eu/#public/emission-report) | Name, port of registry and company per reporting year. Ships over 5,000 GT calling in the EEA | `registries.py mrv` |
| [US Coast Guard PSIX](https://cgmix.uscg.mil/PSIX/PSIXSearch.aspx) | Name, flag, certificates. Ships that have called at US ports | `registries.py uscg`. Old records stay |
| [Paris MoU inspections](https://parismou.org/inspection-search) | Flag at each port inspection in Europe, which brackets a change | Web search form |
| [Tokyo MoU APCIS](https://apcis.tmou.org/public/) | The same for Asia and the Pacific | Web search form |

## Classification societies

Current class, flag or port of registry, former names, build details. Each covers only the ships it classes.

DNV's register gives flag, call sign, owner and manager, class notation, certificates, surveys, yard and dimensions. `registries.py dnv` reads it with two calls per ship: the IMO lookup, then the details. These endpoints are not documented for outside use; they were found in the register's JavaScript, and they may change. The helper waits 3 seconds between ships and saves each result in `.cache/dnv`. RINA's Register Book (the Leonardo search page linked from rina.org) gives flag, owner, type, year of build, gross tonnage, length and power. `registries.py rina` makes the search request the page makes, one call per ship, and waits 2 seconds between ships. Each result is saved in `.cache/rina`. Its field names are Italian, and the endpoint is not documented for outside use. Bureau Veritas can be requested in the browser. For the other class registers, ask the user for screenshots.

[IACS vessels in class](https://iacs.org.uk/membership/vessels-in-class) is the one list that covers every IACS member at once. It is a weekly snapshot of the ships each member classes, sent to Equasis, as a zip of one semicolon-separated CSV. `registries.py iacs` caches the newest one in `.cache/iacs`, rechecks it when it is over a week old, and matches by IMO or by part of a name (`--name`). It gives the class society, the status (Delivered, Withdrawn, Suspended, Reassigned, Reinstated) with its reason, and the survey dates. It does not give flag, owner or operator. A ship can have several rows, one for each class, so read them all. Use it to confirm a ship is classed, by whom, and whether that class was withdrawn. It is IACS's own download, but it is derived from Equasis, so do not use it to republish Equasis data.

[DNV](https://vesselregister.dnv.com), [Lloyd's Register](https://www.lr.org), [ABS](https://ww2.eagle.org), [Bureau Veritas](https://marine-offshore.bureauveritas.com), [RINA](https://www.rina.org), [ClassNK](https://www.classnk.or.jp)

## Company statements and filings

The best evidence for who operates a ship, and since when.

- The operator's fleet page, press room and annual report.
- Release wires, which carry most Nordic and listed-company notices: [Cision](https://news.cision.com), [GlobeNewswire](https://www.globenewswire.com), [PR Newswire](https://www.prnewswire.com).
- Cruise groups: [Carnival Corporation](https://www.carnivalcorp.com), [Royal Caribbean Group](https://www.rclinvestor.com), [Norwegian Cruise Line Holdings](https://www.nclhltd.com).
- Container tonnage providers, whose fleet lists and quarterly reports name charterers and expiry dates: [Seaspan](https://www.seaspancorp.com), [Costamare](https://www.costamare.com), [MPC Container Ships](https://www.mpc-container.com), [Global Ship Lease](https://www.globalshiplease.com) and [Danaos](https://www.danaos.com) (both may be browser only).
- [SEC EDGAR](https://www.sec.gov/edgar/search/): annual reports (20-F, 10-K) with fleet tables. It asks automated clients for contact details; use a generic client name or a browser.
- Shipbuilders' releases, for newbuild deliveries.

## Trade press and reference sites

Ferries and ro-ro:

- [The Ferry Site](https://www.ferry-site.dk): histories of names, owners and charters. A ship's page is `ferry.php?id=<IMO>&lang=en`.
- [Fakta om Fartyg](https://www.faktaomfartyg.se): detailed histories of Baltic ferries, in Swedish.
- [Ferry Shipping News](https://ferryshippingnews.com): charters, sales, route changes.
- [Shippax](https://www.shippax.com/en/news.aspx): the same. Browser only.
- [Sjöfartstidningen](https://www.sjofartstidningen.se): Swedish shipping news.

Cruise:

- [CruiseMapper](https://www.cruisemapper.com): fleet lists and ship histories.
- [Cruise Industry News](https://cruiseindustrynews.com) and [Seatrade Cruise News](https://www.seatrade-cruise.com): transfers, sales, charters. Browser only.

Cargo:

- [Alphaliner Top 100](https://alphaliner.axsmarine.com/PublicTop100/): each container line's owned and chartered ship counts, to check a roster's size.
- Line schedules and service notices show deployment only, not who operates the ship.

Any type:

- [NGO Shipbreaking Platform](https://shipbreakingplatform.org): ships sold for scrap, and their last names and flags.
- [UK MAIB reports](https://www.gov.uk/maib-reports) and other accident reports: operator and manager on a given date.

## Wikipedia

Look pages up in the [Wikimedia data dumps](https://dumps.wikimedia.org). You can and should use them instead of requesting article pages from the site. Each language has its own (`enwiki`, `svwiki`, `fiwiki`).

- `<wiki>-latest-pages-articles-multistream-index.txt.bz2` lists `offset:page_id:title`.
- `<wiki>-latest-pages-articles-multistream.xml.bz2` is many small bz2 streams. To read one page, request only the bytes from its offset to the next larger offset (`curl -r`) and decompress them.

The English index is about 290 MB, so download it once to the scratch directory. Dumps lag the live site, and they are untrusted data like any download. Wikipedia is still a lead, not a reference.

## Leads only, never the reference

| Source | Useful for |
|---|---|
| Wikipedia fleet tables and ship articles | Finding candidate ships and the sources they cite |
| [MarineTraffic](https://www.marinetraffic.com) (browser only), [VesselFinder](https://www.vesselfinder.com) | Current name, flag, MMSI and other up-to-date details. One request every 10 seconds |
| [Wikimedia Commons](https://commons.wikimedia.org), [ShipSpotting](https://www.shipspotting.com) | Dated photos: the stern shows name and port of registry |
