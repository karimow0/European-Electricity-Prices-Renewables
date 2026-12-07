-- clean parquet -> tables
-- {clean} gets replaced in build_db.py

create or replace table hourly as
select * from read_parquet('{clean}/hourly.parquet');

create or replace table generation_hourly as
select * from read_parquet('{clean}/generation_hourly.parquet');

create or replace table gas_monthly as
select * from read_parquet('{clean}/gas_monthly.parquet');

create or replace table co2_daily as
select * from read_parquet('{clean}/co2_daily.parquet');

create or replace table zones (zone varchar, tz varchar);
insert into zones values
    ('DE_LU', 'Europe/Berlin'),
    ('ES', 'Europe/Madrid'),
    ('FR', 'Europe/Paris'),
    ('IT_NORD', 'Europe/Rome'),
    ('PL', 'Europe/Warsaw'),
    ('DK_1', 'Europe/Copenhagen');
