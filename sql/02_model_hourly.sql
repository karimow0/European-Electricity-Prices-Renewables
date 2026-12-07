-- one row per zone and hour with everything the analysis needs
-- MW -> GW, local calendar fields, gas price of that month, latest known CO2 price

CREATE OR REPLACE VIEW model_hourly AS
WITH base AS (
    SELECT
        h.zone,
        h.hour_utc,
        timezone(z.tz, h.hour_utc) AS local_time,
        h.price,
        h.load_forecast / 1000 AS load_fc_gw,
        h.load_actual / 1000 AS load_gw,
        -- not every zone has offshore wind, so missing offshore counts as 0
        (h.wind_onshore_forecast + COALESCE(h.wind_offshore_forecast, 0)) / 1000 AS wind_fc_gw,
        h.solar_forecast / 1000 AS solar_fc_gw
    FROM hourly h
    JOIN zones z USING (zone)
)
SELECT
    b.*,
    hour(b.local_time) AS local_hour,
    dayofweek(b.local_time) AS weekday,          -- 0 = Sunday
    month(b.local_time) AS month,
    year(b.local_time) AS year,
    dayofweek(b.local_time) IN (0, 6) AS is_weekend,
    b.price < 0 AS is_negative,
    g.gas_eur_mwh,
    c.co2_eur_t
FROM base b
LEFT JOIN gas_monthly g
    ON date_trunc('month', b.local_time) = g.month
-- ASOF join: take the last CO2 auction price on or before that day
ASOF LEFT JOIN co2_daily c
    ON CAST(b.local_time AS DATE) >= c.date;
