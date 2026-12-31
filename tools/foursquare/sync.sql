-- Load one full snapshot. Run with:
--   psql -v csv=/path/cn.csv -v release=2026-12-17 -f sync.sql
-- CSV columns: see \copy below. Idempotent: the same release can be loaded twice.
\set ON_ERROR_STOP on
begin;
create temp table stage (fsq_place_id text, name text, latitude float8, longitude float8, address text,
  tel text, website text, cats text, flags text, date_refreshed date, date_closed date) on commit drop;
\set cmd '\\copy stage from ' :'csv' ' with (format csv, header true)'
:cmd

insert into source_release (source, release_date, license, attribution)
values ('foursquare_os', :'release', 'Apache-2.0', 'Foursquare OS Places, (c) Foursquare Labs, Inc.')
on conflict (source, release_date) do nothing;
select release_id as rid from source_release where source='foursquare_os' and release_date=:'release' \gset

create temp table stage2 on commit drop as
select *, string_to_array(coalesce(cats,''),'|') ids, string_to_array(coalesce(flags,''),'|') fl,
  md5(concat_ws('~', name, latitude, longitude, coalesce(address,'-'), coalesce(tel,'-'), coalesce(website,'-'), coalesce(cats,'-'), coalesce(flags,'-'), coalesce(date_closed::text,'-'))) h
from stage;

-- date_refreshed is left out of the hash: it can change on most rows at once with no other change.
with up as (
  insert into fsq_place as f (fsq_place_id, name, latitude, longitude, address, tel, website, fsq_category_ids, unresolved_flags,
      date_refreshed, date_closed, content_hash, first_release_id, last_release_id)
  select fsq_place_id, name, latitude, longitude, address, tel, website, ids, fl, date_refreshed, date_closed, h, :rid, :rid from stage2
  on conflict (fsq_place_id) do update set
    name=excluded.name, latitude=excluded.latitude, longitude=excluded.longitude, address=excluded.address,
    tel=excluded.tel, website=excluded.website, fsq_category_ids=excluded.fsq_category_ids, unresolved_flags=excluded.unresolved_flags,
    date_refreshed=excluded.date_refreshed, date_closed=excluded.date_closed, content_hash=excluded.content_hash,
    source_status='active', last_release_id=excluded.last_release_id
  where f.content_hash <> excluded.content_hash or f.source_status <> 'active'
  returning (xmax = 0) as inserted)
select count(*) filter (where inserted) as inserted, count(*) filter (where not inserted) as changed from up;

-- Rows that vanished are flagged, never deleted: an owner may have claimed the listing.
with gone as (
  update fsq_place f set source_status='missing'
  where source_status='active' and not exists (select 1 from stage2 s where s.fsq_place_id=f.fsq_place_id) returning 1)
select count(*) as missing from gone;
commit;
