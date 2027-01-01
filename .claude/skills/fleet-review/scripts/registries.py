#!/usr/bin/env python3
"""Look ships up in the public registries that can be queried automatically.

    uv run python .claude/skills/fleet-review/scripts/registries.py uscg IMO...
    uv run --with openpyxl python .claude/skills/fleet-review/scripts/registries.py \\
        mrv --dir SCRATCH/mrv IMO...
    uv run python .claude/skills/fleet-review/scripts/registries.py \\
        iacs [--name TEXT] [--refresh] [IMO...]

uscg  US Coast Guard PSIX: name, flag and newest certificate date. Only covers
      ships that have called at US ports, and old records are never cleared, so
      check the date before citing one.
mrv   EU THETIS-MRV emission reports: name, port of registry and company for each
      reporting year. Only covers ships over 5,000 GT calling at EEA ports.
      Downloads are kept in --dir (use a scratch directory).
iacs  IACS vessels-in-class snapshot (Equasis data sent by IACS members): class
      society, status and survey dates. Matches by IMO or by name. Covers only
      ships classed by an IACS member, and carries no flag, owner or operator.
      The newest weekly snapshot is cached in .cache/iacs and refreshed when it
      is over a week old. A ship can have several rows, one per class.
dnv   DNV Vessel Register: flag, call sign, owner and manager, class notation,
      certificates, surveys, yard, and dimensions. Two calls per ship: the IMO
      lookup gives DNV's vessel id, then the details. The endpoints are not
      documented for outside use; they were found in the register's JavaScript.
      Waits 3 seconds between ships, and each result is kept in .cache/dnv/<IMO>.json
      (a ship not in the register is kept too). --refresh fetches again.
rina  RINA Register Book (leonardoinfo.com): flag, owner, type, year of build,
      gross tonnage, length and power. One call per ship with the page's own
      search request. Waits 2 seconds between ships, and each result is kept in
      .cache/rina/<IMO>.json. Field names are Italian in the source.
"""

import argparse
import csv
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
import warnings
import zipfile
from pathlib import Path

UA = "fleet-review/1.0 (generic research client)"
PSIX = "https://cgmix.uscg.mil/xml/PSIXData.asmx"
PSIX_PAGE = "https://cgmix.uscg.mil/PSIX/PSIXSearch.aspx"
MRV = "https://mrv.emsa.europa.eu/api/public-emission-report"
MRV_PAGE = "https://mrv.emsa.europa.eu/#public/emission-report"


def fetch(url, data=None, headers=None, tries=3):
    for attempt in range(tries):
        try:
            request = urllib.request.Request(url, data=data,
                                             headers={"User-Agent": UA, **(headers or {})})
            with urllib.request.urlopen(request, timeout=180) as response:
                return response.read()
        except OSError:
            if attempt == tries - 1:
                raise
            time.sleep(10 * (attempt + 1))


def psix(operation, fields, row):
    body = "".join(f"<{k}>{v}</{k}>" for k, v in fields)
    envelope = ('<?xml version="1.0" encoding="utf-8"?>'
                '<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/"><soap:Body>'
                f'<{operation} xmlns="https://cgmix.uscg.mil">{body}</{operation}>'
                "</soap:Body></soap:Envelope>")
    reply = fetch(PSIX, envelope.encode(), {
        "Content-Type": "text/xml; charset=utf-8",
        "SOAPAction": f'"https://cgmix.uscg.mil/{operation}"'})
    text = html.unescape(reply.decode(errors="replace"))
    time.sleep(1)
    return [dict(re.findall(r"<(\w+)>([^<]*)</\1>", block))
            for block in re.findall(rf"<{row}>(.*?)</{row}>", text, re.DOTALL)]


def uscg(args):
    for imo in args.imos:
        fields = [(k, imo if k == "VIN" else "") for k in
                  ("VesselID", "VesselName", "CallSign", "VIN", "HIN", "Flag", "Service",
                   "BuildYear")]
        ships = [s for s in psix("getVesselSummaryXMLString", fields, "VesselSummary")
                 if s.get("Identification") == imo]
        if not ships:
            print(f"{imo}: no USCG record")
        for ship in ships:
            documents = psix("getVesselDocumentsXMLString",
                             [("VesselID", ship.get("VesselId", ""))], "VesselDocuments")
            newest = max((d.get("IssueDtTm1", "")[:10] for d in documents), default="")
            name = ship.get("VesselName", "?")
            print(f"{imo}: {name} | flag {ship.get('CountryLookupName', '?')} | "
                  f"{ship.get('StatusLookupName', '?')} | newest certificate {newest or 'none'}")
            print(f'    reference: S854|"{PSIX_PAGE}"|S1476|en:"US Coast Guard PSIX vessel '
                  f'summary: {name} (IMO {imo})"')


def mrv(args):
    import openpyxl  # supplied by `uv run --with openpyxl`

    warnings.filterwarnings("ignore", module="openpyxl")

    folder = Path(args.dir)
    folder.mkdir(parents=True, exist_ok=True)
    listing = json.loads(fetch(f"{MRV}/downloadable-files"))["results"]
    latest = sorted(listing, key=lambda f: f["reportingPeriod"], reverse=True)[:args.years]
    wanted = set(args.imos)
    for entry in latest:
        year = entry["reportingPeriod"]
        path = folder / f"{year}-v{entry['version']}.xlsx"
        if not path.exists():
            part = path.with_suffix(".part")
            part.write_bytes(fetch(f"{MRV}/reporting-period-document/binary/{year}/{entry['version']}"))
            part.rename(path)
        published = entry["generationDate"][:10].split("-")[::-1]
        print(f'== {year}  reference: S854|"{MRV_PAGE}"|S1476|en:"{entry["fileName"]}"'
              f"|S577|+{'-'.join(published)}T00:00:00Z/11")
        for sheet in openpyxl.load_workbook(path, read_only=True).worksheets:
            header = None
            for number, row in enumerate(sheet.iter_rows(values_only=True)):
                if header is None:
                    cells = [re.sub(r"\s+", " ", str(c or "")).strip() for c in row]
                    if "IMO Number" in cells:
                        header = cells
                    elif number > 8:
                        break
                    continue
                imo = str(row[header.index("IMO Number")] or "").split(".")[0]
                if imo not in wanted:
                    continue
                companies = [i for i, h in enumerate(header) if h == "Name"]

                def cell(index, row=row):
                    return str(row[index] or "").strip() if index is not None else ""

                port = header.index("Port of Registry") if "Port of Registry" in header else None
                print(f"   {imo}: {cell(companies[0])} | port {cell(port) or '?'} | company "
                      f"{cell(companies[1] if len(companies) > 1 else None) or '?'} | {sheet.title}")


IACS_PAGE = "https://iacs.org.uk/membership/vessels-in-class"
IACS_CACHE = Path(__file__).resolve().parents[4] / ".cache" / "iacs"
IACS_MAX_AGE = 7 * 86400
IACS_LINK = re.compile(r'https://[^"\s<>]*?EquasisToIACS_(\d{8})_[^"\s<>/]*\.zip')


def iacs_latest(cache, refresh=False):
    """Return the newest cached snapshot CSV, checking IACS when it is missing or over a week old."""
    cache.mkdir(parents=True, exist_ok=True)
    cached = sorted(cache.glob("EquasisToIACS_*.csv"))
    if cached and not refresh and time.time() - cached[-1].stat().st_mtime < IACS_MAX_AGE:
        return cached[-1]
    page = fetch(IACS_PAGE).decode("utf-8", errors="replace").replace("\\u002F", "/")
    links = {m.group(1): m.group(0) for m in IACS_LINK.finditer(page)}
    if not links:
        sys.exit("No snapshot links on the IACS page; its layout may have changed.")
    date = max(links)
    target = cache / f"EquasisToIACS_{date}.csv"
    if not target.exists():
        archive = cache / f"EquasisToIACS_{date}.zip.part"
        archive.write_bytes(fetch(links[date]))
        with zipfile.ZipFile(archive) as zf:
            members = [i for i in zf.infolist()
                       if i.filename.lower().endswith(".csv") and "/" not in i.filename]
            if len(members) != 1:
                sys.exit(f"Expected one CSV in the IACS archive, found {len(members)}.")
            part = cache / f"EquasisToIACS_{date}.part"
            part.write_bytes(zf.read(members[0]))  # read into memory; never extracted to disk
        part.rename(target)
        archive.unlink()
        for old in cached:
            old.unlink()
    os.utime(target)  # records the check, so the next one waits a week
    return target


def iacs_key(name):
    """Normalise a ship name: drop IACS's trailing (dd/mm/yy), case and punctuation."""
    name = re.sub(r"\(\d{2}/\d{2}/\d{2}\)\s*$", "", name)
    return " ".join(re.sub(r"[^a-z0-9]+", " ", name.casefold()).split())


def iso_date(value):
    value = (value or "").strip()
    return f"{value[:4]}-{value[4:6]}-{value[6:8]}" if len(value) == 8 else "?"


def iacs(args):
    path = iacs_latest(Path(args.cache), args.refresh)
    snapshot = re.search(r"EquasisToIACS_(\d{8})", path.name).group(1)
    with path.open(newline="", encoding="utf-8", errors="replace") as handle:
        rows = list(csv.DictReader(handle, delimiter=";"))
    print(f"IACS snapshot {snapshot}: {len(rows)} class rows")
    wanted_imos = set(args.imos)
    wanted_names = [iacs_key(n) for n in args.name if iacs_key(n)]
    matches = [r for r in rows
               if r["IMO"].strip() in wanted_imos
               or any(n in iacs_key(r["SHIP NAME"]) for n in wanted_names)]
    for row in matches[:args.limit]:
        imo = row["IMO"].strip()
        name = row["SHIP NAME"].strip() or "(no name)"
        reason = f" ({row['REASON FOR THE STATUS']})" if row["REASON FOR THE STATUS"] else ""
        print(f"{imo}: {name} | class {row['CLASS']} | {row['STATUS']}{reason} | "
              f"survey {iso_date(row['DATE OF SURVEY'])}, next {iso_date(row['DATE OF NEXT SURVEY'])}, "
              f"status dated {iso_date(row['DATE OF LATEST STATUS'])}")
        print(f'    reference: S854|"{IACS_PAGE}"|S1476|en:"IACS vessels in class, Equasis snapshot '
              f'{snapshot}: {name} (IMO {imo})"')
    if len(matches) > args.limit:
        print(f"... {len(matches) - args.limit} more rows; narrow the --name")
    for imo in args.imos:
        if not any(r["IMO"].strip() == imo for r in matches):
            print(f"{imo}: not classed by an IACS member in this snapshot")


DNV_API = "https://vesselregister.dnv.com/vesselregister"
DNV_PAGE = "https://vesselregister.dnv.com"
DNV_CACHE = Path(__file__).resolve().parents[4] / ".cache" / "dnv"
DNV_PAUSE = 3


def dnv_get(url):
    """Return (status, body) for one request. Unlike fetch(), a 4xx answer is returned, not retried."""
    request = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as error:
        return error.code, error.read()


def dnv_record(imo, refresh):
    """Return the saved record for an IMO, fetching it first if needed (None: not in the register)."""
    path = DNV_CACHE / f"{imo}.json"
    if path.exists() and not refresh:
        return json.loads(path.read_text(encoding="utf-8")), False
    status, body = dnv_get(f"{DNV_API}/Vessel/imo/{imo}")
    record = {"imo": imo, "summary": None, "details": None}
    if status == 200:
        summary = json.loads(body)
        record["summary"] = summary
        status, body = dnv_get(f"{DNV_API}/VesselDetails?vesselId={summary['id']}")
        if status != 200:
            raise SystemExit(f"DNV details for {imo} returned HTTP {status}; nothing saved.")
        record["details"] = json.loads(body)
    elif status != 400:
        raise SystemExit(f"DNV lookup for {imo} returned HTTP {status}; nothing saved.")
    DNV_CACHE.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, indent=1), encoding="utf-8")
    return record, True


def dnv(args):
    for imo in args.imos:
        if not re.fullmatch(r"\d{7}", imo):
            print(f"{imo}: not a seven-digit IMO number")
            continue
        record, fetched = dnv_record(imo, args.refresh)
        if fetched:
            time.sleep(DNV_PAUSE)
        if record["details"] is None:
            print(f"{imo}: not in the DNV Vessel Register")
            continue
        d = record["details"]
        ident, owner = d["identification"], d["owner"]
        cls, yard, dims = d["classification"], d["yard"], d["dimensions"]
        print(f"{imo}: {ident['vesselName']} | flag {ident['flagName'] or '?'} | "
              f"{ident['classStatusString']} | class {cls['classNotationStringMain'] or '?'} | "
              f"owner {owner['ownerName'] or '?'} | manager {owner['managerName'] or '?'}")
        print(f"    built {(yard['dateOfBuild'] or '?')[:10]} at {yard['hullYardName'] or '?'} "
              f"(yard no. {yard['hullYardBuildNo'] or '?'}) | LOA {dims['lengthOverall']} m, "
              f"dwt {dims['dwt']}, GT {dims['grossTon69']}")
        print(f'    reference: S854|"{DNV_PAGE}"|S1476|en:"DNV Vessel Register: '
              f'{ident["vesselName"]} (IMO {imo}, DNV id {record["summary"]["id"]})"')


RINA_URL = "https://www.leonardoinfo.com/libroRegistroWeb/rest/search/ships"
RINA_PAGE = "https://www.leonardoinfo.com/libroRegistro/searchShip"
RINA_CACHE = Path(__file__).resolve().parents[4] / ".cache" / "rina"
RINA_PAUSE = 2


def rina_header(imo):
    """The search the Register Book page sends: IMO as a number, every other field empty."""
    params = [
        ["register", ""], ["name", ""], ["imoNumber", int(imo)], ["owner", ""],
        ["service", ""], ["navigation", ""], ["flag", ""],
        ["grossTonnageFrom", ""], ["grossTonnageTo", ""],
        ["yearOfBuildFrom", ""], ["yearOfBuildTo", ""],
        ["mouldedLengthFrom", ""], ["mouldedLengthTo", ""],
        ["powerFrom", ""], ["powerTo", ""],
    ]
    body = {"params": params,
            "paramsGET": {"filters": [], "fields": "", "sorting": "", "offset": 0, "limit": 10}}
    return json.dumps(body, separators=(",", ":"))


def rina_record(imo, refresh):
    """Return the saved record for an IMO, fetching it first if needed (None: not in the register)."""
    path = RINA_CACHE / f"{imo}.json"
    if path.exists() and not refresh:
        return json.loads(path.read_text(encoding="utf-8")), False
    request = urllib.request.Request(RINA_URL, headers={
        "User-Agent": UA,
        "X-LeoInputData": rina_header(imo),
        "Content-Type": "application/json",
    })
    try:
        with urllib.request.urlopen(request, timeout=40) as response:
            data = json.loads(response.read().decode())
    except urllib.error.HTTPError as error:
        raise SystemExit(f"RINA lookup for {imo} returned HTTP {error.code}; nothing saved.")
    records = (data.get("result") or {}).get("records") or []
    record = {"imo": imo, "record": records[0] if records else None}
    RINA_CACHE.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(record, ensure_ascii=False, indent=1), encoding="utf-8")
    return record, True


def rina(args):
    for imo in args.imos:
        if not re.fullmatch(r"\d{7}", imo):
            print(f"{imo}: not a seven-digit IMO number")
            continue
        record, fetched = rina_record(imo, args.refresh)
        if fetched:
            time.sleep(RINA_PAUSE)
        r = record["record"]
        if r is None:
            print(f"{imo}: not in the RINA Register Book")
            continue
        print(f"{imo}: {r['nome']} | flag {r['bandiera'] or '?'} | {r['tipoNave'] or '?'} | "
              f"owner {r['ragsoc'] or '?'} | built {r['dataCompLavCant'] or '?'} | "
              f"GT {r['stazzaLorda'] or '?'} | length {r['lungStazza'] or '?'} m | "
              f"power {r['potTotMotpri'] or '?'} kW")
        print(f'    reference: S854|"{RINA_PAGE}"|S1476|en:"RINA Register Book: '
              f'{r["nome"]} (IMO {imo}, RINA id {r["idNave"]})"')


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="source", required=True)
    sub.add_parser("uscg").add_argument("imos", nargs="+")
    emissions = sub.add_parser("mrv")
    emissions.add_argument("--dir", required=True, help="where to keep the downloads")
    emissions.add_argument("--years", type=int, default=2, help="newest reporting years to read")
    emissions.add_argument("imos", nargs="+")
    classes = sub.add_parser("iacs")
    classes.add_argument("--cache", default=str(IACS_CACHE), help="where the snapshot is kept")
    classes.add_argument("--refresh", action="store_true", help="check IACS now")
    classes.add_argument("--name", action="append", default=[],
                         help="part of a ship name; repeat for several")
    classes.add_argument("--limit", type=int, default=50, help="most rows to print")
    classes.add_argument("imos", nargs="*")
    register = sub.add_parser("dnv")
    register.add_argument("--refresh", action="store_true", help="fetch again even if saved")
    register.add_argument("imos", nargs="+")
    book = sub.add_parser("rina")
    book.add_argument("--refresh", action="store_true", help="fetch again even if saved")
    book.add_argument("imos", nargs="+")
    args = parser.parse_args()
    if args.source == "iacs" and not (args.imos or args.name):
        parser.error("iacs needs IMO numbers or --name")
    {"uscg": uscg, "mrv": mrv, "iacs": iacs, "dnv": dnv, "rina": rina}[args.source](args)


if __name__ == "__main__":
    sys.exit(main())
