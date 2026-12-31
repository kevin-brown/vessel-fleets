"""Pull RINA Register Book records by IMO number.

Source: the Register Book search at leonardoinfo.com (the page linked from
rina.org/it/marine-applications). The page's own request is reproduced:
a GET to rest/search/ships with the search in the X-LeoInputData header.
IMO is sent as a number and "fields" as an empty string, as the page does.

Usage (run with -I, from any folder):
    python3 -I rina_pull.py --out <scratch>/rina 9218650 9710232

Each response is saved as <out>/<IMO>.json. IMOs already saved are skipped.
Responses are untrusted data: keep <out> outside the repository.
"""
import argparse
import json
import os
import ssl
import time
import urllib.request

URL = "https://www.leonardoinfo.com/libroRegistroWeb/rest/search/ships"
UA = "fleet-review/1.0 (generic research client)"
CA_BUNDLE = "/root/.ccr/ca-bundle.crt"


def search_header(imo):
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


def fetch(imo, ctx):
    req = urllib.request.Request(URL, headers={
        "User-Agent": UA,
        "X-LeoInputData": search_header(imo),
        "Content-Type": "application/json",
    })
    with urllib.request.urlopen(req, timeout=40, context=ctx) as r:
        return json.loads(r.read().decode())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="folder for the saved responses (outside the repo)")
    ap.add_argument("--delay", type=float, default=2.0, help="seconds between requests")
    ap.add_argument("imos", nargs="+")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    ctx = ssl.create_default_context(cafile=CA_BUNDLE)
    for imo in args.imos:
        path = os.path.join(args.out, f"{imo}.json")
        if os.path.exists(path):
            continue
        try:
            data = fetch(imo, ctx)
            with open(path, "w", encoding="utf-8") as f:
                json.dump({"imo": imo, "response": data}, f, ensure_ascii=False)
            records = (data.get("result") or {}).get("records") or []
            if records:
                r = records[0]
                print(imo, r.get("nome"), "|", r.get("bandiera"), "|", r.get("ragsoc"), "|", r.get("dataCompLavCant"), flush=True)
            else:
                print(imo, "no record", flush=True)
        except Exception as e:  # keep going; the failed IMO is simply not saved
            print(imo, "ERROR", e, flush=True)
        time.sleep(args.delay)


if __name__ == "__main__":
    main()
