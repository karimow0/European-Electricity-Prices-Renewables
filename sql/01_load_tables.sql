-- loads the clean Parquet files into DuckDB tables
-- {clean} is replaced by the path to data/clean by build_db.py

CREATE OR REPLACE TABLE hourly AS
SELECT * FROM read_parquet('{clean}/hourly.parquet');

CREATE OR REPLACE TABLE generation_hourly AS
SELECT * FROM read_parquet('{clean}/generation_hourly.parquet');

CREATE OR REPLACE TABLE gas_monthly AS
SELECT * FROM read_parquet('{clean}/gas_monthly.parquet');

CREATE OR REPLACE TABLE co2_daily AS
SELECT * FROM read_parquet('{clean}/co2_daily.parquet');

CREATE OR REPLACE TABLE zones (zone VARCHAR, tz VARCHAR);
INSERT INTO zones VALUES
    ('DE_LU', 'Europe/Berlin'),
    ('ES', 'Europe/Madrid'),
    ('FR', 'Europe/Paris'),
    ('IT_NORD', 'Europe/Rome'),
    ('PL', 'Europe/Warsaw'),
    ('DK_1', 'Europe/Copenhagen');
