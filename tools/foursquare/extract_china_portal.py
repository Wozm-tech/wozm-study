"""Extract the China rows of a current FSQ OS Places release from the Places Portal.

Needs a free portal token in the FSQ_PLACES_TOKEN environment variable. Never commit it.

    python extract_china_portal.py --out cn.parquet --categories categories.parquet
    python extract_china_portal.py --release 2026-11-17 --out cn_previous.parquet
    python extract_china_portal.py --deltas deltas.parquet

--release picks the last snapshot written on that UTC date. The default is the current one.
"""
import argparse
import datetime
import os
import sys

import pyarrow.parquet as pq
from pyiceberg.catalog import load_catalog

URI = "https://catalog.h3-hub.foursquare.com/iceberg"


def day(snapshot):
    return datetime.datetime.fromtimestamp(snapshot.timestamp_ms / 1000, datetime.timezone.utc).date().isoformat()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--release")
    ap.add_argument("--country", default="CN")
    ap.add_argument("--out")
    ap.add_argument("--categories")
    ap.add_argument("--deltas")
    a = ap.parse_args()
    token = os.environ.get("FSQ_PLACES_TOKEN", "").strip()
    if not token:
        sys.exit("Set FSQ_PLACES_TOKEN first.")
    props = {"s3.proxy-uri": os.environ["HTTPS_PROXY"]} if os.environ.get("HTTPS_PROXY") else {}
    catalog = load_catalog("places", type="rest", uri=URI, warehouse="places", token=token, **props)

    if a.out:
        table = catalog.load_table("datasets.places_os")
        snaps = [s for s in table.metadata.snapshots if not a.release or day(s) == a.release]
        if not snaps:
            sys.exit(f"No snapshot on {a.release}. Available: {sorted({day(s) for s in table.metadata.snapshots})}")
        snap = max(snaps, key=lambda s: s.timestamp_ms) if a.release else table.current_snapshot()
        cols = tuple(f.name for f in table.schema().fields if f.name not in ("geom", "bbox"))
        rows = table.scan(row_filter=f"country = '{a.country}'", selected_fields=cols,
                          snapshot_id=snap.snapshot_id).to_arrow()
        pq.write_table(rows, a.out, compression="zstd")
        world = snap.summary.additional_properties.get("total-records")
        print(f"{day(snap)}: {rows.num_rows} {a.country} rows of {world} -> {a.out}")
    for name, path in (("categories_os", a.categories), ("deltas_os", a.deltas)):
        if path:
            table = catalog.load_table(f"datasets.{name}")
            rows = table.scan().to_arrow()
            pq.write_table(rows, path, compression="zstd")
            print(f"{name} {day(table.current_snapshot())}: {rows.num_rows} rows -> {path}")


if __name__ == "__main__":
    main()
