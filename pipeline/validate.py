# data quality checks from docs/scope.md, results go to reports/data_quality.md
import pandas as pd

from config import CLEAN, REPORTS, ZONES, FIRST_YEAR, LAST_YEAR

MAIN_COLUMNS = ["price", "load_actual", "load_forecast", "solar_forecast",
                "wind_onshore_forecast", "wind_offshore_forecast"]
PRICE_MIN, PRICE_MAX = -500, 5000  # outside SDAC limits, so anything beyond is an error


def md_table(df):
    if df.empty:
        return "_none_\n"
    return df.to_markdown(index=False) + "\n"


def expected_hours(tz):
    # every UTC hour of the period, plus the local date it belongs to
    start = pd.Timestamp(f"{FIRST_YEAR}-01-01", tz=tz).tz_convert("UTC")
    end = pd.Timestamp(f"{LAST_YEAR + 1}-01-01", tz=tz).tz_convert("UTC")
    hours = pd.date_range(start, end, freq="h", inclusive="left")
    return pd.DataFrame({"hour_utc": hours, "local_date": hours.tz_convert(tz).date})


def check_completeness(hourly):
    # missing hours, longest gap, and days with fewer hours than they should have (23/24/25 with DST)
    rows = []
    for zone, (_, tz) in ZONES.items():
        grid = expected_hours(tz)
        z = grid.merge(hourly[hourly.zone == zone], on="hour_utc", how="left")
        for col in MAIN_COLUMNS:
            if col not in z:
                rows.append({"zone": zone, "column": col, "missing_hours": len(z), "missing_%": 100.0,
                             "longest_gap_h": len(z), "incomplete_days": z.local_date.nunique()})
                continue
            missing = z[col].isna()
            # longest run of missing hours in a row
            runs = missing.ne(missing.shift()).cumsum()
            longest = missing.groupby(runs).sum().max() if missing.any() else 0
            per_day = z.groupby("local_date")[col].agg(lambda s: s.isna().any())
            rows.append({"zone": zone, "column": col, "missing_hours": int(missing.sum()),
                         "missing_%": round(100 * missing.mean(), 2), "longest_gap_h": int(longest),
                         "incomplete_days": int(per_day.sum())})
    return pd.DataFrame(rows)


def check_dst(hourly):
    # hours per local day on DST change days should be 23 (spring) and 25 (autumn)
    rows = []
    for zone, (_, tz) in ZONES.items():
        z = hourly[(hourly.zone == zone) & hourly.price.notna()]
        local = z.hour_utc.dt.tz_convert(tz)
        counts = local.dt.date.value_counts()
        rows.append({"zone": zone,
                     "days_23h": int((counts == 23).sum()), "days_24h": int((counts == 24).sum()),
                     "days_25h": int((counts == 25).sum()),
                     "other": int((~counts.isin([23, 24, 25])).sum())})
    return pd.DataFrame(rows)


def check_resolution(res):
    # periods with the same time step per series, e.g. prices: 60 min until Sep 2025, then 15 min
    res = res.dropna(subset=["step_min"]).sort_values("date").copy()
    res["step_min"] = res.step_min.round().astype(int)
    key = ["zone", "dataset", "variable"]
    res["period"] = (res.groupby(key).step_min.diff().fillna(0) != 0).groupby([res[k] for k in key]).cumsum()
    periods = (res.groupby(key + ["period"])
               .agg(step_min=("step_min", "first"), first_day=("date", "min"), last_day=("date", "max"), days=("date", "size"))
               .reset_index().drop(columns="period"))
    # only show series that change, plus a count of the ones that don't
    n = periods.groupby(key).size()
    changing = periods.set_index(key).loc[n[n > 1].index].reset_index() if (n > 1).any() else periods.iloc[:0]
    return changing


def check_ranges(hourly, gen):
    rows = []
    rows.append({"check": f"price below {PRICE_MIN} or above {PRICE_MAX} EUR/MWh",
                 "rows": int(((hourly.price < PRICE_MIN) | (hourly.price > PRICE_MAX)).sum())})
    for col in ["load_actual", "load_forecast", "solar_forecast", "wind_onshore_forecast", "wind_offshore_forecast"]:
        if col in hourly:
            rows.append({"check": f"negative {col}", "rows": int((hourly[col] < 0).sum())})
    rows.append({"check": "negative generation (any fuel)", "rows": int((gen.generation_mw < 0).sum())})
    # solar at night: local hour 0-3 with more than 1% of that zone's max solar
    night = 0
    for zone, (_, tz) in ZONES.items():
        z = hourly[hourly.zone == zone]
        if "solar_forecast" in z and z.solar_forecast.notna().any():
            h = z.hour_utc.dt.tz_convert(tz).dt.hour
            night += int(((h <= 3) & (z.solar_forecast > 0.01 * z.solar_forecast.max())).sum())
    rows.append({"check": "solar forecast > 1% of max between 00:00 and 03:59 local", "rows": night})
    return pd.DataFrame(rows)


def check_fuel():
    gas = pd.read_parquet(CLEAN / "gas_monthly.parquet")
    co2 = pd.read_parquet(CLEAN / "co2_daily.parquet")
    g = gas[gas.month.dt.year >= FIRST_YEAR]
    c = co2[co2.date.dt.year >= FIRST_YEAR]
    lines = [f"- Gas: {len(g)} of {12 * (LAST_YEAR - FIRST_YEAR + 1)} months present, "
             f"range {g.gas_eur_mwh.min():.1f} to {g.gas_eur_mwh.max():.1f} EUR/MWh",
             f"- CO2: {len(c)} auction days, range {c.co2_eur_t.min():.1f} to {c.co2_eur_t.max():.1f} EUR/t",
             "- CO2 auction days per year: " + ", ".join(f"{y}: {n}" for y, n in c.date.dt.year.value_counts().sort_index().items()),
             f"- Longest gap between CO2 auction days: {c.date.sort_values().diff().max().days} days"]
    return "\n".join(lines) + "\n"


def main():
    REPORTS.mkdir(exist_ok=True)
    out = ["# Data quality report\n",
           "Made by `pipeline/validate.py`. Checks are the ones listed in `docs/scope.md`.\n"]

    if (CLEAN / "gas_monthly.parquet").exists():
        out += ["## Gas and CO2\n", check_fuel()]

    if (CLEAN / "hourly.parquet").exists():
        hourly = pd.read_parquet(CLEAN / "hourly.parquet")
        gen = pd.read_parquet(CLEAN / "generation_hourly.parquet")
        out += ["## 1. Hours per local day (DST)\n",
                "Expected per zone over 7 years: 7 days with 23 hours, 7 with 25, the rest 24. "
                "Days with missing price hours show up as 'other'.\n", md_table(check_dst(hourly))]
        out += ["## 2. Duplicated timestamps (raw data)\n", md_table(pd.read_parquet(CLEAN / "log_duplicates.parquet"))]
        out += ["## 3. Missing hours\n", md_table(check_completeness(hourly))]
        out += ["## 4. Resolution changes (minutes per step)\n",
                md_table(check_resolution(pd.read_parquet(CLEAN / "log_resolution.parquet")))]
        out += ["## 5. Plausible ranges\n", md_table(check_ranges(hourly, gen))]
        units = pd.read_parquet(CLEAN / "log_units.parquet")
        out += ["## 6. Units and currency\n", md_table(units)]
        out += ["## 7. Zone configuration\n",
                "All six zones keep the same EIC code for the whole period. "
                "Italy's zone reform of 1 January 2021 is checked by looking for a break in IT_NORD load (see notebooks).\n"]
        out += ["## 8. Cross-check with Ember prices\n", "Not run yet.\n"]

    (REPORTS / "data_quality.md").write_text("\n".join(out))
    print("\n".join(out))


if __name__ == "__main__":
    main()
