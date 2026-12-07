-- main table for analysis, 1 row per zone+hour

create or replace view model_hourly as
with base as (
    select
        h.zone,
        h.hour_utc,
        timezone(z.tz, h.hour_utc) as local_time,
        h.price,
        h.load_forecast / 1000 as load_fc_gw,
        h.load_actual / 1000 as load_gw,
        -- no offshore in some zones
        (h.wind_onshore_forecast + coalesce(h.wind_offshore_forecast, 0)) / 1000 as wind_fc_gw,
        h.solar_forecast / 1000 as solar_fc_gw
    from hourly h
    join zones z using (zone)
)
select
    b.*,
    hour(b.local_time) as local_hour,
    dayofweek(b.local_time) as weekday,          -- 0 = sunday
    month(b.local_time) as month,
    year(b.local_time) as year,
    dayofweek(b.local_time) in (0, 6) as is_weekend,
    b.price < 0 as is_negative,
    g.gas_eur_mwh,
    c.co2_eur_t
from base b
left join gas_monthly g
    on date_trunc('month', b.local_time) = g.month
-- asof = last co2 price before that day (no auctions on weekends)
asof left join co2_daily c
    on cast(b.local_time as date) >= c.date;
