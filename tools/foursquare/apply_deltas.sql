-- Explain rows that sync.sql marked 'missing', using Foursquare's delta file. Run it after sync.sql.
-- psql -v deltas=/path/deltas.csv -f apply_deltas.sql   (csv: fsq_place_id,action,redirect; merge rows are enough)
\set ON_ERROR_STOP on
begin;
create temp table fsq_delta (fsq_place_id text, action text, redirect text) on commit drop;
\set cmd '\\copy fsq_delta from ' :'deltas' ' with (format csv, header true)'
:cmd

update fsq_place f set source_status='merged', merged_into=d.redirect
from fsq_delta d
where d.action='merge' and d.fsq_place_id=f.fsq_place_id and f.source_status='missing';

-- Point the old listing at the surviving Foursquare id, unless that id already has its own listing.
insert into place_source (source, source_id, place_id)
select distinct on (f.merged_into) 'foursquare_os', f.merged_into, s.place_id
from fsq_place f join place_source s on s.source='foursquare_os' and s.source_id=f.fsq_place_id
where f.source_status='merged' order by f.merged_into, s.place_id
on conflict (source, source_id) do nothing;

select source_status, count(*) from fsq_place group by 1 order by 2 desc;
-- Two listings for one surviving place: a person should merge these.
select count(*) as listings_to_merge from fsq_place f
join place_source a on a.source_id=f.fsq_place_id join place_source b on b.source_id=f.merged_into
where f.source_status='merged' and a.place_id<>b.place_id;
commit;
