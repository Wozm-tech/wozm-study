-- WOZM place import schema, tested on PostgreSQL 16 without PostGIS.
-- With PostGIS: add  geom geography(Point,4326) generated always as
--   (ST_SetSRID(ST_MakePoint(longitude, latitude),4326)::geography) stored  and a GiST index on it.
create extension if not exists pg_trgm;
create extension if not exists cube;
create extension if not exists earthdistance;

create table source_release (
  release_id   bigint generated always as identity primary key,
  source       text not null,              -- 'foursquare_os'
  release_date date not null,
  license      text not null,              -- 'Apache-2.0'
  attribution  text not null,
  imported_at  timestamptz not null default now(),
  unique (source, release_date)
);

-- Raw source rows. Only the importer writes here.
create table fsq_place (
  fsq_place_id     text primary key,
  name             text not null,
  latitude         double precision,
  longitude        double precision,
  address          text,
  tel              text,
  website          text,
  fsq_category_ids text[] not null default '{}',
  unresolved_flags text[] not null default '{}', -- closed, duplicate, doesnt_exist ... reported, not confirmed
  date_refreshed   date,
  date_closed      date,
  content_hash     text not null,          -- hash of everything except date_refreshed
  source_status    text not null default 'active' check (source_status in ('active','missing','merged')),
  merged_into      text,                   -- from the delta file's redirect
  first_release_id bigint not null references source_release,
  last_release_id  bigint not null references source_release
);

-- What WOZM shows. Owner and reviewer edits live here and survive every import.
create table place (
  place_id      bigint generated always as identity primary key,
  name_zh       text,
  name_en       text,
  kind          text not null default 'other', -- restaurant, hotel, mosque, grocery ...
  province_code text,
  city          text,
  district      text,
  address       text,
  latitude      double precision,
  longitude     double precision,
  coord_system  text not null default 'unknown' check (coord_system in ('WGS84','GCJ02','unknown')),
  phone         text,
  wechat        text,
  status        text not null default 'imported' check (status in ('imported','published','closed','hidden')),
  owner_id      bigint,
  locked_fields text[] not null default '{}',  -- fields an owner or reviewer has set
  updated_at    timestamptz not null default now()
);

create table place_source (                 -- one WOZM place can have several source ids
  source     text not null,
  source_id  text not null,
  place_id   bigint not null references place on delete cascade,
  primary key (source, source_id)
);
create index on place_source (place_id);

-- Evidence, not a boolean. No row means "nothing known".
create table halal_evidence (
  evidence_id bigint generated always as identity primary key,
  place_id    bigint not null references place on delete cascade,
  level       text not null check (level in
    ('potential_candidate','owner_claimed','community_reported','independently_reviewed','certified')),
  basis       text not null,                -- 'fsq category 52e8...79ff', certificate number ...
  issuer      text,
  valid_until date,
  recorded_at timestamptz not null default now(),
  check (level <> 'certified' or issuer is not null)
);

-- Rows carry only their most specific category id, so every leaf needs a mapping, not just the parent.
-- psql -v catmap=/path/category_map.csv -f schema.sql
create table category_map (
  fsq_category_id text primary key,
  label           text not null,
  kind            text not null
);
\set cmd '\\copy category_map from ' :'catmap' ' with (format csv, header true)'
:cmd

create index on place (province_code, city, district, kind);
create index on place using gin (name_zh gin_trgm_ops);
create index on place using gist (ll_to_earth(latitude, longitude)) where latitude is not null;
