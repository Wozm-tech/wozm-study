"""Extract the China rows of an FSQ OS Places snapshot without downloading the world.

Default source: the public Source Cooperative copy published by Fused (Apache-2.0,
newest snapshot 2025-02-06). No credentials needed. For a current release, use the
Places Portal or Hugging Face as described in study/foursquare-data-extraction-plan.md.

    python extract_china.py --release 2025-02-06 --out cn.parquet
"""
import argparse
import os

import pyarrow.compute as pc
import pyarrow.dataset as ds
import pyarrow.parquet as pq
from pyarrow import fs

BASE = "us-west-2.opendata.source.coop/fused/fsq-os-places/{}/places/"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--release", default="2025-02-06")
    ap.add_argument("--country", default="CN")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    opts = {"proxy_options": os.environ["HTTPS_PROXY"]} if os.environ.get("HTTPS_PROXY") else {}
    s3 = fs.S3FileSystem(anonymous=True, region="us-west-2", force_virtual_addressing=False, **opts)
    base = BASE.format(a.release)
    files = [f.path for f in s3.get_file_info(fs.FileSelector(base)) if f.path.endswith(".parquet")]
    data = ds.dataset(files, filesystem=s3, format="parquet")
    cols = [c for c in data.schema.names if c not in ("geometry", "bbox")]
    table = data.to_table(columns=cols, filter=pc.field("country") == a.country)
    pq.write_table(table, a.out, compression="zstd")
    print(f"{a.release}: {table.num_rows} {a.country} rows from {len(files)} files -> {a.out}")


if __name__ == "__main__":
    main()
