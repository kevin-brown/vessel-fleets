"""Reading Wikidata: the query service, the API and a local cache of items."""

import gzip
import json
import re
import sqlite3
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zlib
from datetime import UTC, datetime

from vessel_fleets.rules import PROPERTIES

API = "https://www.wikidata.org/w/api.php"
QUERY_SERVICE = "https://query.wikidata.org/sparql"
# Contact details raise the API limit from 10 to 200 calls a minute.
USER_AGENT = "vessel-fleets/0.2 (https://github.com/kevin-brown/vessel-fleets)"
BATCH_SIZE = 50
TRIES = 5


class WikidataError(Exception):
    """Wikidata could not be read, so nothing should be written."""


def batches(qids):
    qids = sorted(set(qids))
    return [qids[i : i + BATCH_SIZE] for i in range(0, len(qids), BATCH_SIZE)]


class Wikidata:
    """One request at a time. Items are kept in ``cache`` and reused until edited.

    The API limits calls per minute, so the query service does what it can.
    """

    def __init__(self, cache):
        cache.parent.mkdir(parents=True, exist_ok=True)
        self.db = sqlite3.connect(cache, timeout=60)
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS items"
            " (qid TEXT PRIMARY KEY, revision INTEGER, properties TEXT, item BLOB)"
        )
        self.properties = " ".join(PROPERTIES)  # a changed list outdates the cache
        self._labels = {}
        self._subclasses = {}
        self.downloaded = 0

    # ------------------------------------------------------------ requests

    def _post(self, url, params):
        """POST, which the query service never answers from its own cache."""
        request = urllib.request.Request(
            url,
            data=urllib.parse.urlencode(params).encode(),
            headers={
                "User-Agent": USER_AGENT,
                "Accept": "application/sparql-results+json, application/json",
                "Accept-Encoding": "gzip",
            },
        )
        for attempt in range(1, TRIES + 1):
            wait = 5 * 2**attempt
            try:
                with urllib.request.urlopen(request, timeout=120) as response:
                    body = response.read()
                    if response.headers.get("Content-Encoding") == "gzip":
                        body = gzip.decompress(body)
                reply = json.loads(body)
                if "error" not in reply:
                    return reply
                problem = reply["error"].get("info") or reply["error"].get("code")
            except urllib.error.HTTPError as error:
                problem = f"HTTP {error.code}"
                if error.code < 500 and error.code != 429:
                    raise WikidataError(f"{problem} from {url}") from error
                asked = error.headers.get("Retry-After") or ""
                if error.code == 429:
                    wait = int(asked) + 1 if asked.isdigit() else 60
            except (OSError, EOFError, zlib.error, ValueError) as error:
                # A query that times out part way sends broken JSON.
                problem = str(error) or type(error).__name__
            if attempt < TRIES:
                print(f"  {problem}; trying again in {wait} s", file=sys.stderr)
                time.sleep(wait)
        raise WikidataError(f"{problem} from {url}")

    def _api(self, **params):
        return self._post(API, {**params, "format": "json", "formatversion": 2})

    def _query(self, variables, pattern):
        query = f"SELECT DISTINCT {variables} WHERE {{ {pattern} }}"
        return self._post(QUERY_SERVICE, {"query": query})["results"]["bindings"]

    # ------------------------------------------------------------ lookups

    def operated_by(self, operators, former=False):
        """Everything these operate, as {QID: revision number}.

        The rest of the rules run on the items themselves. Adding them here makes
        the query time out for the largest navies.
        """
        values = " ".join(f"wd:{q}" for q in operators)
        pattern = (
            f"VALUES ?operator {{ {values} }} ?statement ps:P137 ?operator ."
            " ?item p:P137 ?statement ; schema:version ?revision ."
        )
        if not former:
            pattern += (
                " FILTER NOT EXISTS { ?statement wikibase:rank wikibase:DeprecatedRank }"
                " FILTER NOT EXISTS { ?statement pq:P582 ?end ."
                " FILTER(!isLiteral(?end) || ?end <= NOW()) }"
            )
        return {
            b["item"]["value"].rsplit("/", 1)[-1]: int(b["revision"]["value"])
            for b in self._query("?item ?revision", pattern)
        }

    def minutes_behind(self):
        """How far the query service lags behind edits on Wikidata."""
        reply = self._query("?item", "<http://www.wikidata.org> schema:dateModified ?item .")
        updated = min(datetime.fromisoformat(b["item"]["value"]) for b in reply)
        return int((datetime.now(UTC) - updated).total_seconds() // 60)

    def with_subclasses(self, classes):
        members = set()
        for qid in classes:
            if qid not in self._subclasses:
                found = self._query("?item", f"?item wdt:P279* wd:{qid} .")
                self._subclasses[qid] = {
                    b["item"]["value"].rsplit("/", 1)[-1] for b in found
                } | {qid}
            members |= self._subclasses[qid]
        return members

    def items(self, revisions):
        """Items by QID. Only those edited since the last run are downloaded.

        ``revisions`` holds the latest known revision of each. Where it is None the
        API is asked.
        A merged item comes back as {"redirect": QID}, a deleted one as
        {"missing": True}.
        """
        found, blobs, stale, to_check = {}, {}, [], []
        for batch in batches(revisions):
            marks = ",".join("?" * len(batch))
            cached = {
                qid: (revision, blob)
                for qid, revision, blob in self.db.execute(
                    "SELECT qid, revision, item FROM items"
                    f" WHERE properties = ? AND qid IN ({marks})",
                    (self.properties, *batch),
                )
            }
            for qid in batch:
                if qid not in cached:
                    stale.append(qid)
                elif revisions[qid] is None:
                    to_check.append(qid)
                elif cached[qid][0] < revisions[qid]:
                    stale.append(qid)
            blobs.update(cached)
        for batch in batches(to_check):
            latest = self._latest_revisions(batch)
            stale += [qid for qid in batch if blobs[qid][0] != latest.get(qid)]
        for qid in blobs.keys() - set(stale):
            found[qid] = json.loads(zlib.decompress(blobs[qid][1]))
        for batch in batches(stale):
            found.update(self._download(batch))
        return found

    def _latest_revisions(self, qids):
        reply = self._api(action="query", prop="info", titles="|".join(qids))
        return {
            page["title"]: page["lastrevid"]
            for page in reply["query"]["pages"]
            if "lastrevid" in page and not page.get("redirect")
        }

    def _download(self, qids):
        reply = self._api(
            action="wbgetentities", ids="|".join(qids), props="claims|labels|info"
        )
        found = {}
        for entity in reply["entities"].values():
            if "redirects" in entity:
                found[entity["redirects"]["from"]] = {"redirect": entity["redirects"]["to"]}
                continue
            qid = entity["id"]
            if "missing" in entity:
                found[qid] = {"missing": True}
                continue
            labels = entity.get("labels") or {}
            claims = entity.get("claims") or {}
            found[qid] = item = {
                "id": qid,
                "labels": {k: v for k, v in labels.items() if k in ("en", "mul")}
                or dict(list(labels.items())[:1]),
                "claims": {p: claims[p] for p in PROPERTIES if p in claims},
            }
            self.db.execute(
                "INSERT OR REPLACE INTO items VALUES (?, ?, ?, ?)",
                (qid, entity["lastrevid"], self.properties,
                 zlib.compress(json.dumps(item).encode())),
            )
        self.db.commit()
        if missing := set(qids) - found.keys():
            raise WikidataError(f"the API left out {', '.join(sorted(missing))}")
        self.downloaded += len(qids)
        return found

    def labels(self, qids):
        """English names by QID, or the QID where there is none."""
        if wanted := set(qids) - self._labels.keys():
            values = " ".join(f"wd:{q}" for q in sorted(wanted))
            found = {"en": {}, "mul": {}}
            for b in self._query("?item ?name", f"VALUES ?item {{ {values} }}"
                                 " ?item rdfs:label ?name . FILTER(LANG(?name) IN ('en', 'mul'))"):
                qid = b["item"]["value"].rsplit("/", 1)[-1]
                found[b["name"]["xml:lang"]][qid] = b["name"]["value"]
            for qid in wanted:
                self._labels[qid] = found["en"].get(qid) or found["mul"].get(qid)
        return {qid: self._labels.get(qid) or qid for qid in qids}

    def with_names(self, texts):
        """The texts, with each QID in them replaced by its English name."""
        names = self.labels({q for text in texts for q in re.findall(r"Q\d+", text)})
        return [re.sub(r"Q\d+", lambda m: names[m[0]], text) for text in texts]
