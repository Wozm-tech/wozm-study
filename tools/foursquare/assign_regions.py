"""Assign province / city / district by point-in-polygon.

The dataset's own region and locality text is too inconsistent to group by, so this
uses Overture Maps division polygons (OpenStreetMap-derived, ODbL).

    python assign_regions.py --places cn.parquet --out cn_regions.parquet
"""
import argparse
import os

import numpy as np
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.dataset as ds
import pyarrow.parquet as pq
import shapely
from pyarrow import fs

DIV = "overturemaps-us-west-2/release/{}/theme=divisions/type=division_area/"
MUNICIPALITIES = {"北京市", "上海市", "天津市", "重庆市"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--places", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--overture-release", default="2026-12-16.0")
    a = ap.parse_args()
    opts = {"proxy_options": os.environ["HTTPS_PROXY"]} if os.environ.get("HTTPS_PROXY") else {}
    s3 = fs.S3FileSystem(anonymous=True, region="us-west-2", **opts)
    files = [f.path for f in s3.get_file_info(fs.FileSelector(DIV.format(a.overture_release))) if f.size]
    div = ds.dataset(files, filesystem=s3, format="parquet").to_table(
        columns=["subtype", "names", "region", "is_land", "geometry"],
        filter=(pc.field("country") == "CN") & pc.field("subtype").isin(["region", "county", "localadmin"]),
    ).to_pylist()
    # land polygons first, so they win over the maritime ones
    div = sorted((d for d in div if d["region"]), key=lambda d: not d["is_land"])
    places = pq.read_table(a.places, columns=["fsq_place_id", "longitude", "latitude"])
    pts = shapely.points(places["longitude"].to_numpy(), places["latitude"].to_numpy())

    def join(subtype, idx):
        rows = [d for d in div if d["subtype"] == subtype]
        tree = shapely.STRtree(shapely.from_wkb([d["geometry"] for d in rows]))
        hit = {}
        for p, g in zip(*tree.query(pts[idx], predicate="within")):
            hit[idx[p]] = min(g, hit.get(idx[p], g))
        # names can carry a second script after a space; keep the Chinese part
        return {p: (rows[g]["names"]["primary"].split(" ")[0], rows[g]["region"]) for p, g in hit.items()}

    everything = np.arange(len(pts))
    district, city = join("localadmin", everything), join("county", everything)
    code = {p: v[1] for m in (city, district) for p, v in m.items()}
    rest = join("region", np.array([p for p in everything if p not in code]))
    code.update({p: v[1] for p, v in rest.items()})
    prov_name = {d["region"]: d["names"]["primary"].split(" ")[0] for d in div if d["subtype"] == "region"}

    prov = [prov_name.get(code.get(p)) for p in everything]
    dist = [district.get(p, (None,))[0] for p in everything]
    cities = [city[p][0] if p in city else (prov[p] if prov[p] in MUNICIPALITIES else dist[p]) for p in everything]
    pq.write_table(pa.table({"fsq_place_id": places["fsq_place_id"], "province": prov,
                             "province_code": [code.get(p) for p in everything],
                             "city": cities, "district": dist}), a.out)
    print(f"{len(pts)} places, {sum(x is not None for x in prov)} with a province -> {a.out}")


if __name__ == "__main__":
    main()
