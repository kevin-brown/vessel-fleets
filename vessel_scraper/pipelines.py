import csv
import os

from scrapy.exceptions import DropItem


class FleetCsvPipeline:
    """Write each operator's vessels to data/[<subdir>/]<slug>.csv, deduplicating on IMO."""

    FIELDS = (
        "fleet",
        "operator",
        "ship_name",
        "imo",
        "mmsi",
        "flag",
        "operator_start",
        "operator_end",
        "year_built",
        "year_demolished",
        "year_out_of_service",
        "length_overall",
        "gross_tonnage",
        "deadweight",
        "vessel_type",
        "source_url",
    )

    def open_spider(self, spider):
        # Spiders may set output_subdir to write under data/<subdir>/.
        out_dir = os.path.join("data", getattr(spider, "output_subdir", None) or "")
        os.makedirs(out_dir, exist_ok=True)
        slug = getattr(spider, "fleet_slug", None) or spider.name
        self.path = os.path.join(out_dir, f"{slug}.csv")
        self.file = open(  # noqa: SIM115  # kept open for the spider lifetime; closed in close_spider()
            self.path, "w", newline="", encoding="utf-8"
        )
        self.writer = csv.DictWriter(
            self.file, fieldnames=self.FIELDS, extrasaction="ignore"
        )
        self.writer.writeheader()
        self.seen_imos = set()
        self.logger = spider.logger

    def close_spider(self, spider):
        self.file.close()
        self.logger.info("Wrote fleet CSV to %s", self.path)

    def process_item(self, item, spider):
        row = {field: item.get(field) for field in self.FIELDS}

        imo = row.get("imo")
        if imo:
            if imo in self.seen_imos:
                raise DropItem(f"Duplicate IMO {imo} within fleet")
            self.seen_imos.add(imo)

        self.writer.writerow(row)
        return item
