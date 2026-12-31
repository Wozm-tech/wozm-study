# Foursquare research scripts

Used for [study/foursquare-china-coverage.md](../../study/foursquare-china-coverage.md) and [study/foursquare-data-extraction-plan.md](../../study/foursquare-data-extraction-plan.md). These are research tools, not the WOZM application. No credentials are needed.

```bash
pip install duckdb pyarrow shapely numpy

python extract_china.py --release 2025-02-06 --out /tmp/cn.parquet
python assign_regions.py --places /tmp/cn.parquet --out /tmp/cn_regions.parquet
python coverage.py --places /tmp/cn.parquet --regions /tmp/cn_regions.parquet \
  --out coverage --candidates /tmp/halal_candidates.csv
```

Load into PostgreSQL 16:

```bash
python - <<'PY'
import duckdb
duckdb.sql("""copy (select fsq_place_id, name, latitude, longitude, address, tel, website,
  array_to_string(fsq_category_ids, '|') cats, date_refreshed, date_closed from '/tmp/cn.parquet')
  to '/tmp/cn.csv' (header)""")
duckdb.sql("""copy (select fsq_place_id, province_code, city, district from '/tmp/cn_regions.parquet')
  to '/tmp/regions.csv' (header)""")
PY
psql -v catmap=category_map.csv -f schema.sql
psql -v csv=/tmp/cn.csv -v release=2025-02-06 -f sync.sql
psql -v regions=/tmp/regions.csv -f promote.sql
```

| Path | Content |
|---|---|
| `coverage/` | Counts by province, city, district and category |
| `category_map.csv` | Foursquare category to WOZM type |
| `sample/` | 200 real records with contact details removed |

Do not commit the full extract, the candidate list (it has phone numbers) or any token.

**Attribution.** `coverage/`, `category_map.csv` and `sample/` contain or derive from Foursquare OS Places, © Foursquare Labs, Inc., Apache-2.0; see [NOTICE](sample/NOTICE.txt) and [LICENSE](sample/LICENSE.txt). Changes: filtered to China, regions added, contact fields replaced by flags. Region names come from Overture Maps divisions, © OpenStreetMap contributors, ODbL.
