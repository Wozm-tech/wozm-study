"""Coverage tables, halal-candidate list and a small sample from the China extract.

    python coverage.py --release 2026-12-17 --places cn.parquet --regions cn_regions.parquet --out coverage/ --candidates halal_candidates.csv

The candidate list holds public phone numbers, so keep it out of Git. The sample
written to sample/ has phone, email and social fields replaced by has_* flags.
"""
import argparse
import pathlib

import duckdb

ap = argparse.ArgumentParser()
ap.add_argument("--release", required=True, help="release date; freshness is measured back from it")
ap.add_argument("--places", required=True)
ap.add_argument("--regions", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--candidates", required=True)
a = ap.parse_args()
out = pathlib.Path(a.out)
out.mkdir(parents=True, exist_ok=True)
sample = pathlib.Path(__file__).parent / "sample"
c = duckdb.connect()

# "fresh" = date_refreshed in the 12 months before the release
c.execute(f"""
create table v as
with t as (
  select p.*, r.province, r.city, r.district,
         array_to_string(coalesce(fsq_category_labels, []), ' | ') cats
  from '{a.places}' p join '{a.regions}' r using (fsq_place_id))
select *,
  cats like '%Dining and Drinking%'               dining,
  cats like '%Dining and Drinking > Restaurant%'  restaurant,
  cats like '%Lodging > Hotel%'                   hotel,
  cats like '%Grocery Store%'                     grocery,
  cats like '%Supermarket%'                       supermarket,
  regexp_matches(cats, '(^|\\| )Retail')          retail,
  regexp_matches(cats, 'Mosque|Prayer Room')      mosque,
  cats like '%Halal Restaurant%'                  halal_category,
  regexp_matches(name, '(?i)清真|穆斯林|\\bhalal|\\bmuslim|\\bmoslem|حلال|伊斯兰') halal_name,
  regexp_matches(name, '[一-鿿]')                 chinese_name,
  nullif(trim(tel), '') is not null               has_tel,
  nullif(trim(website), '') is not null           has_website,
  nullif(trim(email), '') is not null             has_email,
  date_closed is null                             not_closed,
  coalesce(date_refreshed::date >= date '{a.release}' - interval 1 year, false) fresh,
  len(coalesce(unresolved_flags, [])) > 0         flagged
from t""")
# A candidate is a lead to check, never a halal claim.
c.execute("alter table v add column candidate boolean")
c.execute("update v set candidate = (halal_category or halal_name) and (dining or cats = '')")

M = """count(*) places, count(*) filter(dining) dining, count(*) filter(restaurant) restaurants,
 count(*) filter(hotel) hotels, count(*) filter(grocery) grocery_stores, count(*) filter(supermarket) supermarkets,
 count(*) filter(retail) shopping, count(*) filter(mosque) mosques_prayer_rooms, count(*) filter(candidate) halal_candidates,
 count(*) filter(has_tel) with_phone, count(*) filter(has_website) with_website, count(*) filter(has_email) with_email,
 count(*) filter(fresh and not_closed) open_and_fresh, count(*) filter(not not_closed) marked_closed,
 count(*) filter(flagged) with_quality_flag"""
for name, (keys, order) in {"total": ("'CN' as country", "1"), "province": ("province", "1"), "city": ("province, city", "1, 2"),
                   "district": ("province, city, district", "1, 2, 3")}.items():
    c.execute(f"copy (select {keys}, {M} from v group by all order by places desc, {order}) to '{out}/by_{name}.csv' (header)")
c.execute(f"""copy (select split_part(l, ' > ', 1) top_level, l category, count(*) places from
 (select distinct fsq_place_id, unnest(fsq_category_labels) l from v) group by all order by places desc, category)
 to '{out}/by_category.csv' (header)""")
c.execute(f"""copy (select fsq_place_id, name, province, city, district, address, latitude, longitude, tel, website,
 cats categories, date_refreshed, date_closed,
 array_to_string(unresolved_flags, '|') unresolved_flags, case when halal_category and halal_name then 'category+name'
 when halal_category then 'category' else 'name' end matched_on, 'potential_candidate' halal_status
 from v where candidate order by province, city, name) to '{a.candidates}' (header)""")

S = """select fsq_place_id, name, latitude, longitude, address, locality, region, province, city, district,
 fsq_category_ids, fsq_category_labels, date_created, date_refreshed, date_closed, has_tel, has_website, has_email
 from v where {} order by hash(fsq_place_id) limit {}"""
q = " union all ".join(f"({S.format(w, n)})" for w, n in [
    ("restaurant and not candidate", 80), ("hotel", 40), ("candidate", 40), ("mosque", 20), ("grocery or supermarket", 20)])
c.execute(f"copy ({q}) to '{sample}/china_sample.parquet' (format parquet)")
c.execute(f"copy (select * replace (array_to_string(fsq_category_ids,'|') as fsq_category_ids, array_to_string(fsq_category_labels,'|') as fsq_category_labels) from ({q})) to '{sample}/china_sample.csv' (header)")
print(open(out / "by_total.csv").read())
