# downloads ENTSO-E data for every zone, year and dataset into data/raw/entsoe/
# usage: python pipeline/download_entsoe.py            (everything)
#        python pipeline/download_entsoe.py ES 2019    (one zone, one year, for testing)
import os
import sys
import time

import pandas as pd
from dotenv import load_dotenv
from entsoe import EntsoePandasClient
from entsoe.exceptions import NoMatchingDataError

from config import RAW, ZONES, YEARS, DATASETS


def to_long(data, dataset):
    # turn whatever entsoe-py returns into: timestamp_utc, variable, value, unit
    if dataset == "prices":
        # prices come with a currency column, which we keep as the unit
        long = pd.DataFrame({"timestamp_utc": data.index.tz_convert("UTC"), "variable": "prices",
                             "value": data["Price"].values, "unit": data["Currency"].values})
        return long.dropna(subset=["value"])
    if isinstance(data, pd.Series):
        data = data.to_frame(name=dataset)
    if isinstance(data.columns, pd.MultiIndex):
        # generation comes as (fuel type, "Actual Aggregated" / "Actual Consumption")
        data = data.loc[:, data.columns.get_level_values(1) == "Actual Aggregated"]
        data.columns = data.columns.get_level_values(0)
    data = data.copy()
    data.index = data.index.tz_convert("UTC")
    data.index.name = "timestamp_utc"
    long = data.reset_index().melt(id_vars="timestamp_utc", var_name="variable", value_name="value")
    long["unit"] = "MW"
    return long.dropna(subset=["value"])


def query(client, dataset, area, start, end):
    if dataset == "prices":
        return client.query_day_ahead_prices(area, start=start, end=end, include_currency=True)
    if dataset == "load":
        return client.query_load(area, start=start, end=end)
    if dataset == "load_forecast":
        return client.query_load_forecast(area, start=start, end=end)
    if dataset == "generation":
        return client.query_generation(area, start=start, end=end)
    if dataset == "wind_solar_forecast":
        return client.query_wind_and_solar_forecast(area, start=start, end=end)
    raise ValueError(dataset)


def download_one(client, zone, year, dataset):
    out = RAW / "entsoe" / dataset / f"{zone}_{year}.parquet"
    if out.exists():
        print(f"skip {out.name} ({dataset}), already downloaded")
        return
    area, tz = ZONES[zone]
    # one local calendar year, so DST days are complete
    start = pd.Timestamp(f"{year}-01-01", tz=tz)
    end = pd.Timestamp(f"{year + 1}-01-01", tz=tz)

    for attempt in range(3):
        try:
            data = query(client, dataset, area, start, end)
            break
        except NoMatchingDataError:
            print(f"NO DATA: {zone} {year} {dataset}")
            return
        except Exception as e:
            # the API sometimes times out, so wait and try again
            print(f"error {zone} {year} {dataset}: {e} (attempt {attempt + 1})")
            time.sleep(10 * (attempt + 1))
    else:
        print(f"FAILED: {zone} {year} {dataset}")
        return

    long = to_long(data, dataset)
    # keep only timestamps inside the year (some queries return a bit extra)
    long = long[(long.timestamp_utc >= start.tz_convert("UTC")) & (long.timestamp_utc < end.tz_convert("UTC"))]
    long.insert(0, "zone", zone)
    out.parent.mkdir(parents=True, exist_ok=True)
    long.to_parquet(out, index=False)
    print(f"saved {out.relative_to(RAW)}: {len(long):,} rows")


def main():
    load_dotenv()
    token = os.getenv("ENTSOE_API_TOKEN")
    if not token or token == "your-token-here":
        sys.exit("No ENTSO-E token found. Put it in .env as ENTSOE_API_TOKEN=...")
    client = EntsoePandasClient(api_key=token)

    zones = [sys.argv[1]] if len(sys.argv) > 1 else list(ZONES)
    years = [int(sys.argv[2])] if len(sys.argv) > 2 else YEARS
    for zone in zones:
        for year in years:
            for dataset in DATASETS:
                download_one(client, zone, year, dataset)


if __name__ == "__main__":
    main()
