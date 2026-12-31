# Foursquare research scripts

Used for [study/foursquare-china-coverage.md](../../study/foursquare-china-coverage.md) and [study/foursquare-data-extraction-plan.md](../../study/foursquare-data-extraction-plan.md). These are research tools, not the WOZM application. 

```bash
pip install duckdb pyarrow pyiceberg shapely numpy

# current release: needs a free Places Portal token in FSQ_PLACES_TOKEN
python extract_china_portal.py --out /tmp/cn.parquet
python extract_china_portal.py --deltas /tmp/deltas.parquet
# or the February 2025 release with no account (it lacks unresolved_flags, so coverage.py will not run on it):
# python extract_china.py --release 2025-02-06 --out /tmp/cn.parquet

python assign_regions.py --places /tmp/cn.parquet --out /tmp/cn_regions.parquet
python coverage.py --release 2026-12-17 --places /tmp/cn.parquet --regions /tmp/cn_regions.parquet \
  --out coverage --candidates /tmp/halal_candidates.csv
```

Run the two portal extracts one after the other. Running several at once used up 15 GB of memory.

Load into PostgreSQL 16:

```bash
python - <<'PY'
import duckdb
duckdb.sql("""copy (select fsq_place_id, name, latitude, longitude, address, tel, website,
  array_to_string(fsq_category_ids, '|') cats, array_to_string(unresolved_flags, '|') flags,
  date_refreshed, date_closed from '/tmp/cn.parquet') to '/tmp/cn.csv' (header)""")
duckdb.sql("""copy (select fsq_place_id, province_code, city, district from '/tmp/cn_regions.parquet')
  to '/tmp/regions.csv' (header)""")
duckdb.sql("copy (select * from '/tmp/deltas.parquet' where action = 'merge') to '/tmp/deltas.csv' (header)")
PY
psql -v catmap=category_map.csv -f schema.sql                      # first time only
psql -v csv=/tmp/cn.csv -v release=2026-12-17 -f sync.sql
psql -v regions=/tmp/regions.csv -f promote.sql
psql -v deltas=/tmp/deltas.csv -f apply_deltas.sql                 # from the second release on
```

| Path | Content |
|---|---|
| `coverage/` | Counts by province, city, district and category |
| `category_map.csv` | Foursquare category to WOZM type |
| `sample/` | 200 real records with contact details removed |

Do not commit the full extract, the candidate list (it has phone numbers) or any token.

**Attribution.** `coverage/`, `category_map.csv` and `sample/` contain or derive from Foursquare OS Places, © Foursquare Labs, Inc., Apache-2.0; see [NOTICE](sample/NOTICE.txt) and [LICENSE](sample/LICENSE.txt). Changes: filtered to China, regions added, contact fields replaced by flags. Region names come from Overture Maps divisions, © OpenStreetMap contributors, ODbL.
