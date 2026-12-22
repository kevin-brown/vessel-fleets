#!/usr/bin/env python3
"""Look ships up in the two public registries that can be queried automatically.

    uv run python .claude/skills/fleet-review/scripts/registries.py uscg IMO...
    uv run --with openpyxl python .claude/skills/fleet-review/scripts/registries.py \\
        mrv --dir SCRATCH/mrv IMO...

uscg  US Coast Guard PSIX: name, flag and newest certificate date. Only covers
      ships that have called at US ports, and old records are never cleared, so
      check the date before citing one.
mrv   EU THETIS-MRV emission reports: name, port of registry and company for each
      reporting year. Only covers ships over 5,000 GT calling at EEA ports.
      Downloads are kept in --dir (use a scratch directory).
"""

import argparse
import html
import json
import re
import sys
import time
import urllib.request
import warnings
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


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="source", required=True)
    sub.add_parser("uscg").add_argument("imos", nargs="+")
    emissions = sub.add_parser("mrv")
    emissions.add_argument("--dir", required=True, help="where to keep the downloads")
    emissions.add_argument("--years", type=int, default=2, help="newest reporting years to read")
    emissions.add_argument("imos", nargs="+")
    args = parser.parse_args()
    {"uscg": uscg, "mrv": mrv}[args.source](args)


if __name__ == "__main__":
    sys.exit(main())
