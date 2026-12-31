# Foursquare Data Extraction and Import Plan

**Tested:** 2026-12-31 with releases 2024-12-03 and 2025-02-06  
**Scripts:** [`tools/foursquare/`](../tools/foursquare/)  
**Related:** [coverage](foursquare-china-coverage.md) · [assessment](foursquare-data-and-api-assessment.md)

## Recommendation

Create a free Places Portal account, pull only the China rows each month with DuckDB or PyIceberg, and sync them into PostgreSQL with the tested scripts here. Until then, the February 2025 copy works with no account.

## Ways to get the data

| Method | Account | Newest release | Cost | Status here |
|---|---|---|---|---|
| **Places Portal** (Iceberg catalog) | Free sign-up and access token | December 2026 | Free | Not tested: no token |
| **Hugging Face** [`foursquare/fsq-os-places`](https://huggingface.co/datasets/foursquare/fsq-os-places) | Free account, accept terms, approval | December 2026 | Free | Not tested: no approved account |
| Snowflake Marketplace | Snowflake account | Monthly | Snowflake compute | Not needed |
| [Source Cooperative copy by Fused](https://source.coop/fused/fsq-os-places) | None | **2025-02-06** | Free | **Tested, works** |
| Foursquare's old public S3 bucket | None | None | – | Empty except license files |

Before accepting the Hugging Face terms, note that they let Foursquare use your employer's name and logo in marketing. The Places Portal is the cleaner route, but read its terms at sign-up.

| Tool | Fit |
|---|---|
| **DuckDB** | Best. One process, SQL, reads Iceberg and Parquet |
| PyIceberg / PyArrow | Good for scripts. PyArrow was used here |
| Apache Spark | Unnecessary for under a million rows |

## What is needed from Husam

1. Register at the Places Portal, linked from [Access FSQ OS Places](https://docs.foursquare.com/data-products/docs/access-fsq-os-places).
2. Generate an access token there. The portal also shows the connection snippet with the catalog address.
3. Save the token in the project's cloud environment settings, not in GitHub, Markdown or chat.

The current release can then be extracted and every coverage table regenerated.

The connection has this shape. The names in capitals come from the portal's snippet, and this query has not been run:

```sql
INSTALL iceberg; LOAD iceberg;
CREATE SECRET fsq (TYPE iceberg, TOKEN 'read from the environment, never typed here');
ATTACH 'WAREHOUSE' AS fsq (TYPE iceberg, SECRET fsq, ENDPOINT 'CATALOG_URL');

COPY (SELECT * FROM fsq.NAMESPACE.places WHERE country = 'CN')
  TO 'cn.parquet' (FORMAT parquet, COMPRESSION zstd);
```

## The working test

```mermaid
flowchart LR
  A[FSQ snapshot<br/>103.6M rows] -->|country = CN| B[cn.parquet<br/>847,656 rows, 59 MB]
  D[Overture boundaries] --> C[Province, city, district]
  B --> C --> E[Coverage tables<br/>and candidate list]
  B --> F[(fsq_place<br/>raw source rows)]
  F -->|new and changed only| G[(place<br/>what WOZM shows)]
  C --> G
  H[Owners and reviewers] --> G
  H --> I[(halal_evidence)]
```

| Step asked for | Result |
|---|---|
| Connect and query China | 847,656 rows in about 30 seconds, without downloading the 17 GB world file |
| Restaurants, hotels, other categories | 221,795 restaurants, 115,382 hotels, 5,000+ grocery stores and supermarkets, 296 mosques and prayer rooms |
| Join with categories | Labels are already on each row. The full Categories table was not in this copy, so the [category map](../tools/foursquare/category_map.csv) was built from the 998 categories used in China |
| Statistics by province and city | [Coverage report](foursquare-china-coverage.md) |
| Export CSV and Parquet | [200-row sample](../tools/foursquare/sample/) |
| Import to PostgreSQL 16 | Done, see below |

What a row looks like (contacts replaced by flags in the committed sample):

| Name | City | Category | Refreshed | Phone |
|---|---|---|---|---|
| 国强手抓（贵宾楼店） | 银川市 | Halal Restaurant | 2024-09-22 | yes |
| 品回味清真西北菜餐厅(萧山店) | 杭州市 | Xinjiang Restaurant | 2024-05-17 | no |
| 伊清园 清真 | 北京市 | BBQ Joint | 2013-06-04 | no |
| Ariana Restaurant | 义乌 | Afghan Restaurant, Halal Restaurant | 2025-01-12 | no |

These are leads, not verified halal restaurants.

## Database design

Full DDL: [`schema.sql`](../tools/foursquare/schema.sql)

| Table | Holds | Who writes |
|---|---|---|
| `source_release` | Each import: source, date, license, attribution | Importer |
| `fsq_place` | Foursquare rows as received, keyed by `fsq_place_id` | Importer only |
| `place` | What WOZM shows, keyed by WOZM's own ID | Promotion step, owners, reviewers |
| `place_source` | Links a WOZM place to one or more source IDs | Promotion and merging |
| `halal_evidence` | One row per claim: level, basis, issuer, expiry | Reviewers, owners |
| `category_map` | Foursquare category to WOZM type | Maintained by hand |

Keeping raw rows apart from public listings is the main decision. An import can never overwrite an owner's edit, and Foursquare can be replaced later.

### Field mapping

| Foursquare | WOZM | Rule |
|---|---|---|
| `fsq_place_id` | `place_source.source_id` | Never changed or reused |
| `name` | `name_zh` or `name_en` | Chinese characters present: `name_zh`. Mixed names need splitting later |
| `fsq_category_ids` | `kind` | Through `category_map` |
| `latitude`, `longitude` | same, with `coord_system = 'unknown'` | Do not convert blindly |
| `region`, `locality` | not used | Province, city, district come from coordinates |
| `tel` | `phone` | Review values that look like mobile numbers before publishing |
| `date_refreshed` | freshness | Show as "last seen by source", never as "verified" |
| `date_closed` | `status` | Closes unclaimed listings only |

### Rules

- **Categories:** rows carry only the most specific category. Mapping just the parent `Restaurant` ID found 14,933 restaurants in the first test; mapping all 185 restaurant categories found 217,849.
- **Deduplication:** match on source ID first. Then propose pairs with a similar name within about 200 metres (`pg_trgm` plus distance) and the same phone. The exact-name version found 1,927 pairs. Let a person confirm merges.
- **Closed places:** hide if unclaimed, send to a reviewer if claimed.
- **Missing places:** mark `missing`, never delete.
- **Freshness:** publish only rows refreshed in the last 12 to 24 months at first. Keep the rest hidden as leads.
- **Owner claims:** set `owner_id` after checking control of the business phone or a license, and list the fields they edit in `locked_fields`. The scripts store this but the claim process itself still has to be built.
- **Maps:** the index in the schema answered a "restaurants within 1 km" query over 347,567 places in about 1 ms. It uses PostgreSQL's `earthdistance`; PostGIS is the better production choice and was not available to test.
- **Attribution:** show "Contains data from Foursquare OS Places" on the site, and publish the NOTICE text with any API or download. Label provinces and cities derived from Overture boundaries as © OpenStreetMap contributors, and have the ODbL effect reviewed before publishing a dataset with them.

## Keeping it up to date

### Tested: compare full snapshots

[`sync.sql`](../tools/foursquare/sync.sql) loads a China snapshot and writes only the differences.

| Run | Inserted | Changed | Missing | Time |
|---|---:|---:|---:|---:|
| 2024-12-03, first load | 840,456 | 0 | 0 | 16 s |
| 2025-02-06 | 7,522 | 2,270 | 322 | 8 s |
| 2025-02-06 again | 0 | 0 | 0 | 8 s |

**Do not use `date_refreshed` to detect changes.** Between these two releases it changed on 769,744 rows (92%), while only 2,270 rows changed in the fields WOZM uses. Foursquare redefined the field in January 2025. The script compares a hash of the content instead.

### Delta files

Since August 2025 Foursquare publishes a file with `fsq_place_id`, `action` and `redirect`. Its [advice](https://docs.foursquare.com/data-products/docs/fsq-os-places-release-notes) is to apply `add`, then `update`, `merge`, `remove`. Delta files could not be tested without a portal token.

Deltas have no country column, so they must be joined to our own IDs or to the China extract. China is small enough that comparing full snapshots is simpler. Use deltas for what a comparison cannot show: which place a merged one became.

```sql
-- after loading the delta file into fsq_delta
update fsq_place f
set source_status = 'merged', merged_into = d.redirect
from fsq_delta d
where d.action = 'merge' and d.fsq_place_id = f.fsq_place_id;
```

### Monthly job

1. Extract the China rows of the new release.
2. Stop if the row count moved more than 5% since last month.
3. Run `assign_regions.py`, `sync.sql`, then `promote.sql`.
4. Apply merges from the delta file.
5. Send closures of claimed places, and new halal candidates, to reviewers.
6. Record the release in `source_release`.

A scheduled GitHub Action or a small server is enough. The tested database is 450 MB.

## Run it

See [`tools/foursquare/README.md`](../tools/foursquare/README.md).

## Example queries

```sql
-- Leads to verify in Guangzhou, most recently refreshed first
select p.name_zh, p.name_en, p.district, p.phone, f.date_refreshed
from place p
join halal_evidence e using (place_id)
join place_source s using (place_id)
join fsq_place f on f.fsq_place_id = s.source_id
where p.city = '广州市' and e.level = 'potential_candidate'
order by f.date_refreshed desc nulls last;

-- Restaurants near a point
select place_id, coalesce(name_zh, name_en) as name
from place
where kind = 'restaurant'
  and earth_box(ll_to_earth(23.1291, 113.2644), 1000) @> ll_to_earth(latitude, longitude);
```
