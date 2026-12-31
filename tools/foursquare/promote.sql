-- Create WOZM places for new source rows and record category-based leads.
-- psql -v regions=/path/cn_regions.csv -f promote.sql   (csv: fsq_place_id,province_code,city,district)
\set ON_ERROR_STOP on
begin;
create temp table r (fsq_place_id text primary key, province_code text, city text, district text) on commit drop;
\set cmd '\\copy r from ' :'regions' ' with (format csv, header true)'
:cmd

create temp table fresh on commit drop as
select nextval(pg_get_serial_sequence('place','place_id')) as place_id, f.*, m.kind, r.province_code, r.city, r.district
from fsq_place f
join lateral (select kind from category_map c where c.fsq_category_id = any (f.fsq_category_ids)
              order by array_position(array['mosque','hotel','restaurant','grocery'], kind) limit 1) m on true
left join r using (fsq_place_id)
where f.source_status='active' and f.date_closed is null
  and not exists (select 1 from place_source s where s.source='foursquare_os' and s.source_id=f.fsq_place_id);

insert into place (place_id, name_zh, name_en, kind, province_code, city, district, address, latitude, longitude, phone)
overriding system value
select place_id, case when name ~ '[一-鿿]' then name end, case when name !~ '[一-鿿]' then name end,
       kind, province_code, city, district, address, latitude, longitude, tel from fresh;
insert into place_source select 'foursquare_os', fsq_place_id, place_id from fresh;
insert into halal_evidence (place_id, level, basis)
select place_id, 'potential_candidate', 'Foursquare category Halal Restaurant (52e81612bcbc57f1066b79ff)'
from fresh where '52e81612bcbc57f1066b79ff' = any (fsq_category_ids);

-- Source closures hide unclaimed listings; claimed ones go to a reviewer instead.
update place p set status='closed', updated_at=now()
from place_source s join fsq_place f on f.fsq_place_id=s.source_id
where s.source='foursquare_os' and s.place_id=p.place_id and f.date_closed is not null
  and p.owner_id is null and p.status<>'closed';
select kind, count(*) from place group by kind order by 2 desc;
commit;
