# tableau_*.csv files for the dashboard, run after the notebooks
import duckdb
import pandas as pd
from config import DB_PATH, RESULTS
OUT=REP=RESULTS
con=duckdb.connect(str(DB_PATH),read_only=True)
con.execute("""copy (
select zone, date_trunc('month',local_time)::date as month, avg(price) as avg_price, 100*avg(is_negative::int) as neg_share_pct,
 avg(wind_fc_gw) as wind_gw, avg(solar_fc_gw) as solar_gw, avg(load_fc_gw) as load_gw, avg(gas_eur_mwh) as gas_eur_mwh, avg(co2_eur_t) as co2_eur_t
from model_hourly where year between 2019 and 2025 group by all order by all
) to '%s' (header)""" % (OUT/"tableau_monthly.csv"))
con.execute("""copy (
select zone, year, local_hour, avg(price) as avg_price, 100*avg(is_negative::int) as neg_share_pct, avg(solar_fc_gw) as solar_gw, avg(wind_fc_gw) as wind_gw
from model_hourly where year between 2019 and 2025 group by all order by all
) to '%s' (header)""" % (OUT/"tableau_hourly_profile.csv"))
# negative price heatmap, month x hour, last 3 years
con.execute("""copy (
select zone, month, local_hour, 100*avg(is_negative::int) as neg_share_pct, count(*) as hours
from model_hourly where year between 2023 and 2025 group by all order by all
) to '%s' (header)""" % (OUT/"tableau_negative_heatmap.csv"))
# results from the notebooks, renamed a bit so they read well in tableau
q1=pd.read_csv(REP/"q1_price_effect.csv")
q1["source"]=q1["var"].map({"wind_fc_gw":"wind","solar_fc_gw":"solar"})
q1.to_csv(OUT/"tableau_q1_effect.csv",index=False)
q1y=pd.read_csv(REP/"q1_price_effect_by_year.csv"); q1y["source"]=q1y["var"].map({"wind_fc_gw":"wind","solar_fc_gw":"solar"})
q1y.to_csv(OUT/"tableau_q1_effect_by_year.csv",index=False)
# long format so tableau can put the 3 methods side by side
q3=pd.read_csv(REP/"q3_forecast_errors.csv")
q3.melt(id_vars="zone",value_vars=["mae_model","mae_yesterday","mae_last_week"],var_name="method",value_name="mae").replace(
    {"mae_model":"model","mae_yesterday":"yesterday","mae_last_week":"last week"}).to_csv(OUT/"tableau_q3_errors.csv",index=False)
b=pd.read_csv(REP/"q4_battery_revenue_by_year.csv")
b.melt(id_vars=["zone","year"],value_vars=["rule","lp_1cycle","lp_free"],var_name="strategy",value_name="eur_per_mw").replace(
    {"rule":"simple rule","lp_1cycle":"best, 1 cycle/day","lp_free":"best, no cycle limit"}).to_csv(OUT/"tableau_q4_battery.csv",index=False)
for f in sorted(OUT.glob("tableau_*.csv")):
    d=pd.read_csv(f).round(3); d.to_csv(f,index=False)
    print(f.name,len(d))
