# Foursquare Data Extraction and Import Plan

**Tested:** 2026-12-31 with the current release (2026-12-17) and the one before it (2026-11-17)  
**Scripts:** [`tools/foursquare/`](../tools/foursquare/)  
**Related:** [coverage](foursquare-china-coverage.md) · [assessment](foursquare-data-and-api-assessment.md)

## Recommendation

Each month, pull only the China rows from the Places Portal and sync them into PostgreSQL with the tested scripts here. The portal account and token are free, and the full cycle below has been run on real data.

## Ways to get the data

| Method | Account | Newest release | Cost | Status here |
|---|---|---|---|---|
| **Places Portal** (Iceberg catalog) | Free sign-up and access token | December 2026 | Free | **Tested, recommended** |
| **Hugging Face** [`foursquare/fsq-os-places`](https://huggingface.co/datasets/foursquare/fsq-os-places) | Free account, accept terms, approval | December 2026 | Free | Not tested, not needed |
| Snowflake Marketplace | Snowflake account | Monthly | Snowflake compute | Not needed |
| [Source Cooperative copy by Fused](https://source.coop/fused/fsq-os-places) | None | **2025-02-06** | Free | Tested. Old, but needs no account |
| Foursquare's old public S3 bucket | None | None | – | Empty except license files |

The Hugging Face terms let Foursquare use your employer's name and logo in marketing. The portal is the cleaner route.

| Tool | Fit |
|---|---|
| **PyIceberg** | Used here. Plain Python, reads the catalog directly |
| DuckDB | Good for exploring with SQL. Used here on the extracted file |
| Apache Spark | Unnecessary for under a million rows |

## Connecting

1. Register at the Places Portal, linked from [Access FSQ OS Places](https://docs.foursquare.com/data-products/docs/access-fsq-os-places), and generate an access token.
2. Put it in the environment variable `FSQ_PLACES_TOKEN`. Never write it to GitHub, Markdown or chat.
3. Run [`extract_china_portal.py`](../tools/foursquare/extract_china_portal.py).

| Table in catalog `places` | Rows in the current release |
|---|---:|
| `datasets.places_os` | 109,573,356 |
| `datasets.categories_os` | 1,279 |
| `datasets.deltas_os` | 3,467,061 |

Catalog address: `https://catalog.h3-hub.foursquare.com/iceberg`. Earlier monthly releases stay readable as table snapshots; September to December 2026 were among those listed.

The DuckDB equivalent, from the portal's own instructions. It was not run here, because the DuckDB extension could not be downloaded:

```sql
INSTALL iceberg; LOAD iceberg;
CREATE SECRET fsq (TYPE ICEBERG, TOKEN '<token>');
ATTACH 'places' AS places (TYPE iceberg, SECRET fsq, ENDPOINT 'https://catalog.h3-hub.foursquare.com/iceberg');

COPY (SELECT * EXCLUDE (geom, bbox) FROM places.datasets.places_os WHERE country = 'CN')
  TO 'cn.parquet' (FORMAT parquet, COMPRESSION zstd);
```

## The working test

```mermaid
flowchart LR
  A[FSQ release<br/>109.6M rows] -->|country = CN| B[cn.parquet<br/>916,246 rows, 64 MB]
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
| Connect and query China | 916,246 rows in about 30 seconds, without downloading the 11 GB world table |
| Restaurants, hotels, other categories | 245,305 restaurants, 120,697 hotels, about 6,000 grocery stores and supermarkets, 328 mosques and prayer rooms |
| Join with categories | Labels are already on each row. The [category map](../tools/foursquare/category_map.csv) to WOZM types was built from the full Categories table |
| Statistics by province and city | [Coverage report](foursquare-china-coverage.md) |
| Export CSV and Parquet | [200-row sample](../tools/foursquare/sample/) |
| Import to PostgreSQL 16 | Done, see below |

What a row looks like (contacts replaced by flags in the committed sample):

| Name | City | Category | Refreshed | Phone |
|---|---|---|---|---|
| 国强手抓（贵宾楼店） | 银川市 | Halal Restaurant | 2026-05-17 | yes |
| 品回味清真西北菜餐厅(萧山店) | 杭州市 | Xinjiang Restaurant | 2024-05-17 | no |
| 伊清园 清真 | 北京市 | BBQ Joint | 2013-06-04 | no |
| Ariana Restaurant | 义乌 | Afghan Restaurant, Halal Restaurant | 2026-10-01 | no |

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

- **Categories:** rows carry only the most specific category. In a test on the February 2025 data, mapping just the parent `Restaurant` ID found 14,933 restaurants, and mapping every restaurant category found 217,849.
- **Deduplication:** match on source ID first. Then propose pairs with a similar name within about 200 metres (`pg_trgm` plus distance) and the same phone. The exact-name version found 2,017 pairs. Let a person confirm merges.
- **Closed places:** hide if unclaimed, send to a reviewer if claimed.
- **Missing places:** mark `missing`, never delete.
- **Quality flags:** treat as unconfirmed. Send flagged places to a reviewer, do not hide them automatically.
- **Freshness:** publish only rows refreshed in the last 12 to 24 months at first. Keep the rest hidden as leads.
- **Owner claims:** set `owner_id` after checking control of the business phone or a license, and list the fields they edit in `locked_fields`. The scripts store this but the claim process itself still has to be built.
- **Maps:** the index in the schema answered a "restaurants within 1 km" query over 373,453 places in under 1 ms. It uses PostgreSQL's `earthdistance`; PostGIS is the better production choice and was not available to test.
- **Attribution:** show "Contains data from Foursquare OS Places" on the site, and publish the NOTICE text with any API or download. Label provinces and cities derived from Overture boundaries as © OpenStreetMap contributors, and have the ODbL effect reviewed before publishing a dataset with them.

## Keeping it up to date

### Step 1: compare full snapshots

[`sync.sql`](../tools/foursquare/sync.sql) loads a China snapshot and writes only the differences.

| Run | Inserted | Changed | Missing | Time |
|---|---:|---:|---:|---:|
| 2026-11-17, first load | 912,477 | 0 | 0 | 24 s |
| 2026-12-17 | 3,886 | 991 | 117 | 9 s |
| 2026-12-17 again | 0 | 0 | 0 | 9 s |

A month of change in China is small: about 5,000 rows.

**Do not use `date_refreshed` to detect changes.** Between these two releases it changed on 25,109 rows, while only 991 rows changed in the fields WOZM uses. The script compares a hash of the content instead.

### Step 2: use the delta file to explain what vanished

The delta file covers the whole world and has no country column: `fsq_place_id`, `action` and `redirect`. For December it lists 3,286,288 updates, 83,885 additions, 88,156 removals and 8,732 merges.

A full comparison already finds additions and changes. What it cannot show is where a vanished place went, and [`apply_deltas.sql`](../tools/foursquare/apply_deltas.sql) adds that. Of the 117 China places that vanished in December:

| Reason | Places | What WOZM does |
|---|---:|---|
| Merged into another place | 89 | Link the listing to the surviving ID |
| Listed as updated, not removed | 24 | Mark missing. Probably no longer coded as China; not checked |
| Removed | 4 | Mark missing |

After the merges, 18 surviving places had two WOZM listings. Those go to a person.

Foursquare's own [advice](https://docs.foursquare.com/data-products/docs/fsq-os-places-release-notes) for applying deltas alone is `add`, `update`, `merge`, `remove`. That is unnecessary for a country this small.

### Monthly job

1. Extract the China rows of the new release.
2. Stop if the row count moved more than 5% since last month.
3. Run `assign_regions.py`, `sync.sql`, `promote.sql`, then `apply_deltas.sql`.
4. Send double listings to a reviewer.
5. Send closures of claimed places, and new halal candidates, to reviewers.
6. Record the release in `source_release`.

A scheduled GitHub Action or a small server is enough. The tested database is 516 MB. Check how long a portal token stays valid before relying on a schedule.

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
